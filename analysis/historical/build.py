from pathlib import Path
import base64,csv,io,json,re,collections
from urllib.parse import quote
D=Path(__file__).parent
root=D.parent.parent
def table(f):
 return [[z.strip() for z in l.split('|')] for l in (D/f).read_text().splitlines() if l.strip()]
def encode(f):return 'data:image/jpeg;base64,'+base64.b64encode(f.read_bytes()).decode()
old=(root/'Voynich plant atlas.html').read_text()
rows=json.loads(old.split(', data=')[1].split(';\nconst el=')[0])
sources={i:[n,u] for f in ('late','early','middle','roots') for i,n,u in table(f+'.sources')}
images={}
keys={}
for k,(t,file,link,full) in json.loads((D/'auslasser.json').read_text()).items():
 keys[t]=k
 images[k]={'label':t,'src':encode(D/'plates'/file),'url':full,'credit':'Auslasser · '+k+'r','index':link}
for t,k in [('Bistorta officinalis','170'),('Leucanthemum vulgare','241'),('Betonica officinalis','123'),('Mentha','259'),('Malva','172'),('Sempervivum','206'),('Paeonia','210'),('Alchemilla','152'),('Polygonatum','110'),('Papaver','234'),('Pulmonaria','167'),('Lilium','97'),('Silene','244')]:keys[t]=k
for i in range(11,16):
 k='E'+str(i)
 images[k]=dict(src=encode(D/('earlyhist1'+str(i)+'.jpg')),url=sources[k][1],label=sources[k][0].split(' · ')[-1],credit='Sloane 4016 · '+sources[k][0].split(', ')[1])
images['H19']=dict(src=encode(D/'cyclamen.jpg'),url=sources['H19'][1],label='Cyclamen',credit='Herbe Pincte · 1441')
keys.update({'Cyclamen':'H19','Borago officinalis':'E12','Cannabis sativa':'E11','Aloe':'E15'})
manual={34:'E13',56:'E14',20:'197',168:'210',174:'239'}
parallel={6:'The 1479 water lily also pairs a deeply cleft pad with a bloom. Its radiating petals contrast with the Voynich trumpet.',11:'The four distinct blades in Auslasser help show why the overlapping count here is troublesome.',20:'The 1479 violet is a genus comparison only. Its single heart-shaped blades differ from the deeply divided green parts beside these blossoms.',41:'The 1479 rupturewort also carries many tiny leaves on radiating branches. Neither drawing resolves hairs.',84:'Compare the single whorl and raised star in both drawings. Auslasser draws four separate blades and a sideways rhizome.',108:'The 1479 comfrey shows terminal, drooping groups above tapering leaves. The long string of red swellings in the Voynich drawing has no close counterpart.',168:'The red flower and divided blades in the 1479 common peony help test the genus. That plate does not show the three rows of red beads.',174:'A leaf-only comparison with Good King Henry shows similar angles, but its erect stem and crowded tip differ from the trailing berry sprays.'}
manual[168]='210'
herbs={};extras={}
for f in ['early','middle','late']:
 for n,pos,a,b,c,note,refs in table(f+'.psv'):herbs[(int(n),pos)]=([int(a),int(b),int(c)],note,refs)
 for n,pos,name,latin,v,why in table(f+'.extra'):extras[int(n),pos]=dict(name=name,latin=latin,score=int(v),why=why,area='Regional',photos='https://commons.wikimedia.org/wiki/Special:MediaSearch?type=image&search='+quote(latin))
frags={int(i):([int(x) for x in (a,b) if x],note,refs) for f in ['roots','leaves'] for i,a,b,note,refs in table(f+'.psv')}
american=set('Ananas Apios Arisaema Calceolaria Canna Conoclinium Coreopsis Cuphea Dahlia Dionaea Erigeron Eurybia Fuchsia Helianthus Ipomoea Justicia Liquidambar Lobelia Manihot Medeola Mimosa Monstera Phacelia Phytolacca Podophyllum Tropaeolum Zinnia'.split())
exception={'Celosia argentea Cristata Group':('Form uncertain','The crest is a selected form. Its availability to this artist is unverified. Wild spikes are the baseline.','H5'),
'Rheum palmatum':('Access uncertain','Medicinal root circulated. A whole flowering specimen of this species is a separate question.','E18'),
'Rheum':('Access uncertain','The trade in dried rhubarb does not establish access to a living plant.','R14'),
'Zingiber officinale':('Traded rhizome','A rhizome could reach Europe through the medieval spice trade.','H12'),
'Beta vulgaris':('Crop caveat','Leaf beet is a viable comparison. Give no extra weight to a modern swollen red table root.','R2'),
'Daucus carota':('Crop caveat','Wild or early cultivated carrot. Modern orange colour and root bulk carry no extra weight.','R3'),
'Cynara cardunculus':('Crop caveat','Compare wild cardoon and early artichoke. Trade is recorded, but modern fleshy bracts cannot be presumed.','H11'),
'Papaver somniferum':('Early crop','Cultivation predates this period. A large capsule alone cannot distinguish the species.','M2'),
'Viola tricolor':('Regional','Use wild pansy anatomy and disregard the proportions of bedding hybrids.','H21'),
'Fragaria vesca':('Regional','Woodland strawberry, independent of later garden fruit size.','H14'),
'Aloe':('Period image','An aloe image circulated in a northern Italian herbal. The species is unresolved.','E15'),
'Allium cepa':('Early crop','Medieval paintings show cultivated onions. Modern bulb uniformity adds no evidence.','R1'),
'Raphanus sativus':('Early crop','Compare the range of root shapes in late medieval illustrations.','R1'),
'Brassica rapa':('Early crop','Both elongated and rounded turnip roots have medieval parallels.','R1'),
'Pastinaca sativa':('Early crop','Compare slender premodern roots without relying on colour.','R1')}
def access(m):
 t=m['latin'];g=t.split()[0]
 if t in exception:return exception[t]
 if g in american or t in ['Maianthemum racemosum','Salvia patens']:
  return 'American analogue','A visual comparison only. No evidence here of a route to early 1400s Europe.',{'Dahlia':'H9','Helianthus annuus':'H6','Helianthus tuberosus':'H23','Phytolacca americana':'M21'}.get(t,'H24')
 if m['area']=='Wider' or t in ['Trillium','Xanthium strumarium','Acorus calamus','Fritillaria imperialis','Blitum capitatum','Tulipa','Passiflora']:
  return 'Access uncertain','Local access to a matching form has not been established here.',''
 if t in keys and (images[keys[t]]['label']==t or keys[t] in ['E11','E12','H19']):
  return 'Period image','A fifteenth-century herbal offers a visual parallel. The species label is a later identification.',keys[t] if keys[t] in sources else 'H22'
 return 'Regional','Provisional European or Mediterranean comparison. No individual period record is claimed.',''
updates={('f93r','Celosia argentea Cristata Group'):'The broad top recalls a cultivated crest. The wild spikes and ordinary alternate leaves give much less support.',('f11v','Cynara cardunculus'):'The overlapping scales and violet tip suggest the cardoon group. Their apparent thickness is unreliable and the supporting foliage is missing.',('f38v','Cynara cardunculus'):'A blue tuft appears above a patterned cone. Its separate stalk and the unusually long diamond pattern weaken the comparison.',('f54v','Phytolacca americana'):'The red axis and drooping blue units recall a fruiting raceme. Pale terminal marks could be openings, and the regularly chained base conflicts with pokeweed.',('f28v','Helianthus annuus'):'A large head with pointed outer parts is a partial parallel. Wild plants often branch, and the expected small disk flowers are missing here.',('f42v','Paris quadrifolia'):'A single star above a leaf whorl is a distinctive combination. The rootstock and leaf attachments are less clear.'}
def unique(a):return list(dict.fromkeys(x for x in a if x))
original=list(csv.DictReader(open(root/'Plant matches.csv',encoding='utf-8-sig')))
meta={(r['Folio'],r['Position or fragment']):r for r in original}
assert len(rows)==373 and len(herbs)==134 and len(frags)==239
with open(root/'Historical plant matches.csv','w',encoding='utf-8-sig',newline='') as fh:
 out=csv.writer(fh)
 out.writerow(['Folio','Position','Section','Features','Historical lead','Original lead','Lead changed','Rank in historical reading','Plant','Taxon','Revised visual %','Previous visual %','Change in points','Historical context','Context note','Reassessment','Candidate traits and limitations','Plate comparison','Reference links','Period illustration','Yale scan','Source TIFF','Crop left','Top','Right','Bottom'])
 for r in rows:
  k,n=r['id'],r['scan'];key=n,r['where'].replace(' panel','')
  scores,note,refs=frags[k] if k else herbs[key]
  refs=refs.split(',') if refs else []
  ms=r['options'];assert len(scores)==len(ms)
  if k==88:r['feature']=r['feature'].replace('four straight fingers','several straight fingers')
  if k==0 and n==108:r['feature']='A red axis bends into a hanging line of dark, round-ended shapes above pointed leaves and a chain of swollen segments.'
  r['old']=ms[0]['name'] if ms else ''
  for m,v in zip(ms,scores):m['old']=m['score'];m['score']=v
  if not k and key in extras:ms.append(extras[key])
  for m in ms:
   m['why']=updates.get((r['folio'],m['latin']),m['why'])
   m['context'],m['explain'],m['cite']=access(m)
   m['eligible']=m['context'] not in ['Access uncertain','American analogue','Form uncertain']
   assert 0<=m['score']<=100
  ms.sort(key=lambda m:(not m['eligible'],-m['score']))
  assert not ms or ms[0]['eligible'],(n,k)
  r['lead']=ms[0]['name'] if ms else ''
  r['changed']=r['lead']!=r['old']
  r['note']=note
  r['parallel']=parallel.get(n,'') if not k else ''
  r['refs']=unique(refs+[x['cite'] for x in ms if x['cite'] and x['cite']!='H22'])
  r['plates']=unique(([manual.get(n)] if not k else [])+[keys.get(m['latin']) for m in ms])
  if n==160 and r['where']=='right':r['parallel']='Compare the finely cut leaflets in the 1479 yarrow and the broader, more widely spaced divisions here. Both carry clustered heads.'
  if k==178:r['parallel']='In the 1479 strawberry, several leaves divide into three toothed sections, with a red fruit above. Here only the leaf arrangement can be compared.'
  if k==198:r['parallel']='The 1479 bistort has a short spike, broad blades and a conspicuous S-shaped base. The last feature is only weakly suggested here.'
  for j,m in enumerate(ms or [{}],1):
   old=m.get('old','');s=m.get('score','')
   raw=meta[r['folio'],r['where']]
   out.writerow([r['folio'],r['where'],raw['Drawing'],r['feature'],r['lead'],r['old'],r['changed'],j if m else '',m.get('name',''),m.get('latin',''),s,old,s-old if old else '',m.get('context',''),m.get('explain',''),note,m.get('why',''),r['parallel'],' '.join(unique(sources[i][1] for i in r['refs'])),' '.join(images[i]['url'] for i in r['plates']),r['url'],r['file'],*[raw[c] for c in ('Crop left px','Top px','Right px','Bottom px')]])
counts=dict(changed=sum(r['changed'] for r in rows),herbs=sum(r['changed'] and not r['id'] for r in rows),plates=sum(bool(r['plates']) for r in rows),options=sum(len(r['options']) for r in rows),used=len(set(i for r in rows for i in r['plates'])))
print(counts)
for r in rows:
 if r['options'] and (r['options'][0]['score']>=75 or not r['id'] and r['changed']):print(r['folio'],r['old'],'->',r['lead'],r['options'][0]['score'])
if (D/'template.html').exists():
 s=(D/'template.html').read_text()
 for key,val in [('SOURCES',sources),('PLATES',images),('DATA',rows),('COUNTS',counts)]:s=s.replace('@@'+key+'@@',json.dumps(val,ensure_ascii=False,separators=(',',':')).replace('</','<\\/'))
 (root/'Historical Voynich atlas.html').write_text(s)
