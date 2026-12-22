"""Ordered botanical name leads in Ó Cuinn's translated text. Keep editorial guesses distinct from MS 408."""
from pathlib import Path
import sys, html, random
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from corpus import *
from itertools import groupby
P=HERE.parent/'recipe-parallels'
D=HERE/'mixture'
def output(name,table,keys=None):
    save('mixture/'+name+'.tsv',table,keys)
def terms(slots):
    aliases={'White water lily':'water lily|water lilies','Wild strawberry':'strawberry|strawberries',
    'Bay laurel':'laurel','Bearded iris':'iris','Broadleaf plantain':'plantain','Ribwort plantain':'ribwort',
    'Early purple orchid':'orchis','Garden asparagus':'asparagus','Greater celandine':'celandine',
    'Common polypody':'polypody','Common vetch':'vetch','Hart’s-tongue fern':'hart’s tongue|hart’s-tongue',
    'Lords-and-ladies':'arum','Pedunculate oak':'oak','Salad burnet':'burnet','Spear thistle':'thistle',
    'Sweet violet':'violet|violets','Sea squill':'squill','Stinging nettle':'nettle|nettles',
    'Wild carrot':'carrot','Wood betony':'betony','Wild ginger':'asarabacca','Wood avens':'avens',
    'Sheep’s sorrel':'sorrel','Daisy':'daisies','Lily':'lilies'}
    blocks=['ox-eye daisy','oxeye daisy','ox-eye daisies','burnet saxifrage','water betony',
        'water parsnip','water mint','marsh mallow','wood sorrel','ribwort plantain','lesser celandine',
        'wild parsnip','wild garlic','sweet chestnut','milk thistle','sow thistle','marsh-mallow','water cress',
        'lily of the valley','water lily','water lilies','foreign burnet','black hellebore','white hellebore']
    norm=lambda x:re.sub('[^a-z]+',' ',x.lower()).strip()
    terms={norm(t):t for t in sorted(set(r['atlas_name'] for r in slots))}
    for key,options in aliases.items():
        for name in options.split('|'):terms.setdefault(norm(name),key)
    for t in blocks:terms.setdefault(norm(t),'-')
    output('lexicon',[dict(words=t,slot=k) for t,k in sorted(terms.items())])
    return {tuple(t.split()):k for t,k in terms.items()}
def historical(dictionary):
    text=(P/'targeted/originals/G600005.html').read_text(encoding='latin-1').split('\n')
    # Full translated entries, cut at the colophon. Source line numbers include blank lines.
    n=0;part=0;tokens=[]
    unnumbered={5972:7,6035:20,6752:160,6872:181,7057:220,7190:244}
    for no in range(5835,7401):
        s=text[no-1]
        if '<h2>' in s:break
        s=re.sub('<hr>.*?</[pP]>',' ',s)
        s=re.sub('<sup>.*?</sup>','',s)
        s=html.unescape(re.sub('<[^>]+>','',s)).strip()
        chapter=re.match(r'^(\d+)\.\s*',s)
        if chapter or no in unnumbered:
            new=int(chapter[1]) if chapter else unnumbered[no]
            assert new==n+1,(no,n,new)
            n=new;part=0
        for word in re.findall("[a-z]+",s.lower()):
            if word=='item':part+=1
            tokens.append((n,part,no,word))
    assert n==292
    examples=defaultdict(list)
    for (n,item),batch in groupby(tokens,lambda r:r[:2]):
        rr=list(batch)
        words=[r[-1] for r in rr]; names=[]
        i=0
        while i<len(words):
            for size in range(min(5,len(words)-i),0,-1):
                phrase=tuple(words[i:i+size])
                if phrase in dictionary:
                    names.append((i,i+size,dictionary[phrase]));i+=size
                    break
            else:i+=1
        for k in (2,3):
            for j in range(len(names)-k+1):
                ns=names[j:j+k]
                q=tuple(v[2] for v in ns)
                if '-' in q or len(set(q))!=k:continue
                if any(b[0]-a[1]>4 for a,b in zip(ns,ns[1:])): continue
                a,b=ns[0][0],ns[-1][1]
                examples[q].append(dict(chapter=n,item=item,first_line=rr[a][2],last_line=rr[b-1][2],order=' + '.join(q),text=' '.join(words[a:b])))
    output('pairs-source',[v for vv in examples.values() for v in vv])
    return examples
def main():
    slots=[r for r in rows(P/'formulas/slots.tsv') if r['atlas_name']]
    assert len(slots)==227
    source=historical(terms(slots))
    labels=[r['atlas_name'] for r in slots]
    windows={2:[],3:[]}
    for size,ix in windows.items():
        for i in range(len(slots)-size+1):
            ww=slots[i:i+size]
            if len(set((x['canister'],x['band'],x['scan']) for x in ww))==1 and int(ww[-1]['slot'])-int(ww[0]['slot'])==size-1:
                ix.append(i)
    tests=[];observations=[]
    for size,ix in windows.items():
        for backward in (0,1):
            def query(lab,i):
                q=tuple(lab[i:i+size])
                return q[::-1] if backward else q
            actual=0
            for i in ix:
                q=query(labels,i)
                if q not in source:continue
                actual+=1
                for item in source[q]:
                    observations.append(dict(vessel=slots[i]['canister'],band=slots[i]['band'],reverse=backward,
                        ids=' '.join('F'+r['drawing'].zfill(3) for r in slots[i:i+size]),**item))
            for method in ('scan','band'):
                blocks=defaultdict(list)
                for i,r in enumerate(slots):blocks[(r['scan'],r[method])].append(i)
                rng=random.Random(660177)
                dist=Counter()
                for _ in range(9999):
                    trial=list(labels)
                    for block in blocks.values():
                        values=[labels[i] for i in block]
                        rng.shuffle(values)
                        for i,v in zip(block,values):trial[i]=v
                    dist[sum(query(trial,i) in source for i in ix)]+=1
                ge=sum(v for k,v in dist.items() if k>=actual)
                tests.append(dict(length=size,reverse=backward,control=method,positions=len(ix),hits=actual,
                    expected=round(sum(k*v for k,v in dist.items())/9999,3),ge=ge,any=9999-dist[0],shuffles=9999,
                    p=(ge+1)/10000,adjusted=min(1.,8*(ge+1)/10000)))
    output('pairs-drawings',observations)
    output('sequence-tests',tests)
if __name__=='__main__':main()
