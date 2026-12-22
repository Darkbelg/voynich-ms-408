"""Publish records without treating coincident windows or shared features as identities."""
from assemble import *
rows=table(M/'observations.csv')
new={(int(r['scan']),r['box']):r for r in table(D/'ledger/inventory.csv')}
earlier={addr(r):r for r in table(D/'outlines/observations.csv')}
from outer_profile import supplement,search
supplement(rows,earlier)
groups=defaultdict(list)
records={}
for r in rows:
 k=addr(r);n,box=k;j=int(r['id'])
 b=boxes[k]
 current=new[k]
 state=current['coverage']
 profile=r['profile']
 second=earlier.get(k,{}).get('second','')
 extended=profile[:3]+r['inside']
 if not profile:reason='no profile'
 elif '?'in extended:reason='uncertain'
 elif profile[3]!='K':reason='profile warning'
 elif r['why']=='excluded':reason='excluded'
 elif (profile[1]=='N')!=(r['inside'][0]=='N'):reason='presence differs'
 elif any(r[a]not in ('','K')for a in ('recut','review')):reason='cut warning'
 else:reason=''
 # A repeat class only for comparable published features. Keep all raw fields separately.
 if not reason:groups[extended].append(r)
 records[k]=dict(id=j,scan=n,box=box,reader=r['reader'],first=r['inside'],checker=r['checker'],second=r['again'],profile=profile,earlier=second,flag=reason,assigned=state,kind=zones.get(b.get('zone'),{}).get('kind','drawn'),turn=zones.get(b.get('zone'),{}).get('ccw',str(b.get('turn',0))),sites=current['close'].split(),link=r['local'])
search(rows,records)
def stats(v):
 return len(v),len(set(r['scan']for r in v))
leads=[];families=[]
for code,v in groups.items():
 total,scans=stats(v)
 if scans<2:continue
 linked=[r for r in v if records[addr(r)]['sites']]
 families.append(dict(features=code,instances=total,scans=scans,close=len(linked),open=sum(records[addr(r)]['assigned']=='open'for r in v),second=sum(bool(r['again'])for r in v),disagree=sum(bool(r['again'])and r['inside']!=r['again'] for r in v),browse='../index.html#middles/'+code+'/0/0'))
 for r in v:
  k=addr(r);record=records[k];record['family']=code
  related=[item for s in linked if s['scan']!=r['scan']for item in records[addr(s)]['sites']]
  if related and record['assigned']=='open':
   leads.append(dict(id=record['id'],scan=record['scan'],box=record['box'],features=code,other_selections=' '.join(sorted(set(related))),source=record['link']))
dump('families.csv',sorted(families,key=lambda r:-r['scans']))
dump('leads.csv',leads)
sample={r['id']for r in leads}
print('families',len(families),'leads',len(leads))
allscans=defaultdict(list);seen=Counter()
for k,r in new.items():
 if k in records:
  o=records[k]
  usage='linked' if 'family'in o else 'single'if not o['flag']else 'outside'
 elif int(r['exposure_warning']):usage='exposure'
 elif k[0]in (2,207,208):usage='control'
 elif any(a<=k[0]<=a+5 for a in (37,83,127,145,178,195)):usage='reserved'
 else:raise ValueError(k)
 seen[usage]+=1
 allscans[k[0]].append((usage,r,records.get(k)))
print(seen)
scans=[]
for n in range(1,214):
 v=allscans[n];c=Counter(t for t,_,o in v);a=[o for _,_,o in v if o]
 scans.append(dict(scan=n,all_boxes=len(v),**{k:c[k]for k in ('reserved','control','exposure','outside','single','linked')},inspected=len(a),unresolved=sum(o['first']=='????'for o in a),twice=sum(bool(o['second'])for o in a),conflict=sum(bool(o['second'])and o['first']!=o['second']for o in a),open=sum(o['assigned']=='open'for o in a),linked_open=sum(o['assigned']=='open'and 'family'in o for o in a),leads=sum(o['id']in sample for o in a),link=f'../index.html#middles/*******/{n}/0'))
dump('scans.csv',scans)
print('totals',sum((Counter({k:v for k,v in r.items()if k not in ('scan','link')})for r in scans),Counter()))
# Compact on disk. Readers see the same fields as in observations.csv.
pred=defaultdict(dict)
for r in table(M/'predictions.csv'):
 pred[r['id']][r['model']]=int(r['predicted'])
out=[list(v.values())[:13]+[v.get('family',''),v['id']in sample]for v in records.values()]
(M/'data.js').write_text('const interiorList='+save(out)+';\nconst interiorForecast='+save(pred)+';\n')

