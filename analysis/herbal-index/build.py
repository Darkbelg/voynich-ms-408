"""Publish the offline catalogue, source tables and linked comparisons."""
from sources import *
from match import make_links
import json,runpy
from archive import records as archive_records
from pictures import prepare,ranks
import shelf

def premise(voy):
    # Full plants first. Two parts are the same choices in the vessel 38 test.
    for vid,taxon,common in [
      ('H001','Atropa belladonna','Deadly nightshade'),('H004','Verbena officinalis','Vervain'),
      ('H072','Hyoscyamus niger','Black henbane'),('F203','Hyoscyamus niger','Black henbane'),
      ('F204','Atropa belladonna','Deadly nightshade')]:
        v=next(x for x in voy if x['id']==vid)
        note='Working name for the description and formula tests on f3r.' if vid=='H004' else 'Working name for the vessel 38 comparison of #203 with f37v and #204 with f1v.'
        yield dict(id='test-'+vid,source='Reading tests',author='Project',date='',targets=vid,scope='exact',
          folio=v['folio'],common=common,taxon=taxon,note=note,local='HYPOTHESES.md#L'+('15' if vid=='H004' else '13'),url='')

def dump(name,db):
    (HERE/(name+'.js')).write_text('const '+name+'='+json.dumps(db,ensure_ascii=False,separators=(',',':'))+';\n')

def by_drawing(voy,names,pairs):
    proposed=defaultdict(list)
    links=defaultdict(list)
    for n in names:
        for vid in n['targets'].split('|'):
            if vid:proposed[vid].append(n)
    for pair in pairs:links[pair[0]].append(pair)
    for v in voy:
        vid=v['id']
        choices=proposed[vid]
        atlas=[p for p in choices if p.get('order')=='1']
        assert len(atlas)==1
        external=[p for p in choices if p['author']!='Project']
        def attributed(scope):
            return ' | '.join(p['author']+' — '+(p['common'] or p['taxon'])+' ['+p['id']+']'
                            for p in external if p['scope']==scope)
        yield dict(id=vid,folio=v['folio'],position=v['position'],
                   working_name=next((p['common'] for p in choices if p['source']=='Reading tests'),''),
                   atlas_first=atlas[0]['common'],earlier_records=len(external),
                   exact_placement=attributed('exact'),folio_only=attributed('folio'),
                   linked_entries=sum(bool(pair[5]) for pair in links[vid]),
                   reviewed='|'.join(pair[1] for pair in links[vid] if pair[4]),
                   comparison='index.html#compare/'+vid,features=v['features'])

def build():
    shelf.refresh()
    voy,atlas=voynich()
    refs=manuscripts()
    keys=read(HERE/'names/keys.tsv')
    proposals=read(HERE/'proposals/proposals.tsv')
    names=list(premise(voy))+atlas+proposals
    assert len({p['id'] for p in names})==len(names)
    write(HERE/'voynich.tsv',voy)
    write(HERE/'plants.tsv',refs)
    write(HERE/'sources.tsv',archive_records(refs))
    write(HERE/'choices.tsv',names,atlas[0].keys())
    associations=make_links(voy,shelf.matching_rows(refs,read(shelf.LOCATIONS)),names,keys)
    print(len(voy),len(refs),len(proposals),len(keys),len(associations),flush=True)
    by_anchor={anchor:dict(title=title,text=caption,source='analysis/rescan/index.html#'+anchor)
        for _,anchor,title,caption,_,_ in runpy.run_path(A/'rescan/pairs.py')['items']}
    # Adapt captions that originally referred to panels beside the selected image.
    for caption in read(HERE/'captions.tsv'):
        by_anchor[caption['anchor']]['text']=caption['text']
    studies={}
    comparisons={}
    ids={r['id'] for r in refs}
    fresh=read(HERE/'observations.tsv')
    for record in fresh:
        by_anchor[record['anchor']]=dict(title=record['title'],text=record['text'],source='analysis/herbal-index/README.md#picture-review')
    for record in fresh+read(HERE/'reviewed.tsv'):
        anchor=record['anchor']
        studies[anchor]=by_anchor[anchor]
        for rid in record['references'].split():
            assert rid in ids,rid
            assert (record['voynich'],rid) not in comparisons
            comparisons[record['voynich'],rid]=anchor
    print(len(comparisons),'reviewed',flush=True)
    vectors=prepare(voy+refs)
    visual=ranks(voy,refs,vectors)
    print(len(visual),'visual neighbours',flush=True)
    pairs=[]
    for v,r in sorted(visual.keys()|associations.keys()|comparisons.keys()):
        s=visual.get((v,r),{})
        pairs.append([v,r,s.get('v_rank',0),s.get('r_rank',0),comparisons.get((v,r),''),associations.get((v,r),[])])
    with (HERE/'cross-reference.tsv').open('w',newline='') as f:
        writer=csv.writer(f,delimiter='\t',lineterminator='\n')
        writer.writerow(['voynich','herbal','rank_for_voynich','rank_for_herbal','review','choice','method','shared','choice_key_line','herbal_key_line'])
        for v,r,x,y,c,items in pairs:
            for reason in items or [['','','','','']]:
                writer.writerow([v,r,x or '',y or '',c,*reason])
    drawings=list(by_drawing(voy,names,pairs))
    write(HERE/'drawings.tsv',drawings)
    prior_ids={p['id'] for p in proposals}
    total=Counter(r['book'] for r in refs)
    imaged=Counter(r['book'] for r in refs if r['image'])
    linked={r for v,r in associations}
    rows=[]
    for b in sorted(total):
        records=[r for r in refs if r['book']==b]
        rows.append(dict(book=b,title=records[0]['title'],date=records[0]['date'],entries=total[b],
            pictures=imaged[b],named=sum(bool(r['label'] or r['taxon'] or r['common']) for r in records),
            linked=sum(r['id'] in linked for r in records),
            registers='|'.join(sorted(set(r['input'].split('#')[0] for r in records)))))
    write(HERE/'books.tsv',rows)
    summary=dict(books=len(rows),entries=len(refs),images=sum(imaged.values()),named=sum(x['named'] for x in rows),
                 linked=len(linked),name_pairs=len(associations),pictures_compared=len(voy)*sum(imaged.values()),
                 retained=len(pairs),prior=len(proposals),scopes=dict(Counter(p['scope'] for p in proposals)),
                 tests=len({r['working_name'] for r in drawings if r['working_name']}),
                 reviewed=len(comparisons),reviewed_drawings=sum(bool(r['reviewed']) for r in drawings),
                 with_prior=sum(bool(r['earlier_records']) for r in drawings),
                 with_prior_link=len({v for (v,r),reasons in associations.items()
                     if any(choice in prior_ids for choice,*_ in reasons)}))
    print(summary)
    (HERE/'counts.json').write_text(json.dumps(summary,indent=2)+'\n')
    dump('herbals',dict(shelf=read(shelf.COVER),locations=read(shelf.LOCATIONS),voy=voy,plants=refs,books=rows,names=names,keys=keys,pairs=pairs,studies=studies,counts=summary))
if __name__=='__main__':build()
