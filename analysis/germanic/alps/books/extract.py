"""Recover the reading text from each full edition, checking the split folio words."""
from pathlib import Path
import csv, re, hashlib, html
ROOT=Path(__file__).resolve().parent
works={'LekVodn':('Vodňany, KNM II F 2, ff. 259r–285v','herbal'),
       'LekFrantMuz':('Anonymous Franciscan, KNM IV H 28, ff. 27r–92v','medical'),
       'LekMuz_O_moci':('Urine and pulse, KNM IV H 28, ff. 1r–26r','medical'),
       'LekYale':('Remedies attributed to Křišťan, Mellon MS 9, ff. 69r–76v','medical'),
       'LekZen':('Women and children, Moravská zemská knihovna A 112','medical')}
def content(s):
    block=s.split('class="fulltextcontent">')[1].split('\n    </div>')[0].strip().replace('\n',' ')
    block=re.sub(r'<span class="info">\s*\{[^}]*\}<span class="tooltip">[^<]+</span></span>',' ',block)
    assert block.endswith('</div>'),block[-50:]
    folios=re.findall('class="info pb[^"]*"[^>]*>\\[([^]]+)\\]',block)
    assert folios
    def anchor(m):
        t=m[0]
        if 'class="info pb space"' in t: return ' '
        if 'class="info pb"' in t: return ''
        if 'obrázek nebo jiný' in t: return ' '
        assert 'collapseNotesTool' in t,t[:120]
        return ''
    block=re.sub('<a .*?</a>',anchor,block)
    block=re.sub('<span class="tooltip">[^<]*</span>','',block)
    assert 'tooltip' not in block
    block=re.sub(r'</?(?:p|h[1-6]|br|div)\b[^>]*>',' ',block)
    text=' '.join(html.unescape(re.sub('<[^>]+>','',block)).split())
    return folios,text.split()
def main():
    (ROOT/'data').mkdir(exist_ok=True)
    records,locations=[],[]
    for name,(work,genre) in works.items():
        lines=[]
        for i,r in enumerate(csv.DictReader((ROOT/(name+'.tsv')).open(),delimiter='\t'),1):
            p=ROOT/r['path']
            assert hashlib.sha256(p.read_bytes()).hexdigest()==r['sha256']
            folios,words=content(p.read_text())
            overlap=''
            if lines and folios[0]==prev and words[0]==lines[-1][-1]:
                assert words[0]==lines[-1][-1],(name,i,lines[-1][-2:],words[:2])
                overlap=words.pop(0)
            prev=folios[-1]
            locations.append([name,i,' '.join(folios),overlap,len(words),r['path'],r['url']])
            lines.append(words)
        path='data/'+name+'.txt'
        (ROOT/path).write_text(''.join(' '.join(t)+'\n' for t in lines))
        records.append([name,'Old Czech',work,genre,'editorial',path])
        print(name,sum(map(len,lines)),prev)
    for name,headers,data in [('works','id language work genre layer source',records),('locations','id line folios split_word tokens path url',locations)]:
        with (ROOT/(name+'.tsv')).open('w') as f:
            csv.writer(f,delimiter='\t',lineterminator='\n').writerows([headers.split()]+data)
if __name__=='__main__': main()
