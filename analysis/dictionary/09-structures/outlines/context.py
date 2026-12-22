"""Reproduce the passage illustrations and addressable forecasts. Does a cue transfer across scans?"""
from pairing import *
from PIL import Image
for i,b in [(185,(250,100,2450,390)),(137,(1250,600,2380,860)),(136,(1870,333,2504,610)),(186,(730,150,1470,407)),(192,(970,220,1650,487)),(152,(630,423,2730,815)),(157,(263,476,2230,835)),(157,(263,2380,2230,2740))]:
 with Image.open(D/pages[i-1]['file']) as im:
  dest=T/f'{i}-{b[1]}.png' if i in (152,157)else T/f'return/{i}.png'
  im.crop(b).save(dest)
guesses=defaultdict(dict)
for r in read(T/'guesses.csv',','):
 k=(int(r['scan']),r['first'],r['second'],int(r['gap']))
 guesses[k][r['task'],r['model']]=r
scores=[];recs=defaultdict(Counter)
for k,rs in guesses.items():
 v=[*k]
 for task in ('inside_right','inside_left','across_right','across_left'):
  models=['layout','other','height','combined'] if task.startswith('inside')else ['layout','gap','facing','all_three']
  v.append(rs[task,'pool']['target']+''.join(rs[task,m]['forecast']for m in models))
 scores.append(v)
 r=rs['across_right','facing'];s=rs['across_right','gap']
 assert len(rs)==20
 for scan in ('all',k[0]):
  for src in ('all',r['profile1'][2]):
   z=recs[scan,src]
   z['total']+=1;z[r['target']]+=1;z['facing']+=int(r['hit']);z['gap']+=int(s['hit']);z['different']+=r['forecast']!=s['forecast']
(T/'forecast.js').write_text('const edgeScores='+save(scores)+';')
with open(T/'transfer.csv','w')as f:
 w=csv.writer(f);order='total gap facing different A O D U X S B C T Z'.split()
 w.writerow(['scan','edge',*order])
 for k,z in recs.items():w.writerow([*k,*[z[t]for t in order]])
for a in ('all','D','U'):
 print(a,recs['all',a],Counter((z['facing']>z['gap'])-(z['facing']<z['gap'])for (n,u),z in recs.items()if u==a and n!='all'))
current=read(D/'ledger/inventory.csv',',')
status={(int(r['scan']),r['box']):r for r in current}
assert not any(int(status[n,k]['exposure_warning'])for r in read(T/'pairs.csv',',')for n in [int(r['scan'])]for k in (r['first'],r['second']))
with open(T/'remaining.csv','w')as f:
 w=csv.writer(f);w.writerow('scan all_open profile_ok profile_flag profile_warning turn_review turn_warning original_blocks other_warning controls outstanding link'.split())
 turns={(int(r['scan']),r['box'])for r in read(D/'turns/observations.csv',',')}
 obs={(int(r['scan']),r['box']):r['profile']for r in read(T/'observations.csv',',')}
 totals=Counter()
 for n in range(1,214):
  c=Counter()
  for b in maps[str(n)]:
   k=n,b['id'];r=status[k];warn=int(r['exposure_warning'])
   if r['coverage']!='open':continue
   c['open']+=1
   cat=('profile_warning' if warn else 'profile_ok' if obs[k][-1]=='K' else 'profile_flag') if k in obs else ('turn_warning'if warn else 'turn_review') if k in turns else 'original_blocks' if any(j<=n<j+6 for j in (37,83,127,145,178,195)) else 'other_warning' if warn else 'controls' if n in (2,207,208)else 'outstanding'
   c[cat]+=1
  totals.update(c)
  w.writerow([n,*[c[t]for t in 'open profile_ok profile_flag profile_warning turn_review turn_warning original_blocks other_warning controls outstanding'.split()],f'../index.html#inventory/{n}/open'])
print(totals)
