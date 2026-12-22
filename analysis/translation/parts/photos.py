"""Lossless windows in the original orientation. No resampling."""
from pathlib import Path
import csv, subprocess, hashlib
D=Path(__file__).resolve().parent
R=D.parents[2]
scans={int(w['order']):w for w in csv.DictReader(open(R/'index.csv'))}
regions=[
 ('007','7024012–016',900,2290,1580,2580),
 ('043','43002001–003',215,330,855,705),
 ('096','96005001–007',1800,390,2475,795),
 ('126','126156001–006',6360,656,6910,1070),
 ('130','130045010–016',2310,710,2660,1110),
 ('130rev','130009001–007',705,420,1190,885),
 ('130back','130207008–130208006',6690,680,7280,1170),
 ('132back','132029006–132030006',1200,1640,1800,2180),
 ('149','149113001–006',1150,2650,2080,3540),
 ('156','156009032–038',6780,746,7510,1140),
 ('166near','166025021–027',1060,2420,1790,2780),
 ('177','177115001–006',375,1490,1240,2395),
 ('181','181119001–007',915,1450,2200,2390),
 ('189','189006022–028',830,390,1660,725),
 ('199','199006011–017',375,325,1070,663)]
with open(D/'photos.tsv','w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow(['detail','scan','folio','ink','window','local','yale','tiff_sha256','detail_sha256'])
    for name,ids,x,y,a,b in regions:
        n=int(name[:3]); z=scans[n]; fn=R/z['file']; out=D/(name+'.png')
        assert hashlib.sha256(fn.read_bytes()).hexdigest()==z['sha256']
        subprocess.run(['vips','crop',fn,out,str(x),str(y),str(a-x),str(b-y)],check=True)
        w.writerow([out.name,n,z['yale_label'],ids,f'{x},{y},{a},{b}','../../../'+z['file'],z['yale_original_url'],z['sha256'],hashlib.sha256(out.read_bytes()).hexdigest()])
