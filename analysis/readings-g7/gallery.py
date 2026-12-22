"""Small self-contained comparison data for the local reading desk."""
from frames import *
import sys
sys.path.insert(0,str(BLOCK))
import study
chosen=[(162,16231001,5),(199,10,6),(162,16230901,4),(201,8,6),(184,27,6),(184,23,6),
        (195,36,0),(195,37,0),(195,38,0),(205,19,5),(196,48,5),(201,20,5),(195,36,5),(195,37,5)]
pg=study.pages(sorted({n for n,i,k in chosen if n!=162}))
raw=subprocess.check_output(['node',str(ROOT.parent/'grounding/display.cjs'),'162'],text=True)
labels=defaultdict(list)
for line in raw.splitlines():
    n,w,id,code,v,sign,d,l,t,r,b,feature=line.split('\t')
    labels[int(w)].append(Record(id=int(id),code=code,sign=sign,box=list(map(int,(l,t,r,b)))))
cards=[]
for n,i,k in chosen:
    ref=study.FACES[n]
    marks=labels[i] if n==162 else pg[n][i].m
    if n==195 and k:
        start=next(j for j,m in enumerate(marks) if m.id=={36:195036011,37:195037018}[i])
        end=next(j for j in range(start,len(marks)) if marks[j].code=='G75')
        marks=marks[start:end+1]
    elif k:marks=marks[:k]
    used=Counter();values=[]
    for m in marks:
        used[m.id]+=1
        values.append([m.id,used[m.id],m.code,m.sign,*m.box])
    x=min(m.box[0] for m in marks)
    y=min(m.box[1] for m in marks)
    right=max(m.box[2] for m in marks)
    bottom=max(m.box[3] for m in marks)
    pad=16 if n!=195 else 9
    box=[x-pad,y-12,right-x+pad*2,bottom-y+23]
    if n==162:
        f=ROOT/'details/162.png';origin=(5790,1810)
    else:
        f=ROOT.parent/'parallel/plates'/f'{n:03}.jpg';origin=(0,0)
    cards.append(dict(scan=n,where=('f'+ref['yale_label']+' · '+('inscription '+str(i) if n==162 else 'line '+str(i))),
                   marks=values,box=box,src=('../parallel/plates/'+f.name if not origin[0] else 'details/162.png'),
                   origin=origin,local='../../'+ref['file'],yale=ref['yale_original_url']))
def tally():
    out={}
    for mode in ('exact','visual','loose'):
        table=[]
        for code,desc in [('drug','A root or vessel label directly after the initial'),('shift','The same search one sign later'),
                ('sky','A star label directly after the initial'),('immediate','◉ ● ▲ ★ directly after the initial'),
                ('variable','✚ ◇ ▲ ■ after a variable stretch'),('next','★ ✦ ▼ ▼ opening the next line')]:
            counts=[]
            for positive in (True,False):
                if code in ('drug','shift','sky'):
                    r,=[r for r in read(RES/'reuse.tsv') if r['stage']=='check' and r['model']=='strict' and r['kind']==('sky' if code=='sky' else 'drug')
                        and r['at']=='first' and r['side']==('anchor' if positive else 'other') and int(r['shift'])==(code=='shift') and r['star']=='1' and r['mode']==mode]
                    counts.append([int(r['hits']),int(r['n'])])
                else:
                    r,=[r for r in read(RES/'frames.tsv') if r['stage']=='check' and r['family']=='strict' and r['name']==code and
                            int(r['initial'])==positive and r['star']=='1' and r['test']==mode]
                    counts.append([int(r['hits']),int(r['rows'])])
            table.append([desc,*counts])
        out[mode]=table
    return out
(ROOT/'data.js').write_text('const comparisons='+json.dumps(cards,ensure_ascii=False)+';\nconst measures='+json.dumps(tally(),ensure_ascii=False)+';\n')
