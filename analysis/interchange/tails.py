"""Do the closing shapes alone predict the same contrast elsewhere?"""
from test import *
X,Y='◇▲■●●★✚','◇▲■✦▼▼▷'
def audit(mode):
    rows=[]
    for f,n,row,end,x,y,a,d in pairs(mode):
        s,t=show(x),show(y)
        name='X' if s.endswith('★✚') else 'Y' if s.endswith('✦▼▼▷') else '-'
        for selection,z in [('terminal','X' if s.endswith('✚') else 'Y' if s.endswith('▷') else '-'),('tail',name)]:
            if z=='-':continue
            base=s[:-1] if selection=='terminal' else s[:-2] if z=='X' else s[:-4]
            rows.append(dict(scan=n,segment=words[a]['segment'],row=row,fold=f,scope=selection,class_=z,base=base,
               example=int(s in (X,Y)),left=s,right=t,triangle=int(t[0]=='◇'),start=marks[a][0][2],stop=marks[d][-1][2]))
    if mode=='book':save('tails-sites.tsv',rows)
    for sel in ('terminal','tail'):
        r=[d for d in rows if d['scope']==sel and not d['example']]
        for same in ('other','same base','same scan and base','length 7'):
            def key(d):return d['base'] if same=='same base' else (d['scan'],d['base'])
            if 'base' in same:
                both={key(d) for d in r if d['class_']=='X'}&{key(d) for d in r if d['class_']=='Y'}
                use=[d for d in r if key(d) in both and d['base']]
            elif same=='length 7':use=[d for d in r if len(d['left'])==7]
            else:use=r
            def values(z):return [d['triangle'] for d in use if d['class_']==z]
            x,y=values('X'),values('Y')
            def rate(v):return round(sum(v)/len(v),5) if v else None
            ex=Counter()
            for scan in {d['scan'] for d in use}:
                a,b=([d['triangle'] for d in use if d['scan']==scan and d['class_']==z] for z in ('X','Y'))
                if a and b:ex['high' if rate(a)>rate(b) else 'low' if rate(a)<rate(b) else 'tie']+=1
            yield dict(mode=mode,scope=sel,restriction=same,X_next=sum(x),X_count=len(x),X_rate=rate(x),
              Y_next=sum(y),Y_count=len(y),Y_rate=rate(y),higher=ex['high'],lower=ex['low'],tie=ex['tie'])
save('tails.tsv',[d for mode in ('book','clear','join') for d in audit(mode)])
