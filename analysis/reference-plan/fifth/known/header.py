from extract import *
from collections import defaultdict
with tarfile.open(ARCHIVE,'r|gz') as archive:
    for m in archive:
        if WITNESSES.get(m.name)!='F007':continue
        raw=archive.extractfile(m).read()
        q=ET.fromstring(raw)
        print([i for i in q.findtext('header').split(';') if '\\&3' in i])
        w=list(parse(raw))
        print('full counts')
        def norm(t):return t.lower().replace('ſ','s')
        words=Counter(norm(t[0]) for t in w if t)
        for p in ['pf','f','g','c','duc','flor','k','reg','spr','kar']:
            print(p,Counter({t:n for t,n in words.items() if t.startswith(p) and t.isalpha()}).most_common(28))
        print("neighbours")
        for t in ['f③','g③','ſpr③','Spr③','pf③','k③','reg③','Reg③','kauff③']:
            hits=[i for i,v in enumerate(w) if v and v[0]==t]
            print(t,len(hits), Counter(w[i-1][0] if w[i-1] else '-' for i in hits).most_common(10),Counter(w[i+1][0] if w[i+1] else '-' for i in hits).most_common(10))
        print('consecutives')
        for i,v in enumerate(w):
            if v and v[0].endswith('③') and w[i-1] and w[i-1][0].endswith('③'):
                print(v[4],v[6],' '.join(x[0] if x else '-' for x in w[i-4:i+5]))
        break
