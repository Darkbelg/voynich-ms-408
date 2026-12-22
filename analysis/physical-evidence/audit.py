from present import *
import hashlib
def sources():
    rows=read('comparisons.csv')
    assert len(rows)==80 and len(set(t['probe'] for t in rows))==80
    for line in Path('selection.sha256').read_text().splitlines():
        checksum,name=line.split()
        assert hashlib.sha256(Path(name).read_bytes()).hexdigest()==checksum
    reg={r['id']:r for r in selected()}
    used=[]
    for l,t in reg.items():
        caps={1,4,6,7,12,13}
        if l in 'AB DIL'.replace(' ',''):caps.update({2,3,5})
        if l=='I':caps.update([8,9,10,11])
        if l in 'BGHIKL':caps.update([39,46])
        for c in sorted(caps):
            r=band(t['folio'],c)
            assert ready(r)
            used.append(dict(id=l,**r))
        used.extend(dict(id=l,**r) for r in manifest if r['folio']==t['folio'] and r['group']=='rgb' and ready(r))
    write('sources.csv',used)
    scans=set(range(85,101))|set(range(180,208))|{48,50,51,52,54}
    scans.update(int(t['order']) for t in read('counterparts.csv'))
    scans.update(int(t['yale']) for t in windows)
    write('yale-sources.csv',[ys[i] for i in sorted(scans)])
    omit=[]
    for t in selected():
        groups=[r for r in rows if r['folio']!=t['folio'] and r['primary'] in ('agree','opposite')]
        omit.append(dict(omitted=t['folio'],opposite=sum(r['primary']=='opposite' for r in groups),definite=len(groups)))
    write('omit-face.csv',omit)
    print(len(used),'archival inputs',len(scans),'Yale records')
if __name__=='__main__':sources()
