"""Reproduce the 27-position search separately and compare decompressed output."""
from corpus import *
import search,tempfile,gzip
def run():
    with tempfile.TemporaryDirectory() as tmp:
        search.out=Path(tmp)
        search.summary(load(True))
        for f in sorted(search.out.iterdir()):
            original=D/'results'/f.name
            if f.suffix=='.gz':
                def checksum(p):
                    with gzip.open(p,'rb') as z:return hashlib.file_digest(z,'sha256').hexdigest()
            else:checksum=sha
            assert checksum(f)==checksum(original),f.name
            print(f.name,'identical',checksum(f))
if __name__=='__main__':run()
