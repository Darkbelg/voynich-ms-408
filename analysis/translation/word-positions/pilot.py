"""Small position-only control. No MS 408 input. Python standard library."""
from collections import Counter, defaultdict
from pathlib import Path
import csv, hashlib, html, re

ROOT = Path(__file__).resolve().parent
SOURCES = ROOT.parent.parent / 'recipe-parallels/targeted/originals'
# Start at entry 2 in both versions, skipping the long inserted contents list.
TEXTS = {
    'materia-irish': (SOURCES/'G600005.html', 1079, 2666),
    'rosa-irish': (ROOT/'originals/G600008.html', 757, 2667),
    'materia-english': (SOURCES/'G600005.html', 5942, 7400),
    'rosa-english': (ROOT/'originals/T600008.html', 113, 2145),
}

def paragraphs(path, first, last):
    text = '\n'.join(path.read_text(encoding='latin-1').splitlines()[first-1:last])
    for pattern in (r'<sup\b.*?</sup>',r'<p align="right">.*?</p>',r'<h[1-6]\b.*?</h[1-6]>',r'<div align="right">.*?</div>'):
        text = re.sub(pattern, lambda m:'\n'*m[0].count('\n'), text, flags=re.I|re.S)
    blocks = list(re.finditer('<p>',text,re.I))
    for j,start in enumerate(blocks):
        part = text[start.end():blocks[j+1].start() if j+1<len(blocks) else None]
        part = html.unescape(re.sub('<[^>]+>', '', part))
        part = re.sub(r'\{[^}]*\}', ' ',part)
        words = re.findall(r"[^\W\d_]+(?:['’][^\W\d_]+)*|&",part.casefold())
        if len(words)>=10:
            yield first+text.count('\n',0,start.start()), words

def profiles(source):
    stats = defaultdict(Counter)
    sample = {}
    total = entries = 0
    for line,words in paragraphs(*source):
        entries+=1
        total+=len(words)
        for i,word in enumerate(words):
            sample.setdefault(word,line)
            stats[word][(3*(2*i+1))//(2*len(words))]+=1
    data = {}
    for w,c in stats.items():
        n=c.total()
        if n>=10:
            data[w]=(n,*(c[i] for i in range(3)),sample[w])
    return data,entries,total

def proportions(p):
    return [n/p[0] for n in p[1:4]]

def distance(p,q):
    return sum(abs(a-b) for a,b in zip(proportions(p),proportions(q)))/2

def write(file, rows):
    with (ROOT/file).open('w',newline='') as h:
        out=csv.DictWriter(h,delimiter='\t',fieldnames=rows[0].keys(),lineterminator='\n')
        out.writeheader()
        out.writerows(rows)

def main():
    for r in csv.DictReader((ROOT/'sources.tsv').open(),delimiter='\t'):
        assert hashlib.sha256((ROOT/r['path']).read_bytes()).hexdigest()==r['sha256']
    stats=[]; scores=[]
    for language in ('irish','english'):
        tables=[]
        for book in ('materia','rosa'):
            key=book+'-'+language
            data,n,t=profiles(TEXTS[key])
            tables.append(data)
            print(key,n,'paragraphs',t,'tokens',len(data),'eligible')
            for w,(cnt,a,b,c,line) in sorted(data.items()):
                stats.append(dict(text=key,form=w,count=cnt,early=a,middle=b,late=c,first_paragraph_line=line))
        train,test=tables
        for word in sorted(train.keys() & test.keys()):
            d=distance(train[word],test[word])
            comp=[distance(train[word],x) for x in test.values()]
            low=1+sum(x<d-1e-12 for x in comp)
            high=sum(x<=d+1e-12 for x in comp)
            scores.append(dict(language=language,form=word,source_n=train[word][0],target_n=test[word][0],
                best_rank=low,worst_rank=high,candidates=len(test),distance=round(d,6)))
        subset=[r for r in scores if r['language']==language]
        print(language, 'shared',len(subset),'top five including ties',sum(r['best_rank']<=5 for r in subset),
              'strict',sum(r['worst_rank']<=5 for r in subset))
    write('profiles.tsv',stats)
    write('recovery.tsv',scores)
if __name__=='__main__':
    main()
