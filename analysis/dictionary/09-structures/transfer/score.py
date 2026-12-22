from pathlib import Path
import csv
D=Path(__file__).resolve().parent
key=list(csv.DictReader(open(D/'key.csv')))
judges=[{int(r['id']):r for r in csv.DictReader(open(D/f'{t}.tsv'),delimiter='\t')} for t in 'ab']
assert all(set(j)==set(range(1,130)) for j in judges)
for r in key:
 for feature in ['P','O']:
  x,y=[j[int(r['id'])][feature] for j in judges]
  r[feature]=x if x==y and x in ('10','01') else ''
 r['rule']=r['P'] or r['O']
 r['conflict']=int(bool(r['P'] and r['O'] and r['P']!=r['O']))
 r['ok']='' if not r['rule'] else int((r['rule']=='01')==(r['flip']=='180'))
with open(D/'outcomes.csv','w') as f:
 out=csv.DictWriter(f,fieldnames=key[0]);out.writeheader();out.writerows(key)
with open(D/'summary.tsv','w') as f:
 out=csv.writer(f,delimiter='\t');out.writerow('set cue right wrong keep flip abstain conflicts'.split())
 for s in ['158','175','176','plants','all']:
  rs=[r for r in key if s=='all' or r['scan']==s or (s=='plants' and r['scan']!='158')]
  for k in ('P','O','rule'):
   yes=[r for r in rs if r[k]]
   right=sum((r[k]=='01')==(r['flip']=='180') for r in yes)
   keep=sum(r['flip']=='0'for r in yes)
   scores=[s,k,right,len(yes)-right,keep,len(yes)-keep,len(rs)-len(yes),sum(r['conflict']for r in yes)]
   out.writerow(scores);print(*scores)
