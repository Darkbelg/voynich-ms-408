from pathlib import Path
import csv,collections,json,struct,sys,math
P=Path(__file__).parent
root=P.parents[1]
src=json.loads((P/'wcvp.json').read_text())
ar=src['areas'];ar.pop('',None)
hist=P.parent/'historical'
plates={t:(k,link) for k,(t,f,link,u) in json.loads((hist/'auslasser.json').read_text()).items()}
for old,t in [('Bistorta officinalis','Polygonum bistorta'),('Leucanthemum vulgare','Chrysanthemum leucanthemum'),('Betonica officinalis','Stachys officinalis')]:plates[old]=plates[t]
urls={s[0]:s[2] for f in hist.glob('*.sources') for s in csv.reader(f.open(),delimiter='|') if s}
urls.update(iberia='https://www.cifor-icraf.org/publications/downloads/Publications/PDFS/JA98047.pdf#page=8',hemp='https://eprints.whiterose.ac.uk/id/eprint/1832/1/halla6.pdf',italy='https://pmc.ncbi.nlm.nih.gov/articles/PMC12881126/',castor='https://www.ahpa.org/herbs_in_history_ricinus',taro='https://pmc.ncbi.nlm.nih.gov/articles/PMC5988270/',kew='https://doi.org/10.34885/egs6-cp24')
ib=set('Adiantum capillus-veneris|Allium cepa|Allium sativum|Althaea officinalis|Artemisia absinthium|Asparagus officinalis|Beta vulgaris|Calystegia sepium|Carthamus tinctorius|Chelidonium majus|Cichorium intybus|Convolvulus arvensis|Corylus avellana|Cupressus sempervirens|Cynara cardunculus|Daucus carota|Dipsacus fullonum|Laurus nobilis|Ligustrum vulgare|Linum usitatissimum|Lupinus albus|Narcissus|Nigella sativa|Olea europaea|Papaver somniferum|Pastinaca sativa|Portulaca oleracea|Raphanus sativus|Rosa|Vicia|Vicia faba|Viola tricolor|Vitis vinifera'.split('|'))
specific={
'Cannabis sativa':('Early evidence','Medieval English hemp processing and Iberian cultivation precede the manuscript. Native geography alone misses this crop.','hemp iberia'),
'Linum usitatissimum':('Early evidence','Eighth-century flax remains in southern Italy show access to the crop regardless of its native range.','italy'),
'Vicia faba':('Early evidence','Eighth-century broad beans are documented archaeologically in southern Italy.','italy'),
'Glycyrrhiza glabra':('Early evidence','The Iberian agricultural survey lists liquorice by the seventh century in its second table.','iberia'),
'Musa':('Early evidence','The Iberian survey lists banana by the tenth century. No particular species or central European garden is established.','iberia'),
'Ricinus communis':('Early evidence','Medieval herbal texts and two Sloane 4016 depictions support knowledge of castor. Local cultivation remains open.','castor'),
'Colocasia esculenta':('Early evidence','Historical sources support taro in Mediterranean agriculture. That still leaves inland availability open.','taro'),
'Beta vulgaris':('Form uncertain','Leaf beet appears in the medieval Iberian list. The enlarged round red root is much less secure for this period.','iberia R2'),
'Cynara cardunculus':('Early evidence','Cardoon and artichoke are discussed in Iberian sources and early Italian trade. The modern compact head is a poor baseline.','iberia H11'),
'Daucus carota':('Early evidence','Carrots appear in the medieval Iberian list. Do not rely on modern orange colour or size.','iberia R3'),
'Papaver somniferum':('Early evidence','Cultivated for millennia in Europe. The capsule alone is hard to distinguish from other poppies.','H10 iberia'),
'Zingiber officinale':('Traded material','The rhizome was traded in medieval Europe. This supports a root comparison only.','H12'),
'Rheum':('Traded material','Medicinal rhubarb root circulated. Species and access to complete plants remain uncertain.','R14'),
'Rheum palmatum':('Traded material','The root trade cannot identify the species or establish access to a complete flowering plant.','E18 R14'),
'Brassica rapa':('Early evidence','Illustrated turnips in the late medieval Tacuinum tradition show variable roots.','R1'),
'Aloe':('Century image','Aloe appears in Sloane 4016, f16r. This is evidence for an illustrated type, without a species determination.','E15'),
'Borago officinalis':('Century image','Sloane 4016, f19v, depicts a borage comparison around 1440.','E12'),
'Cyclamen':('Century image','Guarnerino illustrated cyclamen in 1441. The species is unresolved.','H19'),
'Celosia argentea Cristata Group':('Form uncertain','The selected crest is distinct from wild spikes. Access to this form remains unconfirmed.','H5'),
'Polytrichum commune':('Unresolved','A moss outside the vascular checklist. Excluded from geographic counts.','kew')}
def evidence(t,r,z):
 if t in specific:
  cat,note,links=specific[t];return cat,note,[urls[i] for i in links.split()]
 if t in ib:return 'Early evidence','Modern scholars identify this plant in Ibn Bassal’s eleventh-century Iberian agricultural text. That records knowledge, with uncertainty in name matching.',[urls['iberia']]
 if t in plates:
  k,u=plates[t]
  return 'Century image','Auslasser, Bavaria, 1479, folio '+k+'r. A later illustration with a modern identification, not proof of local access decades earlier.',[u,urls['H22']]
 if r['Historical context']=='American analogue' or t=='Blitum capitatum':
  return 'American parallel','No supported route to early fifteenth-century Europe in this review. Retained as a visual analogy.',[urls[{'Dahlia':'H9','Helianthus tuberosus':'H23','Helianthus annuus':'H6'}.get(t,'H24')]]
 if z and any(ar[c][2]=='Europe' for c in z['native']):return 'Range only','European native overlap makes access plausible. No dated local record established here.',[]
 if t in src['genera'] and any(ar[c][2]=='Europe' for c in src['genera'][t]):return 'Genus only','At least one member of this genus is native in Europe. The drawing does not determine a species.',[]
 return 'Unresolved','No matching period evidence established here. An absence of evidence cannot rule out trade or copied images.',[]
G=collections.defaultdict(list)
for r in csv.DictReader(open(root/'Historical plant matches.csv',encoding='utf-8-sig')):
 if r['Taxon']:G[(r['Folio'],r['Position'])].append(r)
C=[]
with (root/'Plant availability and ranges.csv').open('w',encoding='utf-8-sig',newline='') as fh:
 out=csv.writer(fh)
 out.writerow(['Folio','Subject','Section','Plant','Atlas name','Visual %','Top visual incl ties','Atlas historical rank','Evidence tier','Evidence and limits','Evidence links','Kew accepted taxon','Native overview','Native regions','Native botanical areas','Introduced areas excluded','Other exclusions','WCVP ID','POWO identifier','Yale scan'])
 for (f,w),g in G.items():
  for r in g:
   t=r['Taxon'];i=src['lookup'].get(t);z=src['taxa'].get(i);v=int(r['Revised visual %'])
   top=v==max(int(x['Revised visual %']) for x in g)
   cat,note,links=evidence(t,r,z)
   rank=int(r['Rank in historical reading'])
   C.append(dict(f=f,w=w,s=r['Section'],p=r['Plant'],t=t,i=i,v=v,top=top,rank=rank,h=cat,n=note,l=links))
   z=z or {};where=z.get('native',[])
   if t in src['genera']:why='Genus only'
   elif not z:why='Outside mapped taxa'
   else:why=', '.join(ar[c][0] for c in z['extinct']+z['doubtful'] if c in ar)
   out.writerow([f,w,r['Section'],r['Plant'],t,v,top,rank,cat,note,' '.join(links),z.get('name'),z.get('range'),', '.join(sorted(set(ar[c][1] for c in where))),', '.join(sorted(ar[c][0] for c in where)),', '.join(sorted(ar[c][0] for c in z.get('introduced',[]) if c in ar)),why,i,z.get('powo'),r['Yale scan']])
assert len(C)==892 and len(G)==372
def tally(items):
 ids={r['i'] for r in items if r['i']}
 ranges=[src['taxa'][i]['native'] for i in ids]
 return len(ids),[collections.Counter(v for k in ranges for v in set(ar[x][j] for x in k)) for j in [0,1,2]],sum(set(k)>={'FRA','ITA','YUG'} for k in ranges)
herbs=[r for r in C if r['s']=='Herbal']
top=[r for r in herbs if r['top']]
sets={'Visual leads, herbal':top,'Herbal leads, 60% or more':[r for r in top if r['v']>=60],'Herbal leads, 70% or more':[r for r in top if r['v']>=70],'Historical leads, herbal':[r for r in herbs if r['rank']==1],'Fragment visual leads':[r for r in C if r['s']=='Fragment' and r['top']],'All visual leads':[r for r in C if r['top']],'All candidates':C}
print('Unmapped names',set(r['t'] for r in C if not r['i'])-src['genera'].keys())
print('Evidence',collections.Counter({k:len(set(r['t'] for r in top if r['h']==k)) for k in set(r['h'] for r in top)}))
with (root/'Regional overlap.csv').open('w',encoding='utf-8-sig',newline='') as fh:
 out=csv.writer(fh); out.writerow(['Subset','Level','Location','Matching distinct taxa','Mapped distinct taxa','Share (%)'])
 for subset,items in sets.items():
  total,counts,common=tally(items)
  print(subset,len(items),total,common,counts[0].most_common(3),counts[1].most_common(2))
  for j,level in enumerate(['Botanical area','Region','Continent']):
   for loc in sorted(set(x[j] for x in ar.values()),key=lambda x:(-counts[j][x],x)):
    n=counts[j][loc];out.writerow([subset,level,loc,n,total,round(100*n/total,1)])
# Equirectangular outlines. Small islands remain in the tables at any zoom.
def makepaths(folder):
 data=(folder/'level3.shp').read_bytes(); db=(folder/'level3.dbf').read_bytes()
 off=100;row=161;paths={}
 while off<len(data):
  size=struct.unpack_from('>i',data,off+4)[0]*2
  code=db[row+51:row+67].decode().strip();row+=99
  off+=8;poly=data[off:off+size];off+=size
  np,n=struct.unpack_from('<ii',poly,36);parts=[*struct.unpack_from('<%di'%np,poly,44),n]
  pts=list(struct.iter_unpack('<dd',poly[44+4*np:]))
  cmd=[]
  for start,stop in zip(parts,parts[1:]):
   ps=[]
   for x,y in pts[start:stop]:
    pt=(int(round((x+180)*10)),int(round((90-y)*10)))
    if not ps or pt!=ps[-1]:ps.append(pt)
   if len(ps)>=4:cmd.append('M'+' '.join('%d,%d'%pt for pt in ps)+'Z')
  if code in ar:paths[code]=''.join(cmd)
 assert set(ar)==set(paths)
 return paths
paths=makepaths(Path(sys.argv[1]))
if (P/'view.html').exists():
 html=(P/'view.html').read_text().replace('@@borders@@',(P/'borders1420.json').read_text())
 for key,d in [('data',C),('areas',ar),('taxa',src['taxa']),('paths',paths)]:html=html.replace('@@'+key+'@@',json.dumps(d,ensure_ascii=False,separators=(',',':')).replace('</','<\\/'))
 (root/'Voynich plant geography.html').write_text(html)
