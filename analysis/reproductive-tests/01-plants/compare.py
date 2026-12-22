"""Descriptive audit. Run after atlas.py. Terms are lookup keys, never use directions."""
import csv, json, os, re
from pathlib import Path
from collections import defaultdict, Counter
os.chdir(Path(__file__).parent)
def read(p):return list(csv.DictReader(open(p,encoding='utf-8-sig')))
def save(p,rows):
 with open(p,'w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
# section, Latin PDF page, focus, named terms of that focus, organ/form if explicit
cases=[
('142',139,'conception bath','iuniperus nepita pulegium laureola absinthium arthimesia ysopus','no individual organ'),
('157',149,'urinary bath shared by both sexes','iuniperus nepita policaria mentastrum laurus pulegium absinthium arthimesia','laurus leaves'),
('227',177,'postpartum prolapse bath','iuniperus camphora absinthium arthimesia policaria','no individual organ'),
('129',131,'fertility fumigation','malua arthimesia','no individual organ'),
('134',135,'preparation for conception first group','pulegium laurus persiccaria','laurus leaves'),
('133',135,'female complaint adjacent to 134','malua uiola rosa','no individual organ'),
('79-80',115,'pregnancy including onset of labour','faba succara oliua uiola rosa citonia malum_granatum','beans and sugar, olive or violet oil, rose oil, fruits'),
('81',115,'pregnancy distension and loss risk','apium menta ameos mastix gariofilum cardamomum rubea succara zedoaria yris','celery seed, madder root'),
('84-87',117,'avoid conception (plant options only in 87)','cathapucia ordeum','grains, alternatives'),
('19',97,'scant painful menses','betonica pulegium centonica arthimesia fumus_terre','betony or powder, fumitory juice'),
('21',97,'scant menses','menta pulegium ruta caulis_rubeus porrum','cabbage plant, leek heads'),
('135',135,'provoke menses (continues PDF 137)','salix rubea malua ordeum','willow root, barley flour'),
('136',137,'excessive menses first fumigation','pulegium laurus','laurus leaves'),
('146',141,'retained afterbirth','porrum pulegium borrago','leek juice, pennyroyal oil or alternatives including borage juice'),
('147',143,'postpartum bleeding','arthimesia saluia pulegium persiccaria','juices'),
('228',177,'postpartum injury powder','consolida_maior ciminum cynamomum','dried comfrey root'),
('152',147,'rectal prolapse','absinthium salix','willow including root'),
('155',149,'intestinal pain','solatrum','no individual organ'),
('159',149,'urinary stone fomentation','malua cretanum cauliculus_agrestis saxifraga peritaria nasturcium_aquaticum ameos urtica','nettle seed, omitted in P'),
('206',169,'vaginal swelling','pulegium policaria laurus','laurus fronds'),
('208',169,'eye pain','malua uiola rubus rosa uerbena siler_montanum','violet herb, bramble tips, dried roses'),
('210',169,'eye film','polium_montanum pulegium laurus origanum carui','laurus leaves'),
('H',5,'Hortulus all plant headings II-XXIV, PDF 5–20','saluia ruta abrotanum cucurbita pepones absinthium marrubium feniculum gladiola libysticum cerefolium lilium papaver sclarea mentha pulegium apium betonica agrimonia ambrosia nepita raphanus rosa','heading only')]
# Primary translations as in Green. Asterisk accepts genus and its species for broad names.
base={'iuniperus':'Juniperus communis','absinthium':'Artemisia absinthium','laurus':'Laurus nobilis','uiola':'Viola*','rosa':'Rosa*','oliua':'Olea europaea','faba':'Vicia faba','menta':'Mentha*','mentha':'Mentha*','malua':'Althaea officinalis','betonica':'Betonica officinalis','borrago':'Borago officinalis','porrum':'Allium ampeloprasum','saluia':'Salvia officinalis','consolida_maior':'Symphytum officinale','solatrum':'Solanum nigrum','urtica':'Urtica*','saxifraga':'Saxifraga*','uerbena':'Verbena officinalis','lilium':'Lilium*','papaver':'Papaver*','raphanus':'Raphanus sativus','agrimonia':'Agrimonia eupatoria'}
loose={'pulegium':'Thymus serpyllum','laureola':'Laurus nobilis','nepita':'Nepeta','mentastrum':'Mentha aquatica','saxifraga':'Pimpinella saxifraga','yris':'Iris*','malua':'Malva','gladiola':'Iris*','ambrosia':'Tanacetum vulgare'}
# This is an explicit zero list to make negative searches auditable.
miss="""nepita catmint (Nepeta cataria)
pulegium pennyroyal (Mentha pulegium)
laureola spurge laurel (Daphne laureola)
arthimesia mugwort (Artemisia vulgaris)
ysopus hyssop (Hyssopus officinalis)
policaria fleabane (Pulicaria, not American fleabanes)
mentastrum horsemint (Mentha sylvestris)
camphora camphor
persiccaria willow-weed
succara sugar
citonia quince
malum_granatum pomegranate
apium celery
ameos cowbane
mastix mastic
gariofilum clove
cardamomum watercress as translated, neither meaning matched
rubea madder
zedoaria zedoary
yris gladden (I. foetidissima or florentina)
cathapucia caper spurge
ordeum barley
centonica sea wormwood
fumus_terre fumitory
ruta rue
caulis_rubeus red cabbage
salix willow
ciminum cumin (not black cumin)
cynamomum cinnamon
cretanum rock samphire
cauliculus_agrestis wild cabbage
peritaria pellitory of the wall
nasturcium_aquaticum watercress
rubus bramble
siler_montanum sermountain
polium_montanum mountain germander
origanum oregano
carui caraway
abrotanum southernwood
cucurbita gourd
pepones melons
marrubium horehound
feniculum fennel
gladiola sword lily, uncertain sense
libysticum lovage
cerefolium chervil
sclarea clary
ambrosia undetermined, see edition note XXI"""
none=dict(s.split(' ',1) for s in miss.splitlines())
loose['solatrum']='Atropa belladonna'
def match(t,q):return t.split(' ')[0]==q[:-1] if q.endswith('*') else t==q
rows=read('../../../Historical plant matches.csv')
drawings=read('drawings.csv')
terms=[];summary=[];codes=defaultdict(list)
for sec,page,topic,lookup,parts in cases:
 stats=Counter()
 for name in lookup.split():
  assert name in base or name in none,name
  hits=[i for i,r in enumerate(rows,2) if match(r['Taxon'],base.get(name,'--'))]
  alt=[i for i,r in enumerate(rows,2) if match(r['Taxon'],loose.get(name,'--'))]
  def top(nums,large=False):return [i for i in nums if rows[i-2]['Rank in historical reading']=='1' and (not large or rows[i-2]['Section']=='Herbal')]
  def ls(nums):return ' '.join(map(str,nums))
  terms.append(dict(section=sec,pdf=page,focus=topic,term=name,primary=base.get(name) or none[name],primary_rows=ls(hits),top_rows=ls(top(hits)),expanded_only=loose.get(name,''),extra_rows=ls(alt)))
  for i in hits+alt:codes[i].append(sec+('/'+name)+('?' if i in alt else ''))
  for k,nums in [('terms',[1]),('first_large',top(hits,True)),('first',top(hits)),('any',hits),('expanded_first',top(hits+alt)),('expanded_any',hits+alt),('first_without_rose',top(hits) if name!='rosa' else [])]:
   stats[k]+=bool(nums)
 summary.append(dict(section=sec,pdf=page,focus=topic,**stats,form=parts))
save('terms.csv',terms);save('counts.csv',summary)
uc=defaultdict(list)
for page,t in enumerate(Path('uc.txt').read_text().split('\f'),1):
 for line in t.splitlines():
  m=re.search(r'\b([A-Z][a-z]+ (?:spp\.|[a-z-]+))\s+1(?:,\d)*\s*$',line)
  if m:uc[m[1]].append(page)
w=json.load(open('../../regions/wcvp.json'))
def native(t):
 if t not in w['lookup']:return 'unknown'
 return ' '.join(sorted(set(w['taxa'][w['lookup'][t]]['native']) & {'ITA','FRA','GER'})) or 'none of three'
candidates=[]
for i,r in enumerate(rows,2):
 t=r['Taxon'];g=t.split(' ')[0]+' spp.'
 flags=' | '.join(k+' p'+','.join(map(str,sorted(set(uc[k])))) for k in (t,g) if k in uc)
 candidates.append(dict(row=i,folio=r['Folio'],position=r['Position'],rank=r['Rank in historical reading'],taxon=t,focus_terms=' '.join(codes[i]),native_lead=native(t),uc_class1_screen=flags))
save('candidates.csv',candidates)
for d in drawings:
 nums=[int(t.split(' ')[0]) for t in d['ranked'].split(' | ')]
 d['focus_rows']=' '.join(str(i) for i in nums if codes[i])
 d['UC_screen_rows']=' '.join(str(i) for i in nums if candidates[i-2]['uc_class1_screen'])
save('coverage.csv',drawings)
print(len([r for r in candidates if r['focus_terms']]),len([d for d in drawings if d['focus_rows']]))
print(Counter(r['uc_class1_screen'] for r in candidates if r['uc_class1_screen']))
print(sum(bool(d['UC_screen_rows']) for d in drawings))
print([w['areas'].get(k) for k in ['ITA','FRA','GER']])
# Maximum distinct names simultaneously assignable on a single panel.
# Use a pure descriptive bound because order and subject boundaries are uncertain.
from itertools import groupby
def feasible(termrows,fields,unit):
 pools=defaultdict(dict)
 for t in termrows:
  for field in fields:
   for row in t[field].split():
    r=rows[int(row)-2]
    pools[r[unit]].setdefault(t['term'],[]).append(((r['Folio'],r['Position']),row))
 def best(pairs,used):
  if not pairs:return []
  term,options=pairs[0]
  return max([best(pairs[1:],used)]+[[term+'='+r]+best(pairs[1:],used|{p}) for p,r in options if p not in used],key=len)
 choices={f:best(list(ts.items()),set()) for f,ts in pools.items()}
 n=max(map(len,choices.values()),default=0)
 return n,' | '.join(k+' '+' '.join(v) for k,v in choices.items() if len(v)==n)
panels=[]
for sec,group in groupby(terms,lambda t:t['section']):
 group=list(group)
 for mode,fields in [('primary',['primary_rows']),('expanded',['primary_rows','extra_rows'])]:
  n,examples=feasible(group,fields,'Folio')
  m,scans=feasible(group,fields,'Source TIFF')
  panels.append(dict(section=sec,mode=mode,terms=len(group),max_on_one_folio_panel=n,examples=examples,max_on_one_scan=m,scan_examples=scans))
save('panels.csv',panels)
