from inventory import *
import re,sys
def check(p):
    p=Path(p)
    assert re.fullmatch(r'\d{3}[ab]',p.stem),p
    key=read(f'tasks/{p.stem[:3]}.tsv')
    values=read(p)
    assert len(key)==len(values),(len(key),len(values))
    for k,v in zip(key,values):
        assert tuple(v)==('site','reading','confidence','observation') and v['site']==k['site'],(k,v)
        assert v['confidence'] in ('clear','likely','unsure') and len(v['observation'])>=5,v
        assert re.fullmatch(r'(?:G\d+[ab]?(?:\+G\d+[ab]?)*|NONE|\?)',v['reading']),v
    return values
if __name__=='__main__':
    data=check(sys.argv[1])
    print(len(data),collections.Counter(d['confidence'] for d in data))
