"""Generate unretouched original-resolution comparisons and an offline inspection sheet."""
import csv, subprocess, hashlib, html, collections
from search import c,ROOT,OUT,SOURCES,TARGETS,EXTRA,save,corpus,metadata
from pathlib import Path
import json
from statistics import median
import random

def run(piece, out, left,top,w,h):
    subprocess.run(['vips','crop',str(piece),str(out),str(left),str(top),str(w),str(h)],check=True)

def main():
    pp,pages,records=corpus()
    idx={int(row['order']):row for row in c.rows(ROOT/'index.csv')}
    guide={x['code']:x['symbol'] for x in c.rows(ROOT/'analysis/parallel/groups.tsv')}
    candidates={r['id']:tuple(r['G'].split()) for r in c.rows(OUT/'candidates.tsv')}
    candidates["2.alt"]=("G64","G13.2")
    sample=[]; statistics=[]; matches=[]; wanted=set()
    for ref,keys in [('1.013',SOURCES+TARGETS+(EXTRA,'H103','H091','H126')),('2.003',SOURCES+TARGETS+(EXTRA,'H109')),('1.001',SOURCES),('1.002',SOURCES),('1.010',SOURCES+('H121',)),('2.alt',())]:
        q=candidates[ref]
        keyed={(l[0].scan,l[0].line,m.ink):k for k,ll in pages.items() for l in ll for m in l}
        for scan,ll in pp.items():
            for line in ll:
                for i in range(len(line)-len(q)+1):
                    mm=line[i:i+len(q)]
                    if not all(m.certain for m in mm) or tuple(m.strict for m in mm)!=q:continue
                    if ref.startswith('2.') and not(mm[0].before and mm[-1].after and len(set(m.word for m in mm))==1):continue
                    ink=mm[0].ink
                    k=keyed.get((scan,line[0].line,ink),'')
                    folio=records[k]['folio'] if k else idx[scan]['yale_label']
                    gaps=[b.box[0]-a.box[2] for a,b in zip(mm,mm[1:])]
                    cuts=[str(j) for j,m in enumerate(mm[:-1],1) if m.after]
                    start,iend=int(i==0),int(i+len(q)==len(line))
                    row=[ref,k,scan,folio,line[0].line,c.addr(mm),c.boxes(mm),start,iend,' '.join(cuts),
                         ' '.join(map(str,gaps)),' '.join(m.trial for m in mm[:-1]),' '.join(map(str,dict.fromkeys(m.word for m in mm))),
                         idx[scan]['file'],idx[scan]['yale_original_url'],json.dumps(metadata(mm),separators=(',',':'))]
                    matches.append(row)
                    if k in keys or (ref=='2.alt' and ink in {55015008,61002006,88002025,13003001}) or (ref=='1.013' and len(cuts)!=1):
                        sample.append((row,mm))
                        wanted.update(m.ink for m in mm)
        for group,func in [('all',lambda r:True),('herbal',lambda r:r[1].startswith('H')),('discovery',lambda r:r[1] in SOURCES),('poppy',lambda r:r[1] in TARGETS),('pooled',lambda r:r[1]==EXTRA)]:
            group_rows=[r for r in matches if r[0]==ref and func(r)]
            statistics.append([ref,group,len(group_rows),sum(r[7] for r in group_rows),sum(r[8] for r in group_rows),sum(r[9]=='2' for r in group_rows),sum(not r[9] for r in group_rows)])
    save('audit.tsv','id record scan folio line ink box line_start line_end cuts box_gaps trial_after words local url locations',matches)
    save('audit-counts.tsv','id population occurrences line_start line_end only_cut_after_two no_internal_cut',statistics)
    families=[]
    for ref in ('1.001','1.002','2.alt'):
        single=[r for r in matches if r[0]==ref and r[1].startswith('H') and
                len(r[12].split())==1 and
                json.loads(r[-1])[0]['start'] and json.loads(r[-1])[-1]['end']]
        families.append((ref,len(single),len(set(r[1] for r in single)),
                         *(sum(r[1]==k for r in single) for k in SOURCES+TARGETS)))
    save('families.tsv','record occurrences pages '+' '.join(SOURCES+TARGETS),families)
    locations=list(r for r in c.rows(c.VIS/'locations.tsv') if int(r['ink']) in wanted)
    words={int(r['word']) for r in locations}
    assert wanted==set(int(r['ink']) for r in locations)
    for r in locations:
        assert r['status']=='form',r
    wordrows=[r for r in c.rows(c.VIS/'words.tsv') if int(r['word']) in words]
    assert set(int(r['word']) for r in wordrows)==words
    held=[r for r in c.rows(c.VIS/'held.tsv') if int(r['ink']) in wanted]
    assert len(held)==0
    save('sample-locations.tsv',' '.join(locations[0]),[list(r.values()) for r in locations])
    photo=OUT/'photos'; photo.mkdir(exist_ok=True)
    cards=[]
    images=set()
    if (OUT/'observations.tsv').exists():
        notes={row['first_ink']:row['observation'] for row in c.rows(OUT/'observations.tsv')}
    else: notes={}
    for row,mm in sample:
        ref,k,scan,folio,lineno,ink,box,_,_,cuts,gaps,trial,wordids,local,url,_=row
        pic=idx[scan]
        images.add(scan)
        x,y,X,Y=map(int,box.split())
        left,top=max(0,x-163),max(0,y-102)
        right,bottom=min(X+163,int(pic['width'])),min(Y+102,int(pic['height']))
        fn=f'{ref}-{mm[0].ink}.png'
        run(ROOT/local,photo/fn,left,top,right-left,bottom-top)
        drawn=''.join(('⚁' if m.strict=='G13.2' else guide[m.base]) for m in mm)
        cards.append(f'''<article id="i{mm[0].ink}"><h2>{ref} · {folio} · scan {scan}, row {lineno}</h2>
<p><span class="ink">{drawn}</span> <small>{html.escape(' '.join(m.strict for m in mm))}</small></p>
<div class="crop"><img alt="Unretouched Yale detail" src="photos/{fn}" width="{right-left}" height="{bottom-top}">
<span style="left:{x-left}px;top:{Y-top+4}px;width:{X-x}px"></span></div>
<p>{html.escape(notes.get(str(mm[0].ink),''))}</p>
<p>Ink {ink}<br>Target x{x}–{X}, y{y}–{Y}<br>Crop x{left}–{right}, y{top}–{bottom}</p>
<p>Box gaps in pixels {gaps} · Indexed cuts after {cuts or 'none'}<br>Trial divisions {trial}</p>
<a href="context-{scan:03}.png">Full page</a> · <a href="../../../{local}">Original scan</a> · <a href="{url}">Yale</a></article>''')
    for s in sorted(images|{13}):
        f=ROOT/idx[s]['file']
        assert hashlib.sha256(f.read_bytes()).hexdigest()==idx[s]['sha256']
        subprocess.run(['vips','thumbnail',str(f),str(OUT/f'context-{s:03}.png'),'750','--height','620'],check=True)
    catalog={r['id']:r for r in c.rows(ROOT/'analysis/reproductive-tests/01-plants/sources.csv')}
    scans=[dict(idx[s],creator=catalog[idx[s]['image_id']]['creator'],retrieved=catalog[idx[s]['image_id']]['retrieved']) for s in sorted(images|{13})]
    save('scans.tsv',' '.join(scans[0]),[list(r.values()) for r in scans])
    (OUT/'index.html').write_text('''<!doctype html><html lang="en"><meta charset="utf-8"><title>MS 408 · testing the cough comparison</title>
<link rel="stylesheet" href="../../font/forms.css">
<style>body{max-width:1180px;margin:2em auto;background:#f9f8f2;color:#25332c;font:16px/1.45 system-ui;padding:0 12px}main{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(520px,100%),1fr));gap:16px}article{padding:1em;background:white;overflow:auto}h2{font-size:1.04em}a{color:#235850}.ink{font:42px "MS 408 Forms";text-rendering:geometricPrecision}.crop{display:inline-block;position:relative}.crop span{position:absolute;height:2px;background:#a72814}.crop img{display:block}small{font-size:14px}</style>
<h1>What recurs in the poppy passages?</h1><p>The strongest shared sequence on f44v usually straddles a gap. It fails the matched control test for a cough expression. The red line shows the target width on a separate layer. Crops preserve the original colour pixels. Box gaps refer to editorial rectangles. A negative value means overlap. A row is the reading book’s local row number.</p>
<p><a href="tests.tsv">Matched tests</a> · <a href="audit.tsv">All selected forms</a> · <a href="observations.tsv">Ink notes</a> · <a href="scans.tsv">Photographs</a></p><main>'''+''.join(cards)+'</main></html>')

if __name__=='__main__':main()
