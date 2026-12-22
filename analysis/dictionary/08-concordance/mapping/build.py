"""Merge visual reviews and draft boxes. No transcription input."""
import csv, json
from collections import defaultdict, Counter
from pathlib import Path
from statistics import median
from propose import M, D, pages, project, regions, offsets, to_source, np

def load(folder):
    by_scan=defaultdict(list)
    for path in sorted((M/folder).glob('*.tsv')):
        with path.open() as f:
            for no,r in enumerate(csv.DictReader(f,delimiter='\t'),2):
                assert None not in r and None not in r.values(),(path,no)
                n=int(r['scan'])
                r['source']=f'{folder}/{path.name}#L{no}'
                if folder=='corrections':
                    b=[int(r[k]) for k in ('x0','y0','x1','y1')]
                    p=pages[n-1]
                    assert 0<=b[0]<b[2]<=p['w'] and 0<=b[1]<b[3]<=p['h'],(path,no,b,p['w'],p['h'])
                    assert r['action'] in ('add','remove','note') and int(r['turn']) in (0,90,180,270),(path,no)
                    r['b']=b
                by_scan[n].append(r)
    return by_scan

def inside(b,area):
    a,t,c,d=area
    return 2*a<=b[0]+b[2]<2*c and 2*t<=b[1]+b[3]<2*d

def duplicate(a,b,manual=False):
    x,y,u,v=a
    l,t,r,d=b
    if u<=l or r<=x or v<=t or d<=y:return False
    overlap=(min(u,r)-max(x,l))*(min(v,d)-max(y,t))
    # Prefer the hand box to a close duplicate, even if it is taller.
    if manual:return overlap>=.65*(u-x)*(v-y) and inside(a,b)
    return overlap>=.78*max((u-x)*(v-y),(r-l)*(d-t)) or overlap>=.96*min((u-x)*(v-y),(r-l)*(d-t))

def geometry(p,z,uv):
    b=project(p,z,uv)
    if z['kind']!='ring' and not (z['turn'] or 0)%90:return b,[]
    a,t,c,d=uv
    u=np.linspace(a,c,max(2,(c-a)//35) if z['kind']=='ring' else 2)+offsets.get(z['id'],0)
    x,y=to_source(regions[z['id']],np.r_[u,u[::-1]],np.repeat([t,d],len(u)))
    return b,np.column_stack((x,y)).round().astype(int).ravel().tolist()

def merge(p,actions):
    n=p['n']
    raw=json.loads((M/f'proposals/{n}.json').read_text())
    guides=json.loads((D/f'guides/{n}.js').read_text().split('=',1)[1][:-2])
    zones={z['id']:z for z in p['regions']}
    edits=[r for r in actions if r['action']=='add']
    cuts=[r['b'] for r in actions if r['action']=='remove']
    keep=[]
    stats=Counter()
    # Prefer wider guides over duplicate peaks inside them.
    for pos,(k,i,uv,b,weak,runs) in sorted(enumerate(raw,1),key=lambda item:item[1][2][0]-item[1][2][2]):
        if any(inside(b,cut) for cut in cuts):
            stats['removed']+=1
            continue
        if any(duplicate(b,r['b'],True) for r in edits):
            stats['covered']+=1
            continue
        z=zones[k]
        _,path,_=guides[k][i]
        x,y=np.array(path).T
        a,t,c,d=uv
        # The review overlays retain generous vertical padding. Limit it in
        # the overview so the lines above and below remain legible.
        mid=round(float(np.interp((a+c)/2,x,y)))
        uv=[a,max(t,mid-38),c,min(d,mid+25)]
        b,points=geometry(p,z,uv)
        if any(duplicate(b,r['b']) for r in keep):
            stats['duplicate']+=1
            continue
        assert b[0]<b[2] and b[1]<b[3],(n,pos,b)
        keep.append(dict(zone=k,guide=i+1,uv=uv,b=b,points=points,weak=weak,proposal=pos,
                         sort=(k,median(y),i,a)))
    keep.sort(key=lambda r:r.pop('sort'))
    line_ids={}
    counter=Counter()
    for r in keep:
        pair=(r['zone'],r['guide'])
        line=r['line']=line_ids.setdefault(pair,'G'+str(len(line_ids)+1))
        counter[line]+=1
        r['id']=line+'.'+str(counter[line])
    # Preserve the continuous passages in the order in which they were read.
    edits.sort(key=lambda r:(0,0,0) if r['source'].startswith('corrections/passages.') else (1,r['b'][1],r['b'][0]))
    for i,r in enumerate(edits,1):
        keep.append(dict(id='M'+str(i),line='M',b=r['b'],turn=int(r['turn']),visible=r['visible'],
                         note=r['caution'],source=r['source']))
    return keep,stats

def js(data):
    return json.dumps(data,ensure_ascii=False,separators=(',',':'))

def build():
    readings=load('readings')
    actions=load('corrections')
    (M/'pages').mkdir(exist_ok=True)
    index={}
    with (M/'groups.csv').open('w',newline='') as groups,(M/'coverage.csv').open('w',newline='') as coverage:
        out=csv.writer(groups)
        out.writerow('scan folio box origin x0 y0 x1 y1 link area guide proposal visible caution source'.split())
        cov=csv.writer(coverage)
        cov.writerow('scan folio displayed reader_drawn automatic removed covered_by_hand duplicate layout caution review limitations local_tiff yale sha256'.split())
        for p in pages:
            n=p['n']
            if n==3:
                with (D/'first-page/groups.csv').open() as f:
                    for r in csv.DictReader(f):
                        if r['reading']=='1':
                            out.writerow([3,'1r',r['group'],'first reading',*[r[k] for k in ('x0','y0','x1','y1')],r['link'],'','','',r['visible'],r['caution'],'../first-page/'+r['record']])
                cov.writerow([3,'1r',336,336,0,0,0,0,'Four blocks and margins','Two visual readings','See ../first-page/notes.md','Second reading kept separately','../'+p['file'],p['url'],p['sha']])
                continue
            first,=readings[n]
            notes=[r for r in actions[n] if r['action']=='note']
            assert len(notes)==1,(n,notes)
            note=notes[0]
            rows,stats=merge(p,actions[n])
            manual=[r for r in rows if 'source' in r]
            review=[first['layout'],first['caution'],note['visible'],note['caution']]
            index[n]=dict(count=len(rows),review=review,reader=first['source'],assessment=note['source'],marks=manual)
            auto=[r for r in rows if 'zone' in r]
            (M/f'pages/{n}.js').write_text(f'mapData[{n}]='+js(auto)+';\n')
            cov.writerow([n,p['label'],len(rows),len(manual),len(auto),stats['removed'],stats['covered'],stats['duplicate'],*review,'../'+p['file'],p['url'],p['sha']])
            for r in rows:
                out.writerow([n,p['label'],r['id'],'reader' if 'source' in r else ('weak proposal' if r['weak'] else 'proposal'),*r['b'],
                    f"../index.html#{n}/1/"+r['id'],r.get('zone',''),r.get('guide',''),r.get('proposal',''),r.get('visible',''),r.get('note',''),r.get('source',f'proposals/{n}.json')])
    (M/'index.js').write_text('const mapData={},mapIndex='+js(index)+';\n')
    print('Including scan 3 reading 1:',sum(s['count'] for s in index.values())+336,'boxes,',
          sum(len(s['marks']) for s in index.values())+336,'reader boxes. Empty:',[n for n,s in index.items() if not s['count']])

if __name__=='__main__':build()
