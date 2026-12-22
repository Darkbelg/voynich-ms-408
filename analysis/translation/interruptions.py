"""Seven positions before an interruption. Plan in companions.md."""
from corpus import *
def main():
    d=plants()
    pp=pages()
    hscans={int(r['scan']) for k,r in d.items() if k.startswith('H')}
    pre=tuple('G1 G87 G3 G87 G54'.split())
    held={7,43,45,46}
    index={int(r['order']):r for r in rows(ROOT/'index.csv')}
    readings=[]
    counts=defaultdict(Counter)
    for scan,ll in pp.items():
        group='discovery' if scan in held else 'herbal' if scan in hscans else 'other'
        for line in ll:
            if not line or line[0].kind!='line': continue
            for i in range(len(line)-6):
                mm=line[i:i+7]
                if not all(m.certain for m in mm):continue
                end=i+7
                placement=('split within' if mm[0].seg!=mm[-1].seg else
                     'end of row' if end==len(line) else 'interruption' if mm[-1].seg!=line[end].seg else
                     'inside between runs' if mm[-1].after else 'inside run')
                c=counts[group,placement]
                c['eligible']+=1
                base=seq(mm,False)
                if base[:5]!=pre:continue
                c['prefix']+=1
                tail=('bowl' if base[5:]==('G64','G13') else 'tail' if base[5:]==('G64','G75') else 'other')
                strict=seq(mm)==pre+('G64','G13.2' if tail=='bowl' else 'G75')
                c[tail]+=1
                if strict: c['exact_'+tail]+=1
                if scan==50: c['plantain_prefix']+=1
                if scan==50 and tail!='other':c['plantain_seven']+=1
                more=line[end:end+3]
                readings.append(dict(scan=scan,folio=index[scan]['yale_label'],row=mm[0].line,
                    group=group,placement=placement,ending=tail,strict=int(strict),codes=' '.join(seq(mm)),
                    ink=addr(mm),box=boxes(mm),after=' '.join(seq(more)),after_ink=addr(more),
                    local=index[scan]['file'],url=index[scan]['yale_original_url']))
    save('interruptions.tsv',readings)
    save('placements.tsv',[dict(group=g,placement=p,**{f:c[f] for f in
        'eligible prefix bowl exact_bowl tail exact_tail other plantain_prefix plantain_seven'.split()})
          for (g,p),c in sorted(counts.items())])
if __name__=='__main__':main()
