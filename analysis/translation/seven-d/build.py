from pathlib import Path
import hashlib, csv, subprocess
dest=Path(__file__).resolve().parent
archive=dest.parents[1]/'north-italy/astroherbs'
lookup={r['path']:r for r in csv.DictReader(open(archive/'sources.tsv'),delimiter='\t')}
def sha(p):
 return hashlib.sha256(p.read_bytes()).hexdigest()
windows=[("1",'135r',138,294,1310,693),("2",'135r',138,687,1310,1148),("3",'135r',138,1142,1300,1494),("4a",'135r',138,1471,1290,1688),("4b",'135v',259,160,1400,319),("5",'135v',248,309,1400,692),("6",'135v',248,682,1400,1063),("7",'135v',248,1064,1400,1681),("8",'136r',169,121,1299,470)]
with (dest/'sources.tsv').open('w') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n')
 w.writerow('part folio x0 y0 x1 y1 local url institution version retrieved sha256 detail detail_sha256'.split())
 for label,fol,x,y,X,Y in windows:
    p=f'originals/{fol}.jpg'
    a=lookup[p]
    assert sha(archive/p)==a['sha256']
    out=dest/(label+'.png')
    temp=dest/'temp.png'
    subprocess.run(['vips','crop',archive/p,temp,*map(str,[x,y,X-x,Y-y])],check=True)
    subprocess.run(['vips','resize',temp,out,'1.45'],check=True)
    temp.unlink()
    w.writerow([label,fol,x,y,X,Y,'../../north-italy/astroherbs/'+p,a['url'],a['creator'],a['record'],a['retrieved_or_attempted_utc'],a['sha256'],out.name,sha(out)])
