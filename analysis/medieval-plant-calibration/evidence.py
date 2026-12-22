"""Generate offline evidence index, source ledger and score range comparison."""
import csv, hashlib, os
from pathlib import Path
from html import escape
from collections import Counter

def read(p,sep=','):
 with open(p,encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter=sep))

def local(p):
 assert Path(p).is_file()
 return os.path.relpath(p)

def check(p,h):
 assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h,p

archive=Path('../reproductive-tests/01-plants')
src={r['id']:r for r in read(archive/'sources.csv')}
cards=read('key.csv')
for j,k in enumerate(['1006077','1006130','1006155'],43):
 r=next(r for r in read('../../index.csv') if r['image_id']==k)
 cards.append(dict(card=f'P{j}',id=k,subject='f'+r['yale_label'],crop_pixels='0,0,'+r['width']+','+r['height'],masks_pixels='',strip=''))
ledger={}
for c in cards:
 k=c['id']
 r=src[k]
 p=local(archive/r['path'])
 if k not in ledger:check(p,r['sha256'])
 folio=r['creator'].split(', ')[-1] if k.startswith('E') else c['subject'] if len(k)>5 else 'f'+k+'r'
 c['folio']=folio
 version='Sloane MS 4016' if k.startswith('E') else 'MS 408' if len(k)>5 else 'Clm 5905 (1479)'
 ledger[k]=[p,r['creator'],version,folio,r['url'],r['via'],r['retrieved'],r['sha256']]
ref=next(r for r in read('../root-to-page/controls/sources.csv') if r['id']=='B')
p=local(Path('../root-to-page/controls')/ref['local_path'])
check(p,ref['sha256'])
ledger['B']=[p,ref['attribution'],ref['version_or_commit'],'opening paragraph',ref['source_url'],'',ref['retrieved'],ref['sha256']]
with open('sources.csv','w') as f:
 w=csv.writer(f)
 w.writerow('id local creator version location original via retrieved sha256'.split())
 for k,v in ledger.items():w.writerow([k]+v)

dec={k:(n,why) for k,n,why in (l.split(' ',2) for l in Path('decisions.txt').read_text().splitlines())}
ratings=read('ratings.csv')
op=[{r['card']:r for r in read('votes/open_'+a+'.tsv','\t')} for a in 'ab']
html=['''<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Which drawing fits the name?</title>
<style>body{max-width:980px;margin:auto;padding:20px;background:#fcfaf4;color:#292d28;font:16px/1.5 system-ui}h1,h2{font-family:Georgia,serif}a{color:#10665c}article{display:grid;grid-template-columns:30% auto;gap:22px;border-top:1px solid #ccc;padding:24px 0}img{width:100%;height:420px;object-fit:contain}td,th{padding:3px 9px;text-align:left}th{font-size:.84em}summary{cursor:pointer;color:#10665c}h2{margin:0}nav{display:flex;flex-wrap:wrap;gap:10px}small{color:#646358}@media(max-width:600px){article{display:block}img{height:300px}}</style>
<h1>Which drawing fits the name?</h1>
<p>Plant comparisons · 18 December 2026 · <a href="README.md">Study</a> · <a href="sources.csv">Sources</a> · <a href="ratings.csv">Traits</a></p>
<p>The two panels used different readers. For keyed drawings the first includes the intended group and the second leaves it out. Each score is a visual judgment out of 100. A dash in the open readings means no further proposal. The Voynich pages have no answer key.</p>''']
for title,func in [('Sloane',lambda c:c['id'].startswith('E')),('Auslasser',lambda c:len(c['id'])==3),('MS 408',lambda c:len(c['id'])>5)]:
 html.append('<p>'+title+'</p><nav>')
 for c in filter(func,cards):
  k=c['card']
  tag=dec.get(k,('?',))[0]
  html.append(f'<a href="#{k}">'+c['folio']+' '+('open' if tag=='-' else tag)+'</a>')
 html.append('</nav>')
for c in cards:
 k=c['card']
 n,why=dec.get(k,('?','No key. Transfer comparison only.'))
 p,creator,version,folio,url,*_=ledger[c['id']]
 label=c['strip']
 html.append(f'''<article id="{k}"><a href="cards/{k}.png"><img loading="lazy" src="cards/{k}.png" alt="{k}"></a><div>
 <small>{k} · {version} · {folio}</small><h2>{'Unresolved' if n=='-' else n}</h2><p>{escape(why)}</p>
 <a href="{p}">Full local scan</a> · <a href="{url}">Source</a>''')
 if label:
  html.append(f' · <a href="labels/{label}.jpg">Label {label}</a><p>Unaided proposals<br>')
  for o in op:
   html.append(' · '.join(o[k][field] for field in ('first','second','third'))+'<br>')
  html.append('</p>')
 html.append('<small>Source rectangle '+c['crop_pixels']+'</small>')
 for pair in ['ab','cd']:
  opts=sorted([r for r in ratings if r['card']==k and r['pair']==pair],key=lambda r:-float(r['score']))
  if not opts:continue
  html.append('<table><tr><th>Candidate</th><th>'+pair[0].upper()+'</th><th>'+pair[1].upper()+'</th><th>Mean</th></tr>')
  for r in opts:
   html.append('<tr>'+''.join('<td>'+r[f]+'</td>' for f in ['option','first_score','second_score','score'])+'</tr>')
  html.append('</table>')
 html.append('<details><summary>What the readers saw</summary>')
 for a in 'abcd':
  for r in read('votes/rank_'+a+'.tsv','\t'):
   if r['card']==k:html.append('<p><b>'+a.upper()+' · '+r['option']+'</b> '+escape(r['observation'])+'</p>')
 html.append('</details><a href="#">Back to index</a></div></article>')
Path('index.html').write_text('\n'.join(html))
with open('ranges.txt','w') as f:
 for name,kind,rank,score in [('Plant matches','Drawing','Rank','Visual match (%)'),('Historical plant matches','Section','Rank in historical reading','Revised visual %')]:
  vals=[int(r[score]) for r in read('../../'+name+'.csv') if r[kind]=='Herbal' and r[rank]=='1']
  print(name,len(vals),min(vals),max(vals),[sum(l<=x<h for x in vals) for l,h in [(0,40),(40,60),(60,80),(80,101)]],file=f)
