"""Use the reviewed order from the reading book, restoring whole G13, aliases and parts as in stage 2."""
import csv,sys,re,collections
from pathlib import Path
here=Path(__file__).resolve().parent
a=here.parent
sys.path.insert(0,str(a/'translation'))
import corpus as c
book=c.pages()
words={int(w['word']):w for w in c.rows(c.VIS/'words.tsv')}
held={int(w['ink']) for w in c.rows(c.VIS/'held.tsv')}
def table(path,fields,rows):
    with path.open('w') as f:
        t=csv.writer(f,delimiter='\t',lineterminator='\n')
        t.writerow(fields.split()); t.writerows(rows)
def clear(g):return bool(g) and all(m.certain and m.ink not in held for m in g)
def sig(g):return tuple(m.strict for m in g)
def rep(t):return ' '.join(t) if t else '-'
def label(g):return words[g[0].word]['folio']
def sheet(s):
    if 121<=s<=134:return 'sky-'+str(121 if s<125 else 125 if s<129 else 129)
    if 155<=s<=158:return '85+86'
    if 175<=s<=182:return '99-102'
    if 159<=s<=166:return '87-90'
    if 167<=s<=174:return '93-96'
    n=int(re.search(r'(\d+)[rv]',src[s])[1])
    for lo,hi in [(1,8),(9,16),(17,24),(25,32),(33,40),(41,48),(49,56),(57,66),(67,68),(69,70),(71,74),(75,84),(103,116)]:
        if lo<=n<=hi:return '+'.join(map(str,sorted((n,lo+hi-n))))
    return str(n)
src={int(w['order']):w['yale_label'] for w in c.rows(a/'dictionary/10-review/corpus/sources.csv')}
def lines(mode):
    for s,ll in book.items():
        if 3<=s<=206:
            for l in ll:
                if l and l[0].kind=='line':
                    for seg,g in __import__('itertools').groupby(l,key=lambda m:m.seg):
                        yield s,list(c.units([list(g)],mode))
