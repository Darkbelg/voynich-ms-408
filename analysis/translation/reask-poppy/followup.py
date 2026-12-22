"""Exploratory. Written after noticing f29r on the burdock page."""
from pathlib import Path
from tempfile import TemporaryDirectory
from hashlib import sha256
import subprocess
from test import plants, ROOT, HERE, Q, pages, qualified, seq, addr, boxes, rows, write

def near():
    plantain = ('G64','G5','G296','G75')
    out = []
    for ll in pages().values():
        for line in ll:
            if not line or line[0].kind!='line':
                continue
            def starts(q):
                return [i for i in range(len(line)-3) if qualified(line[i:i+4]) and seq(line[i:i+4],False)==q]
            for a in starts(plantain):
                for b in starts(Q):
                    i,j=sorted([a,b])
                    span = line[i:j+4]
                    out.append(dict(scan=line[0].scan, line=line[0].line,
                                    first='plantain' if a==i else 'poppy', gap=j-i-4,
                                    ink=addr(span), box=boxes(span), versions=' '.join(seq(span)),
                                    word_ids=' '.join(str(m.word) for m in span),
                                    trial=' '.join(m.trial for m in span)))
    write('same-line',out)

def wider():
    partners = {}
    for r in rows(HERE.parent/'combinations.tsv'):
        terms = set(r['plants'].split())
        if '8' in terms and r['complete']=='yes':
            for k in terms-{'8'}:
                partners.setdefault(k,[]).append(r['id'])
    d = plants()
    context = {k:r['drawings'].split()[0] for r in rows(HERE.parent/'contexts.tsv')
               for k in r['drawings'].split() if k.startswith('H')}
    by = {r['panel']:r for r in rows(HERE/'panels.tsv')}
    out = []
    for k in sorted(context):
        pn = str(d[k].get('plant',''))
        if pn in partners:
            r = by[context[k]]
            out.append(dict(panel=k,name=d[k]['name'],folio=r['folio'],context=r['panel'],
                            index=r['index'],trial=r['trial'],records=' '.join(partners[pn])))
    write('wider',out)

def crops():
    def vips(*args):
        subprocess.run(['vips', *map(str,args)], check=True)
    for scan,name,box in [(57,'f29r',(330,430,1700,805)),(50,'f25v',(755,220,1070,500))]:
        record = next(r for r in rows(ROOT/'index.csv') if int(r['order'])==scan)
        vips('crop',ROOT/record['file'],HERE/(name+'.png'),*box)
    with TemporaryDirectory() as tmp:
        large = Path(tmp)/'zoom.png'
        part = Path(tmp)/'first.png'
        vips('crop',HERE/'f29r.png',part,0,64,555,294)
        vips('resize',part,HERE/'first.png',2,'--kernel','nearest')
        vips('resize',HERE/'f29r.png',large,2,'--kernel','nearest')
        for label,box in [('a',(610,300,500,280)),('b',(2210,295,453,306)),('c',(2290,1030,551,375))]:
            vips('crop',large,HERE/('zoom-'+label+'.png'),*box)

def provenance():
    def digest(p):
        return sha256(p.read_bytes()).hexdigest()
    files = [HERE/'test.py',HERE/'followup.py',HERE.parent/'corpus.py',HERE.parent/'nominations.tsv',
             HERE.parent/'combinations.tsv',ROOT/'PLANTS.md',ROOT/'analysis/reading-book/readings.js',
             ROOT/'analysis/dictionary/10-review/visual/symbols/current/locations.tsv',
             ROOT/'analysis/recipe-parallels/english/entries.tsv',ROOT/'analysis/herbal-index/voynich.tsv']
    files += sorted(HERE.glob('*.png'))
    write('checksums',[dict(file=str(p.relative_to(ROOT)),sha256=digest(p)) for p in files])
    for r in rows(HERE.parent/'plantain/sources.tsv'):
        if r['ref'] in ('50','57','165','172','160','102'):
            assert digest((HERE/r['local']).resolve()) == r['sha256']

if __name__ == '__main__':
    near()
    wider()
    crops()
    provenance()
