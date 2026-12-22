"""Sample the long first-reader matches and partial controls. Do not retrain."""
from pathlib import Path
import random,csv,json
from PIL import Image,ImageDraw
T=Path(__file__).resolve().parent
def read(file):
 with open(T/file)as f:return list(csv.DictReader(f,delimiter='\t'if file.endswith('.tsv')else ','))
a=read('at-selection.csv')
current=read('observations.csv')
def select(score):
 return [r for r in a if not r['repeat'] and r['warning']=='0' and r['score']==score and r['condition']=='ok' and int(r['span'])>=120]
rng=random.Random(40821)
take=select('F')+rng.sample(select('P'),42);rng.shuffle(take)
def panels():
 with open(T/'follow.csv','w')as f:
  w=csv.writer(f);w.writerow(['item','id','first'])
  for j,r in enumerate(take):
   i=int(r['id']);w.writerow([j+1,i,r['score']])
   if j%10==0:sheet=Image.new('RGB',(1010,1510),'#faf7ed')
   y=(i-1)%10*151
   with Image.open(T/f's{(i-1)//10+1}.jpg')as src:sheet.paste(src.crop((36,y,1010,y+151)),(36,j%10*151))
   ImageDraw.Draw(sheet).text((3,j%10*151+58),str(j+1),fill='black')
   if j%10==9:sheet.save(T/f'p{j//10+1}.png')
def join():
 from collections import Counter
 results=read('second1.tsv')+read('second2.tsv')
 assert len(results)==len(take)==160
 key=read('follow.csv')
 for j,(r,b)in enumerate(zip(take,results),1):
  assert int(b['id'])==j and key[j-1]['id']==r['id'] and b['score'] in ('F','P','?','N') and b['visible'] and None not in b,(j,b)
  live=current[int(r['id'])-1]
  assert all(r[k]==live[k]for k in r if k!='warning')
  r['warning']=live['warning']
  r.update(second=b['score'],check=b['condition'],detail=b['visible'],item=j)
  live.update(r)
 print(Counter(r['score']+r['second']for r in take if r['warning']=='0'))
 dual=[r for r in take if r['score']==r['second']=='F' and r['check']=='ok' and r['warning']=='0']
 print('both usable',len(dual),Counter(r['view']for r in dual))
 with open(T/'checked.csv','w')as f:
  w=csv.DictWriter(f,fieldnames=take[0]);w.writeheader();w.writerows(take)
 (T/'index.js').write_text('const turned='+json.dumps([dict(r,warning=int(r['warning']))for r in current],ensure_ascii=False,separators=(',',':'))+';')
if __name__=='__main__':
 import sys
 panels()if 'panels'in sys.argv else join()
if __name__=='__main__' and 'panels' not in sys.argv:
 with open(T/'scans.csv','w') as f:
  w=csv.writer(f)
  w.writerow('scan reviewed usable check_cut possible_art unclear warning_either reverse_pair checked_twice agreed_usable link'.split())
  for n in range(1,214):
   rows=[r for r in current if int(r['scan'])==n]
   w.writerow([n,len(rows),*[sum(r['condition']==v for r in rows)for v in ('ok','cut','art','?')],
    sum(int(r['warning'])for r in rows),sum(bool(r['repeat'])for r in rows),sum('second'in r for r in rows),
    sum(r['warning']=='0' and not r['repeat'] and r['score']==r.get('second')=='F' and r['condition']==r['check']=='ok'for r in rows),
    f'../index.html#inventory/{n}/read'])
