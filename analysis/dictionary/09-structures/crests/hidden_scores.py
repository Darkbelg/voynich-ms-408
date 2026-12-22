from mask import *
def results():
 key=table(H/'key.csv');data={}
 for m in ['blind','open']:
  for j in ('a','b'):
   lines=csv.reader((H/m/f'{j}.tsv').open(),delimiter='\t')
   items=list(lines)
   assert [int(r[0])for r in items]==list(range(1,len(key)+1))
   for r,k in zip(items,key):
    assert len(r)==(3 if m=='blind'else 4) and r[-1],r
    v=''.join(r[1:-1]);assert set(v)<=set('AB?'if m=='blind'else 'HBX?')
    k[m+j]=v;k[m+j+'_reason']=r[-1]
 for k in key:
  k['first']='A';k['coin']='?'
  k['strict']=int(k['opena']==k['openb']==('HB'if k['hook']=='A'else 'BH'))
  k['link']='../../index.html#hiddenBar/'+k['trial']
 write('hidden/votes.csv',key)
 out=[]
 methods=['blinda','blindb','first','coin','width','space','left','right']
 for mode in ('all','strict'):
  base=[r for r in key if mode=='all'or r['strict']]
  for group in ('all','1','2','3','4','5'):
   rows=[r for r in base if group=='all'or r['section']==group]
   for m in methods:
    win=sum(r[m]==r['hook']for r in rows);tie=sum(r[m]=='?'for r in rows)
    out.append(dict(set=mode,layout=group,rule=m,total=len(rows),win=win,miss=len(rows)-tie-win,tied=tie,score=win+tie/2))
    if group=='all':print(mode,m,len(rows),win,tie,win+tie/2)
 write('hidden/results.csv',out)
 out=[]
 for mode in ('all','strict'):
  for a in ('blinda','blindb'):
   for b in methods:
    if b in ('coin',a):continue
    rows=[r for r in key if (mode=='all'or r['strict'])and '?'not in (r[a],r[b])]
    out.append(dict(set=mode,reader=a,rule=b,n=len(rows),hits=sum(r[a]==r['hook']for r in rows),baseline=sum(r[b]==r['hook']for r in rows),reader_only=sum(r[a]==r['hook']!=r[b]for r in rows),rule_only=sum(r[b]==r['hook']!=r[a]for r in rows)))
 write('hidden/decided.csv',out)
 (H/'data.js').write_text('const hiddenBars='+save(key)+';')
if __name__=='__main__':results()
