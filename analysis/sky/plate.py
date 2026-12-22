from prepare import *
import csv
data=list(csv.DictReader(open('challenge/centres.csv')))
# Hand points on views/reverse.jpg in clockwise sector order
reverse={'N':[(523,132),(625,126),(729,118),(532,233),(609,209),(697,205),(676,282),(592,311),(634,365)],
'NE':[(880,340)],
'E':[(924,562),(1003,517),(1087,509),(865,592),(1014,596),(1093,596),(946,636),(1061,677)],
'SE':[(935,795)],
'S':[(682,795),(727,834),(638,863),(705,907),(781,905),(640,996),(813,1013),(714,1053),(626,1077)],
'SW':[(470,905)],
'W':[(132,553),(212,589),(331,590),(178,653),(285,669),(393,640),(357,730),(268,758),(185,795)],
'NW':[(358,354)]}
with open('reverse.csv','w') as f:
 w=csv.writer(f);w.writerow(['scan','sector','x','y'])
 for key,points in reverse.items():
  for x,y in points:w.writerow([124,key,round(3510+x/.6),round(700+y/.6)])
def fig(i):
 if i==123:
  points=[(r['group'],(float(r['x_px'])-4620)*1690/2680,(float(r['y_px'])-440)*1684/2670) for r in data if r['panel']=='R']
  img='wheel';w,h=1690,1684
  xy={'N':(665,108),'NE':(1110,174),'E':(1520,440),'SE':(1420,1220),'S':(1230,1510),'SW':(352,1423),'W':(100,1009),'NW':(201,404),'mini':(426,446)}
 else:
  points=[(g,x,y) for g,ps in reverse.items() for x,y in ps]
  img='reverse';w,h=1254,1218
  xy={'N':(620,54),'NE':(974,324),'E':(1140,521),'SE':(1006,768),'S':(802,1080),'SW':(392,873),'W':(110,715),'NW':(268,388)}
 shapes=''
 for g,x,y in points:
  c='#00605e' if len(g)==1 else '#8a3026' if len(g)==2 else '#4e3b91'
  shapes+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{.019*w if g!="mini" else .006*w:.1f}" fill="none" stroke="{c}" stroke-width="{.003*w if g!="mini" else .0018*w:.1f}"/>'
 for g,(x,y) in xy.items():
  c='#00605e' if len(g)==1 else '#8a3026' if len(g)==2 else '#4e3b91'
  n=sum(s==g for s,_,_ in points)
  shapes+=f'<circle cx="{x}" cy="{y}" r="{.041*w}" fill="{c}"/><text x="{x}" y="{y+.018*w}" font-size="{.053*w}" text-anchor="middle" fill="white" font-weight="bold">{n}</text>'
 caption='f68r3 · 16 + 18 + 14 + 11 = 59' if i==123 else 'f68v2 · 9 + 8 + 9 + 9 = 35'
 return f'<figure><figcaption>{caption}</figcaption><div><img src="views/{img}.jpg" width="{w}" height="{h}" alt="{caption}"/><svg viewBox="0 0 {w} {h}">{shapes}</svg></div></figure>'
html='''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>MS 408 · Are the sectors repeated?</title>
<style>body{margin:0;font:14px/1.45 var(--font-sans,system-ui)}header{display:flex;align-items:center;gap:6px;flex-wrap:wrap;font-size:13px}label{cursor:pointer}input{vertical-align:middle}section{display:grid;grid-template-columns:1fr 1fr;gap:12px}figure{margin:0}figure div{position:relative}img{width:100%;height:auto;display:block;border-radius:var(--radius,6px)}svg{position:absolute;inset:0;width:100%;height:100%;pointer-events:none}body:has(input:not(:checked)) svg{display:none}figcaption{font-weight:600;margin:8px 0 5px}i{display:inline-block;width:10px;height:10px;border-radius:100%;margin-right:3px}small{color:var(--muted-foreground,inherit);display:block;margin-top:8px}@media(max-width:550px){section{grid-template-columns:1fr}}</style>
<body><header><label><input type="checkbox" checked> Show counts</label> <span><i style="background:#00605e"></i>Dense</span> <span><i style="background:#8a3026"></i>Sparse</span> <span><i style="background:#4e3b91"></i>Miniatures</span></header><section>'''+fig(123)+fig(124)+'''</section><small>Yale University Library · Beinecke MS 408 · Counts exclude the centre of each wheel.</small></body></html>'''
Path('counts.html').write_text(html)
