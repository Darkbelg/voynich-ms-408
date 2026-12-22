"""What the two readings of each candidate allow and an extension around the word."""
from choices import *
flower=('G2','G87','G3','G75')
small=('G2','G87','G54')
def repeats(q,k):
    i=0
    while i<len(q):
        if q[i:i+len(k)]!=k:i+=1;continue
        j=i+len(k)
        while q[j:j+len(k)]==k:j+=len(k)
        if j>i+len(k):yield i,j
        i=j
def main(pp):
    plants_by_key=plants()
    readers={letter:{r['key']:r for i in [1,2,3] for r in rows(HERE/f'reask-{i}{letter}/read.tsv')} for letter in 'ab'}
    lookup={m.ink:(i,l) for ll in pp.values() for l in ll for i,m in enumerate(l)}
    labels={int(r['word']):r for r in rows(VIS/'words.tsv')}
    sightings=[];frames=[];tails=[];many=[]
    def surrounding(t):return string([code([m])[0] if m.certain else "?" for m in t])
    for r in rows(D/'places.tsv'):
        key=r['key']
        a,b=[readers[x][key]['tip'] for x in 'ab']
        assert a in 'abux' and b in 'abux'
        agree=a if a==b else '?'
        p=plants_by_key[r['drawing']]
        i,l=lookup[int(r['start'])]
        g=labels[int(r['word'])]
        assert code(l[i:i+4])==flower
        sightings.append(dict(**r,first=a,second=b,agreed=agree,poppy=int(r['drawing'] in ('H010','H089','H121')),
                     folio=p['folio'],identification=p.get('name',''),left=g['before'],right=g['after'],
                     trial=int(any(addr(u)==r['ink'] for u in units([l],'trial'))),
                     prior=surrounding(l[max(i-10,0):i]),following=surrounding(l[i+4:i+14]),
                     local='../../../'+p['image'],yale=p['url']))
    for x,y in combinations(sightings,2):
        def common(ra,rb):
            n=0
            for a,b in zip(ra,rb):
                if a!=b or '?' in a:break
                n+=1
            return n
        left=common(x['prior'].split()[::-1],y['prior'].split()[::-1])
        right=common(x['following'].split(),y['following'].split())
        frames.append(dict(first=x['start'],second=y['start'],same_page=int(x['scan']==y['scan']),
             poppies=x['poppy']+y['poppy'],tips=x['agreed']+y['agreed'],left=left,right=right,
             length=left+right+4,actual=string((x['prior'].split()[-left:] if left else [])+list(flower)+x['following'].split()[:right])))
    for s,ll in pp.items():
        for l in ll:
            if l[0].kind!='line':continue
            q=code(l)
            for i,j in repeats(q,small):
                complete=[u for u in units([l]) if u[0].ink in {m.ink for m in l[i:j]}]
                following=next((u for u in units([l]) if j<len(q) and u[0]==l[j]),[])
                tails.append(dict(n=(j-i)//3,firm=int(ok(l[i:j])),whole=int(len(complete)==(j-i)//3 and all(code(u)==small for u in complete)),
                            before=string(q[max(0,i-6):i]),after=string(q[j:j+7]),next_word=string(code(following)),
                            candidate=int(q[j:j+4]==flower),return_count=count(code(following)),**loc(l[i:j])))
            for mode in ('index','trial'):
                w=list(units([l],mode))
                z=[code(u) if ok(u) else () for u in w]
                i=0
                while i<len(z):
                    j=i+1
                    while j<len(z) and z[j]==z[i]:j+=1
                    if j>=i+2 and z[i] and j<len(z) and z[j]:
                        c=count(z[j])
                        many.append(dict(mode=mode,n=j-i,repeat=string(z[i]),following=string(z[j]),slants=c,
                                   cups=z[j].count('G296'),**locations(w[i:j+1])))
                    i=j
    store('eyes',sightings);store('frames',sorted(frames,key=lambda x:-x['length']))
    store('echoes',tails);store('followers',many)
if __name__=='__main__':main(pages())
