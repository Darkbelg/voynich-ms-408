"""Run with python3 analysis/green/assess.py /path/to/ZL3b-n.txt
Source https://www.voynich.nu/data/ZL3b-n.txt (13 May 2025).
Uses NumPy and Pillow. Requires the local Yale scans and historical atlas CSV.
"""
import csv, collections, hashlib, re, sys
from pathlib import Path
import numpy as np
from PIL import Image

D=Path(__file__).resolve().parent
root=D.parents[1]
transcription=Path(sys.argv[1])
if hashlib.sha256(transcription.read_bytes()).hexdigest()!='bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc':
 raise ValueError('Expected ZL3b-n, 13 May 2025')
# Count each page once. Crop only foldouts sharing a scan with other pages.
files={}
for row in csv.DictReader(open(root/'Historical plant matches.csv',encoding='utf-8-sig')):
 if row['Section']=='Herbal':
  folio=row['Folio']; files[folio]=(row['Source TIFF'],tuple(int(row[k])for k in ['Crop left','Top','Right','Bottom']) if folio in ['f90r1','f90r2','f94v','f95r1','f95r2'] else None)
for row in csv.DictReader(open(root/'index.csv')):
 if 135<=int(row['order'])<=154: files['f'+row['yale_label']]=(row['file'],None)
with (D/'coverage.csv').open('w') as stream:
 w=csv.writer(stream); w.writerow(['folio','green','strict','url'])
 for f,(fn,crop) in files.items():
  with Image.open(root/fn) as img:
   if crop:img=img.crop(crop)
   img.thumbnail((520,680))
   img=img.convert('RGB')
   r,g,b=np.asarray(img,dtype=np.int16).transpose(2,0,1)
   ok=(g>38)&(g<230)
   green=(g-r>=6)&(g-b>=10)&ok
   strict=(g-r>=15)&(g-b>=15)&ok
   w.writerow([f,*[round(m.mean()*100,6)for m in (green,strict)],'https://collections.library.yale.edu/download/tiff/'+fn.split('_')[-1].split('.')[0]])

scores={r['folio']:r for r in csv.DictReader(open(D/'coverage.csv'))}
def parse(split=True):
 meta={};texts=collections.defaultdict(list);lines={}
 for line in transcription.read_text(encoding='latin-1').splitlines():
  a=re.match(r'<(f\w+)>',line)
  if a:
   meta[a[1]]=dict(re.findall(r'\$(\w)=(\w)',line)); continue
  a=re.match(r'<((f\w+)\.\d+),.(\w).>\s+(.*)',line)
  if not a:continue
  locus,f,kind,s=a.groups()
  s=re.sub('<!.*?>|<%>|<\$>','',s).replace('<->','.').replace('<~>','.')
  s=re.sub(r'\[[^]]*\]','?',s)
  s=s.translate(str.maketrans('','','{}\'')).replace(',','.' if split else '')
  words=[t if re.fullmatch('[a-z]+',t) else '?' for t in s.split('.') if t]
  lines[locus]=words
  if kind=='P':texts[f].extend([t for t in words if t!='?'])
 return meta,texts,lines
meta,texts,lines=parse()
herbs=[f for f in scores if meta[f]['I']=='H' and meta[f].get('L') and texts[f]]
baths=[f for f in scores if meta[f]['I']=='B' and texts[f]]
def green(f):return float(scores[f]['green'])
def compare(folios,word):
 return [(len(part),sum(word in texts[f]for f in part)) for part in np.array_split(sorted(folios,key=green),2)]
print(len(lines),len(herbs),len(baths),[f for f in scores if f not in herbs+baths],sum(len(texts[f])for f in herbs))
for seq in ['ios','an','on','ios an','an on','ios an on','iosanon','okol','otaly']:
 seq=seq.split();hits=[loc for loc,words in lines.items() for i in range(len(words)) if words[i:i+len(seq)]==seq]
 print(seq,len(hits),hits[:6])
for word in ['ios','an','on','okol','otaly']:
 print(word,sum(word in texts[f]for f in herbs),compare(herbs,word),compare(baths,word))
# Stratify A and B pages separately into bins by word count to limit text length effects.
def screen(texts,measure='green'):
 vocab=sorted(k for k,v in collections.Counter(t for f in herbs for t in set(texts[f])).items() if v>=8)
 groups=[]
 for lang in ['A','B']:
  ff=sorted([f for f in herbs if meta[f]['L']==lang],key=lambda f:len(texts[f]))
  groups.extend(np.array_split(ff,round(len(ff)/12)))
 # Center binary presence by stratum and correlate with within-stratum green ranks.
 n=20000;rng=np.random.default_rng(1420)
 perm=np.zeros((n+1,len(vocab))); var=np.zeros(len(vocab))
 for ff in groups:
  v=np.array([[t in texts[f] for t in vocab] for f in ff],float)
  v-=v.mean(0)
  g=np.array([float(scores[f][measure]) for f in ff])
  g=np.sign(g[:,None]-g[None,:]).sum(1)/len(g)
  var+=np.sum(v*v,axis=0)*np.sum(g*g)/(len(g)-1)
  order=rng.random((n,len(ff))).argsort(axis=1)
  perm+=np.einsum('ij,jk->ik',np.vstack([g,g[order]]),v)
 assert np.isfinite(perm).all() and (var>0).all()
 z=perm/np.sqrt(var); mx=z[1:].max(1)
 out={}
 for i in (-z[0]).argsort():
  t=vocab[i]
  out[t]=[t,round(z[0,i],3),round((1+(z[1:,i]>=z[0,i]-1e-10).sum())/(n+1),5),round((1+(mx>=z[0,i]-1e-10).sum())/(n+1),5),sum(t in texts[f]for f in herbs)]
 print(measure,len(vocab),'forms. Leading form and adjusted p:', next(iter(out)),next(iter(out.values()))[3])
 return out
out=screen(texts)
other=screen(parse(False)[1])
strong=screen(texts,'strict')

with (D/'screen.csv').open('w')as file:
 w=csv.writer(file);w.writerow(['EVA','Stratified score','Raw p','Adjusted p','Herbal pages','Score joining uncertain spaces','Score stricter green','Bath pages'])
 for t,row in out.items():w.writerow(row+[other.get(t,['',''])[1],strong[t][1],sum(t in texts[f] for f in baths)])
with (D/'observations.csv').open('w')as file:
 w=csv.writer(file);show=['ios','an','on','okol','otaly']+list(out)[:5]
 w.writerow(['Folio','Section','Currier','Green %','Strict green %','Paragraph tokens',*show,'Yale scan'])
 for f in herbs+baths:w.writerow([f,meta[f]['I'],meta[f]['L'],green(f),scores[f]['strict'],len(texts[f]),*[texts[f].count(t) for t in show],scores[f]['url']])
