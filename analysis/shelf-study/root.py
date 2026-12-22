from labels import *
def roots(rows):
    classes={r['id']:r['class'] for r in read(D/'classes.tsv')}
    labs=[x for x in assigned(rows) if x['assigned']=='close' and '?' not in x['actual'] and not x['tentative']]
    cnt=Counter(classes[x['object']] for x in labs)
    seq=defaultdict(Counter)
    for x in labs:
        t=x['actual'].split()
        for u in set(tuple(t[j:j+n]) for n in (2,3,4) for j in range(len(t)-n+1)):
            seq[u][classes[x['object']]]+=1
    return cnt,seq
if __name__=='__main__':
    cnt,seq=roots(load())
    print(cnt)
    for k in ('root','leaf'):
        top=sorted(((v[k]/(v.total()+2),slug(t),dict(v)) for t,v in seq.items() if v[k]>=2),reverse=True)
        print(k,top[:6])
