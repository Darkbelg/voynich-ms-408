"""Look for the apparent success away from the original pair after scoring."""
from labels import *
import hashlib
def main():
    pages=collect()
    label=pages[162][16231001].seq
    assert label==('G2','G296','G87','G64','G75')
    out=[];single=[]
    for n,runs in pages.items():
        byseg=defaultdict(list)
        for w in runs.values():
            byseg[w.segment].extend((g,w,item) for g,item in zip(w.seq,w.items))
        for seg,marks in byseg.items():
            for j in range(len(marks)-len(label)+1):
                hit=marks[j:j+len(label)]
                if tuple(g for g,w,m in hit)!=label:continue
                l=hit[0][1];r=hit[-1][1]
                before=marks[j-1] if j else None
                if before and before[1].r!=l.r and before[1].r+1!=l.r:before=None
                # Do not silently jump over held runs.
                if any(b[1].r-a[1].r not in (0,1) for a,b in zip(hit,hit[1:])):continue
                text=' '.join(m[2] for g,w,m in hit)
                out.append(dict(scan=n,folio=grounding.INDEX[n]['yale_label'],segment=seg,
                  position=j+1,run=l.r,preceding=before[0] if before else '-',previous_ink=before[2][2] if before else '-',
                  left=l.before if l.items[0]==hit[0][2] else 'internal',right=r.after if r.items[-1]==hit[-1][2] else 'internal',
                  entire=int(l.r==r.r and l.seq==label),ink=text,x=hit[0][2][7],y=hit[0][2][8]))
    save(RES/'label-repeats.tsv',out)
    print(len(out),'contexts',Counter(r['preceding'] for r in out))
    print(sum(r['entire'] for r in out),'complete',Counter(r['folio'] for r in out if r['preceding']=='G7'))
    manifest=[r for r in read(ROOT.parent/'grounding/sources.tsv') if 3<=int(r['order'])<=205]
    assert len(manifest)==203
    for r in manifest:
        f=ROOT/r['file']
        assert f.exists() and f.stat().st_size==int(r['bytes'])
    save(ROOT/'sources.tsv',manifest)
if __name__=='__main__':main()
