"""Publish the offline evidence register. Reuses the existing reading-book facsimiles."""
from corpus import *
import hashlib

def t(s):return list(rows(HERE/(s+'.tsv')))
def dump(s,out):
    (HERE/f'{s}.js').write_text('const '+s+'='+json.dumps(out,ensure_ascii=False,separators=(',',':'))+';\n')
def idx(s,field='id'):return {r[field]:r for r in t(s)}
def panel(d):
    return {'f88v':1,'f89r1':2,'f89r2':3,'f89v1':1,'f90r1':2,'f90r2':3,
        'f94v':1,'f95r1':2,'f95r2':3,'f100v':1,'f101r':2,'f102r1':2,'f102r2':3}.get(
        d['folio'],1 if d['folio']=='f101v' and d['scan']=='180' else 0)

def main():
    pp=pages()
    dr=plants()
    h=herbal(pp,dr)
    positions={(int(r['ink']),int(r['part'] or 0)):r for r in rows(VIS/'locations.tsv') if r['status'] in {'form','open'}}
    features={int(x) for r in rows(VIS/'words.tsv') for x in r['features'].split()}
    save('outside-order.tsv',[positions.pop((i,0)) for i in sorted(features)])
    assert len(positions)==sum(len(l) for ll in pp.values() for l in ll)
    wp=defaultdict(set)
    inkmap={}
    data=[]
    runs=defaultdict(list)
    source={r['order']:r for r in rows(ROOT/'index.csv')}
    for s,ll in pp.items():
        for l in ll:
            ms=[]
            for m in l:
                r=positions[m.ink,m.part]
                assert (r['code'] or '?')==m.base and int(r['word'])==m.word
                p=int(r['panels'])
                wp[(s,p)].add(m.word)
                inkmap[m.ink]=m
                runs[m.word].append(m)
                row=[m.ink,m.word,m.strict,m.part,m.tentative,m.box,m.before,m.after,m.trial,p,m.seg]
                if m.aliases or m.components: row.extend([m.aliases,m.components])
                ms.append(row)
            data.append([s,l[0].line,l[0].kind,ms])
    assert len(runs)==39479
    dump('inkRows',data)
    lab=idx('labels/register')
    vessels=idx('vessels/vessels','vessel')
    focus=idx('dictionary','slug')
    for f in focus.values():
        for x in f['sites'].split():assert int(x) in inkmap,x
    for v in vessels.values(): v['alternatives']=json.loads(v['alternatives'])
    labels=idx('labels/queries','label_id')
    passage=[]
    contexts={}
    for k,r in dr.items():
        s=int(r['scan'])
        p=panel(r)
        key=f'{s}/{p}'
        words=wp[s,p]
        assert words,(k,s,p)
        if k in h: assert words=={m.word for l in h[k] for m in l},k
        r['panel']=p
        r['vessels']=[i for i,v in vessels.items() if k in v['drawings'].split()]
        r['alt_vessels']=[i for i,v in vessels.items() if any(k in a for a in v['alternatives'].values()) and i not in r['vessels']]
        lbl=lab.get(k,{})
        r['scope']='shared leaf' if s in (53,80,83,86,160) else 'plant panel' if k in h else 'ingredient panel'
        r['context']=key
        contexts.setdefault(key,dict(context=key,scan=s,panel=p,folio=r['folio'],words=' '.join(map(str,sorted(words))),
                                           source=r['image'],url=r['url']))
        r['labels']=lbl.get('words','')
        r['mentions']=[f['slug'] for f in focus.values() if str(r.get('plant')) in f['plants'].split()]
        passage.append({**r,'vessels':' '.join(r['vessels']),'alt_vessels':' '.join(r['alt_vessels']),
                        'mentions':' '.join(r['mentions']),'label_status':lbl.get('status',''),'label_note':lbl.get('note','')})
    for key in contexts:
        contexts[key]['drawings']=' '.join(k for k,r in dr.items() if r['context']==key)
    save('contexts.tsv',contexts.values())
    save('drawings.tsv',passage,sorted(set().union(*(set(r) for r in passage))))
    book=json.loads((ROOT/'analysis/parallel/book.js').read_text().strip().removeprefix('const book=').rstrip(';'))
    key={r['code']:r['symbol'] for r in rows(ROOT/'analysis/parallel/groups.tsv') if r['symbol']}
    key.update({k:v.get('symbol') or key[k[:-1]] for k,v in book['variants'].items()})
    key.update({f'G13.{i}':s for i,s in enumerate('⚀⚁⚂',1)})
    key['G13.0']=key['G57']+key['G9']  # no single font drawing for a zero-slant return
    for k in ('G13.1G9a','G13.2G9a','G13.2G9b'):key[k]=key[k[:5]]
    key['?']='?'
    assert all(m.strict in key for l in runs.values() for m in l)
    history=t('history')
    # Later readings remain outside the tagged selection used for the property tests.
    for r in t('venus-names/witnesses'):
        if r['role']=='context':continue
        path=(HERE/'venus-names'/r['image']).resolve().relative_to(ROOT)
        history.append(dict(ref='V'+r['id'],source='venus-names/index.html#r'+r['id'],
            use='comparison' if r['role'] in ['alternative','boundary','rival'] else 'untagged',
            plant=r['number'],witness=r['title']+' · '+r['date'],local=str(path),url=r['url'],
            locator=r['location']+' · '+r['xyxy'],name=r['reading'],passage=r['comment'],
            gloss=r['expansion_or_sense'],qualification='Name test · '+r['role'],prediction='',properties=''))
    names=t('names/names')+t('names/shelf')
    links=set()
    # Keep the new source excerpts out of the frozen companion test.
    combinations=t('combinations')+t('mixture/sources')
    for r in history+names+combinations:
        for field in ('local','crop','rubric_local'):
            if r.get(field):
                keyfile=r[field].split('#')[0]
                assert (ROOT/keyfile).is_file(),keyfile
                links.add(keyfile)
        if 'id' in r and (INDEX/'thumbs'/(r['id']+'.jpg')).is_file():r['thumb']='../herbal-index/thumbs/'+r['id']+'.jpg'
    for r in lab.values():
        for w in r['words'].split():assert int(w) in runs
    for part in ('dictionary','history','associations','pairs','nominations','properties','strata','reserve','triples',
                 'combinations','companions','companion-tests','relatives','ingredients','placements','followup',
                 'opening-contexts','opening-ink','opening-controls','opening-parts','ointment','colour-tests',
                 'capsules','capsule-tests','edge-tests','edge-label-tests','stops','stop-tests','shelf-tests',
                 'property-transfer','property-locations','property-tests','timing-tests','timing-counts','timing-near',
                 'poppy-near','poppy-near-tests','timing-locations','plates','carry-tests','carry-ink','carry-pairs',
                 'burnet','burnet-ink'):
        links.add(f'analysis/translation/{part}.tsv')
    for folder in ('slant-count','reask','tally','tally-audit',
                   *(p.parent.name for stem in ('reask','tally') for p in sorted(HERE.glob(stem+'-*/README.md'))),
                   'outlets',*(p.parent.name for p in sorted(HERE.glob('pose-*/README.md'))),
                   *('stock-'+k for k in 'abcdefgh'),'blades','neck-history',*('neck-'+k for k in 'abcdefghijklmn'),
                   *('part-'+k for k in 'abcdef'),*('drop-'+k for k in 'abcdefghijklmnopqrs'),
                   'crowns','edge-a','edge-b',
                   'heads-a2',
                   'heads-b2',
                   'heads-c2',
                   'heads-d2',
                   'twice-a',
                   'twice-b',
                   'heads-names-a',
                   'heads-names-b',
                   'double-history',
                   'double-history-b',
                   'double-audit',
                   'fruit-a',
                   'fruit-b',
                   'round-a',
                   'round-b',
                   'round-c',
                   'round-d',
                   'round-e',
                   'round-f',
                   'round-history',
                   'coil-a',
                   'coil-b',
                   'coil-c',
                   'coil-d',
                   'low-a',
                   'low-b',
                   'low-c',
                   'low-d',
                   'blue-a',
                   'blue-b',
                   'blue-c',
                   'blue-d',
                   'blue-e',
                   'blue-f',
                   'dignities' ,'arc-one','arc-two','arc-three','arc-four',
                   'powder-source','powder-alternate','fern-source','ivy-a','ivy-b',*('powder-'+k for k in 'abcdefghijkl'),
                   'nineteen','chain-history','chain-mixtures',*('chain-'+k for k in 'abcdef'),
                   *('inner-'+k for k in 'abcdefghijkl'),*('nineteen-'+k for k in 'abcd'),
                   'planets','seven-scrofula','seven-glands',*('seven-'+k for k in 'abcdefghijkl'),
                   'pocket-a','pocket-b','thirds-a','thirds-b','tips-c','tips-d','venus','venus-names','venus-gloss','venus-houses','venus-time-a','venus-time-b',
                   'venus-a','venus-b','venus-c','venus-d','venus-e','venus-f','venus-g','venus-h','venus-i','venus-j',
                   'count','sets-a','sets-b','sky-names','spokes-a','spokes-b','tiny-a','tiny-b','marks-a','marks-b',
                   'rays-a','rays-b','left-a','left-b','ends-a','ends-b','archer-a','archer-b','tips-a','tips-b','wash-a','wash-b',
                   'stations-a','stations-b','stations-c','stations-d','leaf-names','leaf-a','leaf-b','leaf-c','leaves-a','leaves-b',
                   'veins','herbs-a','herbs-b','delivery','mixture','centre-a','centre-b','series-a','series-b','line-a','line-b','star-a','star-b',
                   'steps-a','steps-b','other-a','other-b','heads','juice-a','juice-b','turn-a','turn-b','rowa','rowb','rowink1','rowink2','strap1','strap2','spacing-a','spacing-b'):
        for path in (HERE/folder).rglob('*.tsv'):
            links.add(str(path.relative_to(ROOT)))
    sources=[dict(file=f,sha256=hashlib.file_digest((ROOT/f).open('rb'),'sha256').hexdigest()) for f in sorted(links)]
    save('local-files.tsv',sources)
    related=t('labels/alternatives')
    reg=dict(dr=dr,lab=lab,alt=related,vessels=vessels,inscriptions=t('vessels/inscriptions'),focus=focus,combinations=combinations,
             names=names,numbers=idx('names/summary','plant'),key=key,ev=history,props=idx('properties','property'),assoc=t('associations'),
             source=source,labels=labels,linkage=idx('labels/large'),pairs=t('pairs'),transfer=t('property-transfer'),
             studies=sorted(p.parent.name for p in HERE.glob('*/README.md')))
    dump('atlas',reg)
    print(len(dr),'drawings,',len(focus),'proposals,',len(runs),'runs,',len(sources),'files checked.')

if __name__=='__main__':main()
