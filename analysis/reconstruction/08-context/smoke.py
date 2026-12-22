"""One isolated pipeline exercise with development 61 and fabricated votes only."""
import os, tempfile, shutil
import validator as v
from pathlib import Path
src=v.rows('sources.csv')[0]
assert src['scan']=='61'
src['file']=str(Path(src['file']).resolve())
here=Path.cwd()
with tempfile.TemporaryDirectory(dir=here) as path:
    root=Path(path).resolve()
    for f in ('fit.json','features.json'):shutil.copyfile(f,root/f)
    v.ROOT=root
    os.chdir(root)
    v.seal(['fit.json','features.json'],'frozen.sha256')
    v.inputs=lambda:[src]
    v.save('coverage.csv',[src])
    v.locate_all()
    Path('reject.txt').write_text('0 3 16 19')
    v.lock()
    digest=v.sha(Path('lock.sha256').read_bytes())
    v.reveal()
    cases=v.rows('map.csv')
    for f in ['A.csv','B.csv']:
        v.save(f,[dict(id=t['id'],upper='N',body='U',reason='synthetic') for t in cases])
    v.evaluate()
    assert len(cases)==16 and len(list(Path('blind').glob('*.png')))==16
    assert digest==v.sha(Path('lock.sha256').read_bytes()) and len(v.rows('summary.csv'))==48
    print('Development scan 61 only. Stubbed source authorization, synthetic votes. Locate, lock, reveal and score OK. No external attestation or reserve used.')
    os.chdir(here)
