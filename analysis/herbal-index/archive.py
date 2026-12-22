"""Trace each entry back through its original register and verify the archived file."""
from functools import lru_cache
from sources import ROOT,HERE,csv,hashlib,read,write

@lru_cache(None)
def register(path):
    lines={}
    with (ROOT/path).open(encoding='utf-8-sig', newline='') as f:
        reader=csv.reader(f,delimiter=',' if path.endswith('.csv') else '\t')
        fields=next(reader)
        while True:
            start=reader.line_num+1
            row=next(reader,None)
            if row is None:break
            lines[str(start)]=dict(zip(fields,row))
    return lines

@lru_cache(None)
def checksum(path):
    h=hashlib.sha256()
    with (ROOT/path).open('rb') as f:
        for chunk in iter(lambda:f.read(1024*1024),b''):
            h.update(chunk)
    return h.hexdigest()

def records(refs):
    for r in refs:
        path,line=r['register'].split('#L')
        info=register(path)[line]
        def field(*keys):
            return next((info[k] for k in keys if info.get(k)), '')
        creator=field('author_or_institution','institution','author_institution','provider','creator','creator_or_provider','institution_or_author')
        retrieved=field('retrieved','retrieval','retrieved_UTC','retrieved_utc','retrieved_or_attempted_utc')
        version=field('version','version_or_scope','locator','version_or_id','version_or_locator','version_or_location','location')
        if path.endswith('/monkshood/purdue.csv'):
            # Archive date is recorded in monkshood/README.md, section Archive.
            creator='Purdue University'
            retrieved='2026-12-18'
            version='Herbal Images · '+info['item']
        src=r['original'].split('#')[0]
        digest=checksum(src)
        assert info['sha256']==digest,(r['id'],path,line,src)
        assert creator and retrieved,(r['id'],info)
        yield dict(id=r['id'],institution_or_author=creator,retrieved=retrieved,version_or_location=version,
                   original=r['original'],url=r['url'],sha256=digest,register=r['register'])

if __name__=='__main__':
    write(HERE/'sources.tsv',records(read(HERE/'plants.tsv')))
    print('Verified',checksum.cache_info().currsize,'archived files')

