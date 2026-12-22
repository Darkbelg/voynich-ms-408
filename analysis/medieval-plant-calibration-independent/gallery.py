from html import escape as e
import csv
def rows(p,sep=','):return list(csv.DictReader(open(p),delimiter=sep))
cat={x['set']:x for x in rows('catalogue.csv')}
keys={x['card']:x for x in rows('key.csv')}
urls={x['path']:x['url'] for x in rows('sources.csv')}
results=rows('results.csv')
strict=set(open('corroborated.txt').readline().split())
votes={a:rows('votes/'+a+'.tsv','\t') for a in ('open1','open2','greek1','greek2','A','B','C','D')}
def link(p,t):return f'<a href="{e(p)}">{e(t)}</a>'
def img(p,t):return f'<a href="{e(p)}"><img loading="lazy" src="{e(p)}" alt="{e(t)}"><br>{e(t)}</a>'
def who(a):return link('votes/'+a+'.tsv',a)
with open('index.html','w') as f:
 def out(s):print(s,file=f)
 out('''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Reading a herbal blind · Evidence</title>
<style>body{margin:auto;max-width:980px;padding:3vw;background:#faf9f4;color:#202c2b;font:17px/1.5 system-ui}a{color:#08685d}h1,h2{font-family:Georgia,serif;line-height:1.15}section{border-top:2px solid #9fa998;margin-top:3em}nav{display:flex;flex-wrap:wrap;gap:.45em 1em}div{display:flex;gap:2%;align-items:end}div a{flex:1;text-align:center}img{max-width:100%;max-height:340px}summary{cursor:pointer;color:#08685d}table{width:100%;text-align:left;border-collapse:collapse;font-size:.93em}td,th{border-bottom:1px solid #c7cbc1;padding:.55em .25em;vertical-align:top}details{margin:.8em 0}small{color:#4d5a55}p{margin:.55em 0}#top{margin-top:0} @media(max-width:680px){div{display:block}div a{display:block;margin:1em auto}table{font-size:.77em}td{overflow-wrap:anywhere}}</style>
<h1 id="top">Can the drawing recover the name?</h1>
<p>24 illustrations from Morgan M.652 and two unkeyed Yale pages. Select a card to compare the original, the views each group received and their decisions. Images open at stored resolution. All evidence is local. Links marked “online” go to the publisher.</p>
<p><a href="README.md">Report</a> · <a href="protocol.md">Plan</a> · <a href="task.md">Scoring</a> · <a href="sources.csv">Sources</a> · <a href="results.csv">All scores</a> · <a href="pairs.csv">Paired views</a></p><nav>''')
 for k,x in keys.items():out(link('#'+k,k+' '+(x['genus'] if x['genus']!='?' else ('f29r' if k=='K16' else 'f41v'))))
 out('</nav>')
 for k,x in keys.items():
    i=x['set']
    p=x['file']
    c=cat.get(i)
    title='MS 408 · '+('f29r' if i=='0' else 'f41v') if not c else f"M.652 · {c['folio']} {c['position']} · {c['current']}"
    out(f'<section id="{k}"><h2>{k} &nbsp; {e(title)}</h2>')
    if c:
        out(f"<p>Purdue set {i} · {e(c['greek'])} · Source binomial {e(c['source'])} · {e(c['comment'])}</p>")
        out('<div>'+img(p,'Source')+img('cards/'+k+'.png','Picture readers')+img('labels/'+k+'.png','Greek readers')+'</div>')
        out('<p>'+link('originals/m652.html#imgdesc_'+i,'Catalogue')+' · '+link(urls['originals/m652.html']+'#imgdesc_'+i,'Purdue online')+' · '+link(urls[p],'Image online')+' · '+('Greek stem corroborated' if k in strict else 'Outside Greek subset')+'</p>')
    else:
        out('<div>'+img('cards/'+k+'.png','Whole page')+img('29r.png' if i=='0' else '41v.png','Detail')+'</div>')
        out('<p>Unkeyed · '+link(p,'TIFF')+' · '+link(urls[p],'Yale online')+'</p>')
    for a in votes:
        if a in 'ABCD':continue
        for r in votes[a]:
            if r['card']!=k:continue
            val=' · '.join(v for key,v in r.items() if key!='card' and v!='-')
            out('<p>'+who(a)+' &nbsp; '+e(val)+'</p>')
    out('<table><tr><th>Key</th><th>Readers and decisions</th><th>Mean resemblance</th><th>Lead</th></tr>')
    for r in results:
        if r['card']!=k:continue
        pick=' / '.join(who(a)+' '+b for a,b in zip(r['readers'],r['picks'].split('/')))
        out(f"<tr><td>{r['condition']}</td><td>{pick}</td><td>{r['scores'].replace('=', ' ').replace(' ', ' &nbsp; ')}</td><td>{r['gap']}</td></tr>")
    out('</table><details><summary>Individual scores and reasons</summary><small>Trait order is direction, number, colour, root, foliage, reproductive structure. x means unavailable.</small>')
    for a in 'ABCD':
        group=[r for r in votes[a] if r['card']==k]
        out('<p><b>'+a+'</b> '+e(group[0]['observation'])+' '+e(group[0]['flag'])+'</p>')
        for r in group:
            ratings=' '.join(r[t] for t in 'direction number colour root foliage structure'.split())
            out(f"<p>{r['option']} {r['score']} &nbsp; <small>[{ratings}]</small> &nbsp;{e(r['reason'])}</p>")
    out('</details><a href="#top">All cards ↑</a></section>')
 out('</html>')
