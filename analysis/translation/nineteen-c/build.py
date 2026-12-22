from pathlib import Path
import csv, subprocess, hashlib
root=Path(__file__).resolve().parent
archive=root.parents[1]/'north-italy/astroherbs'
table=archive/'sources.tsv'
regions="""T 128r 83 180 1283 308
Z1a 128v 284 534 1442 714
Z1b 128v 298 1048 1430 1274
Z2 134r 140 584 1144 795
Z3 134r 118 1094 1110 1260
Z4 134r 141 1401 1119 1588
Z5 134v 323 565 1387 726
Z6 134v 347 1170 1406 1307
Z7 133r 105 123 1158 307
Z8 133r 113 1158 1235 1316
Z9 133v 363 131 1444 321
Z10 133v 380 465 1452 602
Z11 133v 379 693 1455 875
Z12 133v 366 1024 1411 1192
P1 141r 125 966 1249 1118
P2 141r 129 1390 1250 1595
P3 141v 259 482 1402 636
P4 141v 259 778 1383 933
P5 141v 250 1280 1351 1460
P6 140r 137 408 1264 587
P7 140r 131 1272 1223 1453
C 140v 262 818 1392 1049
X 135r 143 205 1280 404"""
with open(table) as s: 
 ledger={a['path']:(i,a) for i,a in enumerate(csv.DictReader(s,delimiter='\t'),2)}
def digest(p):
 return hashlib.sha256(p.read_bytes()).hexdigest()
with open(root/'sources.tsv','w') as f, open(root/'links.part','w') as l:
 w=csv.writer(f,delimiter='\t',lineterminator='\n')
 w.writerow('detail folio x0 y0 x1 y1 local url institution version retrieved_utc sha256 ledger_line detail_sha256'.split())
 seen=set()
 for line in regions.splitlines():
  tag,folio,*coords=line.split()
  x,y,X,Y=map(int,coords)
  p='originals/'+folio+'.jpg'
  n,a=ledger[p]
  assert digest(archive/p)==a['sha256']
  out=root/(tag+'.png')
  tmp=root/'tmp.png'
  subprocess.run(['vips','crop',archive/p,tmp,str(x),str(y),str(X-x),str(Y-y)],check=True)
  subprocess.run(['vips','resize',tmp,out,'1.6'],check=True)
  tmp.unlink()
  local='../../north-italy/astroherbs/'+p
  w.writerow([out.name,folio,x,y,X,Y,local,a['url'],a['creator'],a['record'],a['retrieved_or_attempted_utc'],a['sha256'],n,digest(out)])
  if folio not in seen:
    l.write(f"| [{folio}]({local}) | [British Library]({a['url']}) | [line {n}](../../north-italy/astroherbs/sources.tsv#L{n}) |\n")
    seen.add(folio)
# Side-by-side transcription control, stacked rows cropped from detail PNGs.
pieces=[]
for base,x,y in [('P2',110,112),('P4',110,84),('Z4',110,86),('Z5',10,110)]:
 p=root/(base+'.part.png')
 subprocess.run(['vips','crop',root/(base+'.png'),p,str(x),str(y),'430','84'],check=True)
 pieces.append(p)
subprocess.run(['vips','arrayjoin',' '.join(map(str,pieces)),root/'q.png','--across','1'],check=True)
subprocess.run(['vips','resize',root/'q.png',root/'ordinals.png','2.5'],check=True)
for p in pieces+[root/'q.png']: p.unlink()
