"""Use the same agreement threshold on unhidden single neighbours."""
from .select import O,table,write
from collections import Counter
import re
def run():
    data=list(table(O/'observations.tsv'))
    out=[]
    for i,t in enumerate(data):
        if i%5==2:continue
        x=int(t['box'].split()[0])
        u,v=[t['reading'+k] for k in ('1','2')]
        a,b=u.strip('[]'),v.strip('[]')
        stem=lambda s:re.sub('([0-9])[abu]$',r'\1',s)
        clear=bool(re.fullmatch(r'G\d+[abu]?',a)) and all(abs(x-int(t['x'+k] or -999))<=12 for k in ('1','2'))
        status='multipart' if '+' in t['book'] else 'unseated' if not clear else 'firm' if u==v==a and not u.endswith('u') else 'suggested' if a==b else 'variant' if stem(a)==stem(b) else 'different'
        out.append(dict(t,state=status,match=int(a==t['book']) if status in ('firm','suggested') else '',stem=int(stem(a)==stem(t['book'])) if status in ('firm','suggested','variant') else ''))
    write(O/'controls.tsv',out)
    print(Counter(t['state'] for t in out))
    for labels,key in [(('firm',),'match'),(('firm','suggested'),'match'),(('firm','suggested','variant'),'stem')]:
        u=[t for t in out if t['state'] in labels]
        print(labels,key,len(u),sum(t[key] for t in u))
if __name__=='__main__':run()
