from pathlib import Path
import csv, subprocess, hashlib
D=Path(__file__).resolve().parent
P=D.parents[2]
sources={int(x['order']):x for x in csv.DictReader((P/'index.csv').open())}
for n,ctx,close in [(4,(220,2170,1500,795),(470,2450,600,245)),(88,(1020,150,1660,810),(1540,350,630,235)),(46,(620,830,2010,730),(1100,1070,1220,220))]:
 path=P/sources[n]['file']
 assert hashlib.file_digest(path.open('rb'),'sha256').hexdigest()==sources[n]['sha256']
 for name,box in (('context',ctx),('ink',close)):
  subprocess.run(['vips','crop',str(path),str(D/f'{name}{n}.png'),*map(str,box)],check=True)
 subprocess.run(['vips','resize',str(D/f'ink{n}.png'),str(D/f'zoom{n}.png'),'3' if n!=46 else '2'],check=True)
for n,name,box in [(4,'tip4',(546,2485,178,150)),(4,'later4',(779,2510,244,149)),(88,'later88',(1780,415,268,114)),(46,'last46',(1280,1144,268,110)),(46,'other46',(1990,1100,235,122))]:
 path=P/sources[n]['file']
 subprocess.run(['vips','crop',str(path),str(D/f'{name}-crop.png'),*map(str,box)],check=True)
 subprocess.run(['vips','resize',str(D/f'{name}-crop.png'),str(D/f'{name}.png'),'5'],check=True)
