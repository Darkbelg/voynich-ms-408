"""Preserve original edit addresses if a trial proposal or its grade changes."""
from .prepare import base
from ..model import rows, HERE, table

def compatibility(pages):
    old=base()
    previous=rows(old)
    current=rows(pages)
    for p in pages:
        s=p['scan']
        initial={}
        for row in previous.get(s,[]):
            for a in row.sites:
                initial[a.ink,a.part]=[*old[s-1]['evidence'][a.idx][:2],a.reason]
        changed={}
        for row in current.get(s,[]):
            for a in row.sites:
                prior=initial.pop((a.ink,a.part))
                if prior!=[*p['evidence'][a.idx][:2],a.reason]:
                    changed[a.idx]=prior
        assert not initial
        if changed:p['priorTrial']=changed
    for edition,source in [('edition4','sites.tsv'),('edition5','fifth.tsv'),('edition6','sixth.tsv'),('edition7','seventh.tsv'),('edition8','eighth.tsv'),('edition9','ninth.tsv'),('edition10','tenth.tsv'),('edition11','eleventh.tsv'),('edition12','twelfth.tsv'),('edition13','thirteenth.tsv'),('edition14','fourteenth.tsv'),('edition15','fifteenth.tsv'),('edition16','sixteenth.tsv'),('edition17','seventeenth.tsv'),('edition18','eighteenth.tsv'),('edition19','nineteenth.tsv'),('edition20','twentieth.tsv')]:
        for t in table(HERE/'carry/before'/source):
            p=pages[int(t['scan'])-1]
            idx=int(t['idx'])
            prior=[t['decision'],t['grade']]
            if prior!=list(p['evidence'][idx][:2]):
                assert p['priorTrial'][idx][:2]==prior
                p.setdefault(edition,{})[idx]=prior
