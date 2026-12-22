"""Cross-reference literal catalogue names, modern taxa and reviewed keys separately."""
import re,unicodedata
from collections import defaultdict
def fold(text):
    text=unicodedata.normalize("NFKD", text.casefold().replace("æ","ae").replace("œ","oe"))
    return ' '.join(re.findall('[a-z0-9]+',''.join(c for c in text if not unicodedata.combining(c))))
def parts(s):
    return [t.strip() for t in re.split(r'[|;/,]',s) if t.strip()]
def latin(text):
    for piece in parts(text):
        p=re.sub(r'^(?:(?:cf|aff|possibly|probably)\.?\s+|[?(\s])+','',piece)
        m=re.match(r"^([A-Z][a-z]{2,})(?:\s+([a-zA-Z][a-z-]{2,}))?",p)
        if not m:continue
        genus,ep=m.groups()
        if ep:ep=ep.lower()
        if genus.lower() in {'unidentified','unknown','possibly','other','unresolved','the','probably','not','genus','non','and','family','one','see','plant','two','none'} or genus.endswith('aceae'):continue
        if ep in ('spp','ssp','subsp','species','var','sect','and','group','with','possibly','unknown','probably','hybrid','sensu','not','vel','cultivar','auct','agg'):ep=None
        yield genus,ep

def make_links(voy,refs,proposals,keys):
    valid={v['id'] for v in voy}
    bridge=defaultdict(list)
    for i,k in enumerate(keys,2): bridge[fold(k['label'])].append((i,k['taxon']))
    known=defaultdict(set)
    for r in refs+proposals:
        for g,e in latin(r['taxon']):known[g].add(e)
    stop={'unknown','unidentified','unnamed','plant','herb','flower','root','roots','tree','shrub','grass','possibly','no name','fern','leaves','fruit','herba','none','not identified','vine','herbs','flowers','bulb','fragment'}
    def keys_for(r):
        out={}
        def add(kind,word,k=''):out.setdefault((kind,word),k)
        def addtax(tx,k=''):
            for g,e in latin(tx):
                if e:add('binomial',g+' '+e,k)
                add('genus',g,k)
        addtax(r['taxon'])
        for col in ['common','label']:
            for t in parts(r.get(col,'')):
                word=fold(t)
                if len(word)<3 or word in stop: continue
                add('wording',word)
                if not r['taxon'] and word.capitalize() in known and word not in bridge:add('genus',word.capitalize())
                if not r['taxon']:
                    for g,e in latin(t):
                        if g in known and e and e in known[g]:addtax(g+' '+e)
                    for n,taxon in bridge.get(word,[]) or bridge.get(word.removeprefix('de '),[]):
                        addtax(taxon,str(n))
        return out
    table=defaultdict(list)
    for r in refs:
        for term,k in keys_for(r).items():
            table[term].append((r['id'],k))
    by_pair=defaultdict(list)
    for p in proposals:
        for vid in p['targets'].split('|'):
            if not vid:continue
            assert vid in valid,(vid,p)
            matches=defaultdict(list)
            for (method,term),key in keys_for(p).items():
                for rid,k in table[method,term]:
                    matches[rid].append((method,term,key,k))
            for rid,reasons in matches.items():
                for method,term,key,k in reasons:
                    if method=='genus' and any(m=='binomial' and t.split()[0]==term for m,t,*_ in reasons):continue
                    by_pair[vid,rid].append((p['id'],method,term,key,k))
    return by_pair
