"""Concordance of the opening shared across the two decreases."""
from check import D, pages, forms, seq, reference, rows, used, save


def follow(pp):
    for scan,ll in pp.items():
        for l in ll:
            if not l or l[0].kind!='line':
                continue
            for i in range(len(l)-5):
                w=seq(l[i:i+6])
                if w[0] not in ('G2','G5') or w[1:3]!=('G296','G75') or w[3:] not in forms:
                    continue
                if not all(m.certain and m.seg==l[i].seg for m in l[i:i+6]):
                    continue
                j=i+6
                def inside(k):
                    return k<len(l) and l[k].seg==l[i].seg and l[k].certain
                tail=''
                if not inside(j):
                    nextbar='absent or unclear'
                    end=j
                elif l[j].base in ('G2','G5'):
                    nextbar=l[j].base
                    end=j+1
                    while inside(end) and l[end].base=='G296':
                        end+=1
                    if inside(end):
                        tail=end-j-1
                        end+=1
                else:
                    nextbar='different'
                    end=j+1
                mm=l[i:end]
                yield dict(known=int(scan in (161,189,196,199)),tip=forms[w[3:]],
                           opening=w[0],following=nextbar,extras=tail,
                           indexed_divisions=' '.join(str(k) for k,m in enumerate(mm,1) if m.after),
                           **reference(mm))


if __name__=='__main__':
    data=list(follow(pages()))
    assert used <= {int(x['scan']) for x in rows(D/'sources.tsv')}
    save(D/'follow.tsv',data)
