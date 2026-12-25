"""Rebuild Latin samples offline using the Python standard library."""
from pathlib import Path
from xml.etree import ElementTree as ET
import re, csv, html
from hashlib import sha256
ROOT=Path(__file__).resolve().parent
RAW=ROOT/'originals'
chapters='I II III IV V VI VII VIII IX X XI XII XIII XIV XV XVI XVII XVIII XIX XX'.split()


def paragraphs(name, pattern):
    text=(RAW/name).read_text()
    return [html.unescape(re.sub('<[^>]+>', '', value)).replace('\xad','') for value in re.findall(pattern,text,re.S)]


def vita():
    for chapter in chapters[:14]:
        text=paragraphs('vita-'+chapter+'.html', r'<p>(.*?)</p>')
        assert text[-1].strip()==''
        yield from text[:-1]


def hus():
    body=ET.parse(RAW/'State_succincti.xml').find('.//{*}body')
    for el in body.iter():
        if el.tag.split('}')[-1] in ('fw','note','rdg'):
            tail=el.tail
            el.clear()
            el.tail=tail
    for p in body.iterfind('.//{*}p'):
        for seg in p.iterfind(".//{*}seg"):
            seg.tail="ǀ"+(seg.tail or "")
        yield ''.join(p.itertext()).replace('|','')


def hus_lines():
    for s in hus():
        yield [' '.join(t.split()) for t in s.split('ǀ') if t.strip()]


def hus_joined():
    changes={}
    with (ROOT/'hus-edges.tsv').open() as f:
        for row in csv.DictReader(f, delimiter='\t'):
            changes[int(row['paragraph']),int(row['after'])]=row
    for p,lines in enumerate(hus_lines(),1):
        line=lines[0]
        for j,b in enumerate(lines[1:],1):
            change=changes.get((p,j))
            if change:
                assert line.endswith(change['left']) and b.startswith(change['right'])
                if change['action']=='join':
                    line+=b
                    continue
                if change['action']=='overlap':
                    line=line[:-len(change['left'])]
            line+=' '+b
        # One misplaced facsimile attribute in the edition, XML line 2761.
        line=line.replace('facs="#f41v_col_a_ln5"tenebre','tenebre')
        yield re.sub(r'\b(?:eritque-filiis|graciam-spiritus|Propterea-pacis|Iohannis-dicit|ad-ingerunt|id-saltem|pro-dari|Anno-synodo)\b',' ',line)


def emit(key,work,genre,paras):
    lines=[]
    for p in paras:
        words=[s.strip('.,:;!?«»“”–—">') for s in p.split()]
        line=' '.join(s for s in words if any(c.isalnum() for c in s))
        if line:
            lines.append(line)
    target=ROOT/'data'/(key+'.txt')
    text='\n'.join(lines)+'\n'
    assert len(text.split())>5000
    print(key,len(lines),len(text.split()))
    target.write_text(text)
    return key,'Latin',work,genre,'editorial',str(target.relative_to(ROOT))


if __name__=='__main__':
    with (ROOT/'sources.tsv').open() as f:
        for row in csv.DictReader(f,delimiter='\t'):
            assert sha256((ROOT/row['path']).read_bytes()).hexdigest()==row['sha256']
    pic=[s for s in paragraphs('pic_amah.html',r'<h3 style="text-indent:30px;">(.*?)</h3>') if s.strip()]
    assert pic[0].startswith('Vrbem Senam') and pic[-1].startswith('Ex Vienna')
    rows=[
        emit('latpiccolomini','Piccolomini, Historia de duobus amantibus (Vienna 1444)','novella',pic),
        emit('lathus','Hus, State succincti (Prague 1407)','sermon',hus_joined()),
        emit('latcaroli','Vita Caroli IV I–XIV (14th c., uncertain place)','autobiography',vita())
    ]
    with (ROOT/'works.tsv').open('w') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(['id','language','work','genre','layer','source'])
        w.writerows(rows)
