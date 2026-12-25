"""List the one-neighbour candidates and ensure no match silently crosses an omitted row."""
from pathlib import Path
import sys
from extract import HERE,table
sys.path.insert(0,str(HERE.parents[2]/'translation'))
import corpus as c
book=c.pages()
words={int(w['word']):w for w in c.rows(c.VIS/'words.tsv')}
sites=list(c.rows(HERE/'matches.tsv'))
sides={int(s[k])//1000000 for s in sites if s['set']=='index-strict' and '1' in (s['left'],s['right']) for k in ('first','second')}
src={int(w['order']):w for w in c.rows(HERE.parents[2]/'dictionary/10-review/corpus/sources.csv')}
sources=[];out=[]
for s in sorted(sides):
    x=src[s]
    sources.append([s,x['yale_label'],'../../../../'+x['file'],x['yale_original_url'],x['institution'],x['image_id'],x['retrieved'],x['sha256']])
    runs=list(c.units(book[s]))
    where={u[0].ink:i for i,u in enumerate(runs)}
    for t in sites:
        if t['set']!='index-strict' or '1' not in (t['left'],t['right']):continue
        for k in ('first','second'):
            if int(t[k])//1000000!=s:continue
            i=where[int(t[k])]
            j=i+2+(int(t['gap']) if k=='second' else 0)
            if k=='second': assert runs[j][0].ink==int(t['resume'])
            spans=runs[i-int(t['left']):j+1+int(t['right'])]
            for a,u in enumerate(spans,i-int(t['left'])):
                role='prior' if a<i else 'next' if a>j else '1' if a==i else '2' if a==i+1 else '3' if a==j else 'extra'
                out.append([t['first'],k,s,u[0].line,role,c.addr(u),c.boxes(u),' '.join(c.seq(u)),words[u[0].word]['before'],words[u[0].word]['after']])
table('sources.tsv','scan folio local original author version retrieved sha256',sources)
table('sites.tsv','pair side scan line role ink box reading before after',out)
