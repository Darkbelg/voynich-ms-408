"""Identify the input change against the historical sixth-division digests without editing books."""
from pathlib import Path
import hashlib, re
here=Path(__file__).resolve().parent
def verify(ledger):
    for line in ledger.read_text().splitlines():
        expected,name=line.split(None,1)
        data=(here.parent/name).read_bytes()
        if name=='../reading-book/readings.js':
            data,n=re.subn(rb'(16110100[27],"G3",)"G3b"',rb'\1""',data)
            assert n==2
        if name=='../parallel/book.js':
            data,n=re.subn(rb',"16110100[27]":"G3b"',b'',data)
            assert n==2
        assert hashlib.sha256(data).hexdigest()==expected,name
if __name__=='__main__':verify(here/'before-v01.sha256')
