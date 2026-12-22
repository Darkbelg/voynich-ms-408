from merge import *
import hashlib
scans={r['order']:r for r in read('../../index.csv')}
for r in read('audit/additions.csv'):
 k=r['id']; nodes[k]=dict(r,code='Z'+k,position=r['status'])
 im=Image.open('../../'+scans[r['scan']]['file']);im.crop(tuple(int(r[c]) for c in ('left','top','right','bottom'))).save('crops/Z'+k+'.jpg',quality=92)
for x,y,g,t,a,b in csv.reader(open('review.psv'),delimiter='|'):
 edges[x,y]['review']=[t,g,a,b]
for f in sorted(base.glob('visual_*.tsv')):
 for r in read(f,'\t'):
  edges[r['id'],r['target']]['earlier']=[r['part'],r['grade'],r['shared'],r['difference']]
catalog={}
for t in prior:
 x=str(t['fragment'])
 assert nodes[x]['folio']==t['panneau']
 for y,n in nodes.items():
  if n['folio']==t['plante']:
   assert 'review' in edges[x,y]
   catalog[x,y]={'meme_plante':'same plant proposed','ressemblance':'resemblance','petersen':'Th. Petersen'}[t['classe']]
pairs=[];ledger=[]
for (x,y),e in edges.items():
 g=grade(e) if 'part first' in e or 'page first' in e else 'prior'
 p=dict(x=x,y=y,level=g,source=catalog.get((x,y),''));pairs.append(dict(**p,v=e))
 for k,(t,s,a,b) in e.items():
  ledger.append(dict(**p,fragment=nodes[x]['folio'],herbal=nodes[y]['folio'],reader=k,part=t,grade=s,support=a,objection=b))
save('comparisons.csv',ledger)
print(collections.Counter(p['level'] for p in pairs))
for n in nodes.values():
 r=scans[n['scan']];n.update(file='../../'+r['file'],url=r['yale_original_url'])
for r in read(base/'index.csv'):
 nodes[r['id']]['ink']={k:r[k] for k in ['confidence','note','box','zl','it']}
save('inventory.csv',[{k:r.get(k,'') for k in 'id code scan folio position left top right bottom width height file url observation related'.split()} for r in nodes.values()])
sources=read(base/'sources.csv')
for r in read('../../index.csv'):
 if 3<=int(r['order'])<=206 and not any(s['file']=='../../'+r['file'] for s in sources):
  sources.append(dict(file='../../'+r['file'],url=r['yale_original_url'],author='Yale University Library, Beinecke MS 408',retrieved='unknown, held 2026-12-18',version=r['image_id'],sha256=r['sha256']))
for r in read('../bouchard-overlap/sources.csv'):
 if r['local_path'].endswith(('2026-11-18-renvois-entre-plantes/composant/photos/coordonnees.json','2026-11-18-renvois-entre-plantes/composant/RAPPORT.md','2026-11-18-renvois-entre-plantes/composant/BIFEUILLET.md','2026-11-18-renvois-entre-plantes/catalogue/RENVOIS.json','2026-11-18-renvois-entre-plantes/catalogue/RAPPORT.md','2026-11-18-noms-dans-les-notices/RAPPORT.md')):
  sources.append(dict(zip(sources[0],['../bouchard-overlap/'+r['local_path'],r['original_url'],r['publisher'],r['retrieval_date'],r['commit'],r['sha256']])))
for path in [*base.glob('visual_*.tsv'),*[base/k for k in ['index.csv','herbal.csv','fragment.csv','passages.csv','README.md']],*map(Path,['../blind-similarity/README.md','../decipherment-review/03-plants/report.md','../plant-precedents/README.md','../historical/build.py','../historical/early.psv'])]:
 sources.append(dict(zip(sources[0],[str(path),'','Local project','accessed 2026-12-18','local',hashlib.sha256(path.read_bytes()).hexdigest()])))
save('sources.csv',sources)
Path('scans.md').write_text('# Yale, Beinecke MS 408 · Original scans\n\nFor each pixel box see [inventory](inventory.csv). Dates and SHA-256 are in [sources](sources.csv).\n\n'+'\n'.join(f"- {k} · [{r['yale_label']}](../../{r['file']}) · [Yale]({r['yale_original_url']})" for k,r in scans.items() if 3<=int(k)<=206))
payload=json.dumps([nodes,pairs,read('predictions.csv')],ensure_ascii=False).replace('</','<\\/')
Path('index.html').write_text(Path('template.html').read_text().replace('SUMMARY_HERE',Path('findings.html').read_text()).replace('DATA_HERE',payload))
