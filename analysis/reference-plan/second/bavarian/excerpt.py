"""Preserve tokens and their immediately following editorial comments verbatim."""
from pathlib import Path
import tarfile, hashlib
BASE=Path(__file__).resolve().parent
archive_path=BASE.parents[2]/'germanic/ref/originals/ReF-v1.0.2.tar.gz'
assert hashlib.sha256(archive_path.read_bytes()).hexdigest()=='288a478d02de5796d14faa0b669879dc6bf67c47e2d7ee261815e15120b99f0e'
with tarfile.open(archive_path,'r|gz') as archive:
    for m in archive:
        if m.name!='./ReF-v1.0.2/ref-mlu/F252.xml':
            continue
        data=archive.extractfile(m).read()
        for start,end in [(14867,14869),(15512,15513)]:
            l=data.index(f'  <token id="t{start}"'.encode())
            r=data.index(f'  <token id="t{end}"'.encode())
            print(start, data[:l].count(b'\n')+1, data[:r].count(b'\n'))
            (BASE/f'F252-t{start}.txt').write_bytes(data[l:r])
        break
    else:
        raise ValueError('Missing F252')
