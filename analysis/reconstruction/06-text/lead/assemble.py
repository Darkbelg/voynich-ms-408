from sources import *
from collections import defaultdict,Counter
from queue import corrected
import re
def table(path,cols,delim=','):
    f=open(path,'w',encoding='utf-8',newline='')
    writer=csv.writer(f,delimiter=delim,lineterminator='\n')
    writer.writerow(cols.split())
    return writer.writerow
fields='scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status'
groups=defaultdict(list)
for item in rows('assignment.csv'):
    groups[int(item['scan'])].append(item['reader'])
def main(b,r,line):
    if b=='a':return line.upper() in ('A','B')
    if b=='b':return line.upper() in ({'01':'MNPQ','03':'MNPQ','04':'MNPQ','05':'MNLK','09':'MNPQ','10':'MNZW'}.get(r,'CDEF')) and len(line)==1
    return bool(re.fullmatch(r'R?[3456]|[CDEF]|[GHIJ]',line.upper()))
def label(s,b,r,line):
    if s<=205 and main(b,r,line):return 'row'
    if s==206 and line in ('top','A','B','C','a','b','c','d'):return 'upper'
    if s==208 and re.fullmatch('[a-kA-K](end|detail)?',line):return 'insert'
    return 'other'
def intervals(ranges):
    out=[]
    for a,z in sorted(ranges):
        if out and out[-1][1]>=a:out[-1][1]=max(out[-1][1],z)
        else:out.append([a,z])
    return out
def complement(ranges,end):
    return [(u[1],v[0]) for u,v in zip([[0,0]]+ranges,ranges+[[end,end]]) if u[1]<v[0]]
def area(boxes):
    ys=sorted({y for x0,y0,x1,y1 in boxes for y in (y0,y1)})
    return sum((b-a)*sum(q-p for p,q in intervals((x,X) for x,y,X,Y in boxes if y<=a<Y)) for a,b in zip(ys,ys[1:]))
def ranges(ys):return ' '.join(f'{a}-{b}' for a,b in ys)
observe=table('spans.tsv',fields,'\t')
log=table('provenance.csv','export_row source source_row class reader batch gap_method gap_state note')
notes=table('context.csv','path raw_row reason')
gaps=table('gap-check.csv','source raw_row scan line order reported x0_minus_previous_x1')
series=defaultdict(list);counts=Counter();ng=Counter();no=1
for n in range(1,11):
 r=f'{n:02}'
 for b in 'abc':
    p=Path('readers')/r/('' if b=='a' else b)
    file=p/('corrected.tsv' if (p/'corrected.tsv').exists() else 'spans.tsv')
    assert file.exists(),file
    with file.open() as f:
        data=csv.DictReader(f,delimiter='\t')
        assert data.fieldnames==fields.split(),file
        seen=set();prev={}
        for d in data:
            s=int(d['scan']);line=d['line'];o=int(d['order']);k=(s,line);gap=d['gap_px']
            assert s in ok and r in groups[s] and d['reader']==r and len(d)==13 and d['status'] is not None
            assert d['panel'] in [t['panel'] for t in panels if int(t['scan'])==s]
            assert (k,o) not in seen,(file,k,o)
            seen.add((k,o))
            typ=label(s,b,r,line)
            x,y,X,Y=box=tuple(int(d[c]) for c in ('x0','y0','x1','y1'))
            if (r=='07' and b=='a' and (line=='E' or (line=='M2' and s==197))) or (r=='06' and b=='a' and line in ['R','R2','U']) or (r=='08' and b=='a' and (line in ['edge','behind'] or line=='M' and s in [199,200])) or (r=='10' and b=='b' and line in ['edge1','edge2','shadow']) or (r=='09' and s==211):
                notes([file,data.line_num,'adjacent or aggregate context, see original']);continue
            if not (0<=x<X<=int(index[s]['width']) and 0<=y<Y<=int(index[s]['height'])) or re.match(r'^\d{3,}',d['observed']):
                raise ValueError((file,data.line_num))
            assert not (s==186 and X>2590 or s==191 and x<150)
            assert gap=='' or gap.isdigit()
            if gap and (k not in prev or x-prev[k]!=int(gap)):gaps([file,data.line_num,s,line,o,gap,x-prev[k] if k in prev else ''])
            prev[k]=X
            series[s,r,b,typ,line].append(box);counts[s,r,b]+=1;ng[r,b]+=bool(gap)
            d['line']=f'{b}.{typ}.{line}'
            if s==198 and r=='07' and b=='b' and line=='C' and o==4:
                d['status']='gap-disputed'

            observe(list(d.values()));no+=1
            basis='restored-bound difference, suppress <6' if r=='07' and b in 'bc' else ('unmeasured' if r=='07' else 'threshold window' if r=='01' else 'visual estimate')
            log([no,file,data.line_num,typ,r,b,basis,'unknown' if not gap else 'disputed' if d['status']=='gap-disputed' else 'reported','gap-disputed added, raw visible' if d['status']=='gap-disputed' else ''])
print(no-1,'records',sum(ng.values()),'gaps')
lineout=table('lines.csv','scan reader batch class raw_line spans x0 y0 x1 y1')
for key,boxes in sorted(series.items()):
    x,y,X,Y=zip(*boxes)
    lineout([*key,len(boxes),min(x),min(y),max(X),max(Y)])
nav=table('lead/queue.csv','scan central_y_approx central_status source_panel')
cov=table('coverage.csv','scan panel split status width height reader_pair spans_per_reader main_row_labels_per_reader main_y_envelopes remaining_full_width_y_unrecorded_main area_px_outside_all_span_boxes central_lane_anchors_outside_main_y_envelopes remaining readers source')
special={206:('upper writing and left figures','unresolved pale lower bands and edge traces, uncertain crossings'),207:('no clear writing','faint impressions unresolved, sample only'),208:('no clear writing on flyleaf verso, gray writing on inside cover','faint strokes, flap conceals part, no comprehensive survey beneath'),209:('no clear writing','folds and layer edges, sample only'),210:('no clear writing','folds and layer edges, sample only'),211:('no clear writing','red flecks on edge uncertain, sample only'),212:('no clear writing','surface cracks, sample only'),213:('no clear writing','mottling and depressions, sample only')}
anchors=dict(corrected())
for s,part in split.items():
 if part!='development':
    cov([s,'',part,'excluded']+['']*9+['entire scan reserved','','']);continue
 R=groups[s];w,h=int(index[s]['width']),int(index[s]['height'])
 coll=[(k,v) for k,v in series.items() if k[0]==s]
 boxes=[z for k,v in coll for z in v];mainbox=[z for k,v in coll if k[3]=='row' for z in v]
 bands=intervals((y,Y) for x,y,X,Y in mainbox);free=complement(bands,h)
 unused=0
 for t in anchors.get(s,[]):
    skip=any(a<=t<b for a,b in free)
    unused+=skip;nav([s,t,'outside' if skip else 'within y range only',f'rows-{ok.index(s)//6}.jpg'])
 status,left=special.get(s,('dense, sampled','intervening rows, within-band omissions, margins and ambiguous joins'))
 cov([s,'|'.join(t['panel'] for t in panels if int(t['scan'])==s),part,status,w,h,' '.join(R),' '.join(str(sum(counts[s,r,b] for b in 'abc')) for r in R),' '.join(str(sum(k[1]==r and k[3]=='row' for k,v in coll)) for r in R) if mainbox else '',ranges(bands),ranges(free) if mainbox else '',w*h-area(boxes),unused if mainbox else '',left,' '.join(f'readers/{r}/' for r in R),original(s)])
print(ng)
