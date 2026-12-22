from common import *
import hashlib
def log():
    # Keep only paths actually used for interpretation. Extra previews have their own index.
    checks={r['path']:r for r in read(ms/'verification.csv')} if (ms/'verification.csv').exists() else {}
    used={str(path(r).relative_to(ms)):r for r in read('sources.csv')}
    for r in read('repeats.csv'):
        p=r['folio']+'/raw/'+r['file']
        used[p]=next(t for t in manifest if str(path(t).relative_to(ms))==p)
    rows=[]
    for p,r in sorted(used.items()):
        check=checks.get(p,{})
        assert ready(r)
        status='manifest size and final name'
        if check.get('result')=='verified' and r['sha256']==check.get('sha256'):status='verified in parent table'
        else:
            h=hashlib.sha256()
            with path(r).open('rb') as f:
                for block in iter(lambda:f.read(1024*1024),b''):h.update(block)
            assert h.hexdigest()==r['sha256']
            status='local SHA-256 verified'
        rows.append(dict(path=p,sha256=r['sha256'],basis=status))
    write('input-record.csv',rows)
    print(len(rows),'inputs,',sum(t['basis'].startswith('verified') for t in rows),'also in the verification table')
if __name__=='__main__':log()
