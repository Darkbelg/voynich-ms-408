"""Recount distinct label strings directly from the reading book by literal substring tests."""
from register import *
def verify():
    data=json.loads(raw.read_text().split('=',1)[1].strip().rstrip(';'))
    upper={int(x['scan']) for x in read(A/'herbal-index/voynich.tsv') if x['id'].startswith('H')}-{164}
    assert len(upper)>100
    labels=read(D/'results/placements.tsv')
    left={int(x['first']) for x in labels if x['assigned'] not in ['vessel','edge']}
    pieces=set();lines=[];forms=set()
    for page in data['pages']:
        for n,k,li in page['lines']:
            marks=[m for t in li for m in t[5]]
            plain=tuple((m[2] or m[1]) if not m[4] else '?' for m in marks)
            if marks[0][0] in left and k=='label' and '?' not in plain and len(plain)>=4:forms.add(plain)
            if page['scan'] in upper and k=='line':
                for group in li:
                    if all(m[1]!='?' and not m[4] for m in group[5]):pieces.add(tuple(m[2] or m[1] for m in group[5]))
                lines.append(plain)
    # Punctuation and the font play no role. A private internal index stands for each distinct assigned form.
    idx={c:chr(0xe001+i) for i,c in enumerate(sorted(set(x for row in lines+list(forms) for x in row)-{'?'}))}
    idx['?']='\n'
    key=lambda t:''.join(idx[c] for c in t)
    book='\n'.join(map(key,lines))
    result=[]
    for t in sorted(forms):
        seq=key(t)
        extra=any(re.search(seq[:i]+'.'+seq[i+1:],book) for i in range(len(t)))
        result.append((len(t),seq in book,t in pieces,extra))
    z=read(D/'results/distinct.tsv')
    for n in [4,5,6,7,8,9,10]:
        a=[x for x in result if x[0]>=n]
        total=[len(a),sum(x[1] for x in a),sum(x[2] for x in a),sum(x[3] for x in a)]
        expected={x['rule']:int(x['distinct']) for x in z if int(x['length'])==n and x['pure']=='1'}
        assert [total[i] for i in (0,1,3)]==[expected[k] for k in ('all','literal','one')]
        print(n,*total)
if __name__=='__main__':
    print('min_length unique exact complete_run at_most_one');verify()
