"""Use the visual book's current exports. Keep photo order and IDs."""
import csv, json, re
from collections import defaultdict, Counter
from pathlib import Path
from dataclasses import dataclass
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
VIS=ROOT/'analysis/dictionary/10-review/visual/symbols/current'
INDEX=ROOT/'analysis/herbal-index'

def rows(path):
    with open(path,encoding='utf-8-sig',newline='') as f:
        yield from csv.DictReader(f, delimiter=',' if str(path).endswith('.csv') else '\t')

def save(name, table, keys=None):
    table=list(table)
    with (HERE/name).open('w',newline='') as f:
        w=csv.DictWriter(f, fieldnames=keys or list(table[0]), delimiter='\t',lineterminator='\n')
        w.writeheader()
        w.writerows(table)

def plants():
    register={}
    text=(ROOT/'PLANTS.md').read_text().split('## Open drawings')[0]
    for num,name,detail in re.findall(r'^(\d+|\*)\.? \*\*(.+?)\*\*(.*)$',text,re.M):
        links=re.findall(r'#compare/([HF]\d{3})(?:/([\w-]+))?',detail)
        if not links: continue
        key=links[0][0]
        if num=='*':
            num={'H037':10,'H009':13,'H010':8,'H112':12,'H121':8,'H040':2,'H048':21,'H091':21,'H122':36,
                 'F133':44,'F205':57,'F162':8,'F150':64,'F153':8}[key]
        num=int(num)
        register[key]=dict(plant=num,name=name,confidence='fixed test' if num<=3 and key in ('H001','H004','H072') else
            'high' if '**high**' in detail else 'moderate',comparison=links[0][1],
            reference=' '.join(k for i,k in links if i==key and k),note=detail.strip())
    for i,j in [('F203','H072'),('F204','H001')]:
        register[i]=dict(register[j],comparison='',reference='',confidence='fixed test via '+j)
    assert len(register)==86 and len({v['plant'] for v in register.values()})==71, len(register)
    return {r['id']:dict(r,**register.get(r['id'],{})) for r in rows(INDEX/'voynich.tsv')}

@dataclass(slots=True)
class Mark:
    scan:int
    line:int
    kind:str
    word:int
    seg:int
    ink:int
    part:int
    base:str
    strict:str
    tentative:int
    box:list
    before:bool
    after:bool
    trial:str
    aliases:list
    components:list
    @property
    def certain(self):
        return not self.tentative and self.base!='?'

def pages():
    # The reading book is a direct inventory.cjs --mode parts export with the reviewed
    # row ordering. Map each G13 back via locations.tsv. Do not merge split cups.
    g13={int(r['ink']):r for r in rows(VIS/'locations.tsv') if r['code']=='G13'}
    data=json.loads((ROOT/'analysis/reading-book/readings.js').read_text().strip().removeprefix('const manuscript=').rstrip(';'))
    result={}
    for p in data['pages']:
        scan=p['scan']
        lines=result[scan]=[]
        mi=ri=0
        for line,kind,runs in p['lines']:
            seq=[]
            for w,seg,bef,aft,join,items in runs:
                reason=p['divisions'][ri]; ri+=1
                for j,(ink,code,var,part,t,box,*etc) in enumerate(items):
                    end=j==len(items)-1
                    ev=p['evidence'][mi] if mi<len(p['evidence']) else None
                    mi+=1
                    trial=ev[0] if ev else ('space' if reason in ('clear','possible') else 'stop' if reason and reason not in ('wide','join') else 'none') if end else 'none'
                    if ink in g13:
                        r=g13[ink]
                        if part==1:
                            b=list(map(int,r['box'].split()))
                            seq.append(Mark(scan,line,kind,w,seg,ink,0,'G13','G13.'+r['slants']+r['return_variant'],t,b,j==0,end,trial,etc[0] if etc else [],[]))
                        m=seq[-1]
                        assert m.ink==ink and part==len(m.components)+1
                        m.components.append([code,var,part,t,box,trial])
                        m.after=end; m.trial=trial; m.tentative|=t
                    else:
                        seq.append(Mark(scan,line,kind,w,seg,ink,part,code,var or code,t,box,j==0,end,trial,etc[0] if etc else [],[]))
            lines.append(seq)
        assert ri==len(p['divisions'])
    assert len(g13)==sum(m.base=='G13' for ll in result.values() for line in ll for m in line)
    return result

def select(ll,condition):
    ret=[]
    for line in ll:
        part=[]
        for m in line:
            if condition(m): part.append(m)
            elif part: ret.append(part); part=[]
        if part: ret.append(part)
    return ret

def herbal(allpages,drawings):
    out={}
    for k,r in drawings.items():
        if not k.startswith('H'): continue
        s=int(r['scan'])
        lines=allpages[s]
        # Two-plant drawings do not define reliable text boundaries. Map the entire leaf
        # once, flag it as shared. Partition broad foldouts by run centre.
        if s in (164,170):
            xs=defaultdict(list)
            for line in lines:
                for m in line: xs[m.word].extend(m.box[::2])
            def panel(x):
                if s==164: return 'H121' if 2962<=x<5348 else 'H122' if x>=5348 else ''
                return 'H128' if x<2957 else 'H129' if x<5349 else 'H130'
            accepted={w for w,a in xs.items() if panel((min(a)+max(a))/2)==k}
            lines=select(lines,lambda m:m.word in accepted)
        out[k]=lines
    return out

def units(ll,mode='index'):
    for line in ll:
        if mode=='line':
            yield line
            continue
        unit=[]
        for m in line:
            unit.append(m)
            if (m.after if mode=='index' else m.trial!='none'):
                yield unit
                unit=[]
        if unit: yield unit

def seq(mm,strict=True):
    return tuple(m.strict if strict else m.base for m in mm)

def addr(mm):
    return ' '.join(str(m.ink)+(f'.{m.part}' if m.part else '') for m in mm)

def boxes(mm):
    return ' '.join(str((min if i<2 else max)(m.box[i] for m in mm)) for i in range(4))

def candidates(ll,mode,strict=True,confirmed=True):
    out=defaultdict(list)
    for u in units(ll,mode):
        if mode=='line':
            windows=(u[i:i+n] for i in range(len(u)) for n in range(4,min(12,len(u)-i)+1))
        else:
            windows=[u] if len(u)>=3 else []
        for mm in windows:
            if confirmed and not all(m.certain for m in mm): continue
            out[seq(mm,strict)].append(mm)
    return out

if __name__=='__main__':
    dr=plants()
    pp=pages()
    h=herbal(pp,dr)
    print(len(dr),len(h),len(pp),sum(len(l) for ll in pp.values() for l in ll))
    print([(k,len(v),sum(map(len,v))) for k,v in h.items() if not v or k in ['H010','H089']])
