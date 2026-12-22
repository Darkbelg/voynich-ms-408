from page import *
def relative():
    # Coordinates on the 900 x 560 windows. Inspect light response, no synthetic RGB.
    areas={'A':[(293,235),(614,124),(360,179)],'B':[(405,350),(270,342),(357,220)],'C':[(661,444),(673,325),(520,460)],'D':[(680,358),(188,421),(532,391)],'E':[(636,251),(382,142),(342,338)],'G':[(345,184),(537,280),(604,167)],'H':[(168,265),(214,239),(219,302)],'I':[(658,313),(172,186),(85,184)],'K':[(411,181),(543,461),(341,164)],'L':[(488,266),(511,226),(450,266)]}
    out=[]
    for r in selected():
        l=r['id']
        for c in [1,4,6]:
            a=warp(raw(band(r['folio'],c)),matrix(r))
            def value(x,y):
                return np.median(a[2*y-8:2*y+8,2*x-8:2*x+8])
            (x,y),(u,v),(s,t)=areas[l]
            p,q,b=value(x,y),value(u,v),value(s,t)
            out.append(dict(id=l,folio=r['folio'],capture=c,xy=f'{x} {y}',second=f'{u} {v}',reference=f'{s} {t}',level=p,second_level=q,ground=b,signal=round(float(p/b),3),second_signal=round(float(q/b),3)))
    write('colour.csv',out)
if __name__=='__main__':relative()
