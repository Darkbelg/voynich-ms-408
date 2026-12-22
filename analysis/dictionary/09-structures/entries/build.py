from pathlib import Path
import csv
D=Path(__file__).resolve().parent
def read(file):
    return list(csv.DictReader(open(D.parent/file),delimiter='\t' if file.endswith('tsv') else ','))
sites=[]
def add(entry,n,b,role,visible,near,pos,ill,caution):
    sites.append([entry,n,*b,0,role,visible,near,pos,ill,caution])
covers=read('../08-concordance/mapping/coverage.csv')
judges=[read('test/j1.tsv'),read('test/j2.tsv')]
for r in sorted(read('test/key.csv'),key=lambda r:(r['window'],int(r['row']),int(r['scan']))):
    n,i,j,x,y=[int(r[k])for k in ('scan','id','row','x','y')]
    a,b=[t[i-1] for t in judges]
    score=a['score'] if a['score']==b['score'] else 'U'
    desc='Reader A · '+a['visible']+' / B · '+b['visible']
    edge=r['window']=='edge'
    role='uncertain' if score=='U' else 'variant' if not edge else 'example' if (score=='Y')==(j==1) else 'counter'
    add('edge',n,[x-10,y-112,x+118,y+40],role,desc,('At the physical left edge.' if edge else 'Interior control 240 px farther right.')+' Judge feet in the middle 105 pixels from x'+str(x)+'.',
        f'Row {j} of the first qualifying block',covers[n-1]['layout'],'Secondary set only' if n in [41,85,146,147] else 'A tall return extending beyond the crop may be cut.')
for r in sorted(read('restart/check/results.csv'),key=lambda r:(r['scan']!='189',r['short']!='1',int(r['row']))):
    n,x,y,j=map(int,[r[k]for k in ('scan','x','y','row')])
    short=r['short']=='1'
    role='uncertain' if r['tall']=='U' else 'example' if short and r['tall']=='Y' else 'variant' if not short and r['tall']=='N' else 'counter'
    add('restart',n,[x-14,y-90,x+195,y+36],role,r['visible'],('Previous line short' if short else 'Previous line long')+' · right edge near x'+r['priorX']+', y'+r['priorY']+'. Open the page to inspect both ends.',f'Row {j}, first 105 pixels scored','Star within 32 px vertically.' if r['star']=='1' else 'No star within 32 px vertically.','Line end judged separately. Fading and indentation can move the endpoint.')
for j,r in enumerate([r for r in read('restart/check/l.tsv') if r['scan']=='189'],1):
    x,y=int(r['x']),int(r['y'])
    pos='Proposed passage '+str(1+sum(j>=i for i in [4,8,10,13,15]))+', row '+str(j)
    note={4:'Third line of writing stops near the middle above this return.',7:'The tiny marginal star accompanies low work. The next row has the broad bar.',8:'The low ink after the shaft differs from row 4.',10:'The upper loop is near the preceding tail. The bars are much shorter here.',12:'A tall pair inside the lead, followed by short right end. No comparable doubled crossbar.',13:'Above the right tip, a fine stroke from the row above approaches the bar.',15:'Filled terminal. Compare the open end on row 4.'}.get(j,'Check the preceding and following physical rows.')
    add('run',189,[x-14,y-76,x+264,y+38],'example' if r['elaborate']=='Y' else 'counter' if j in [7,12] else 'variant',r['note'],note,pos,'Open, filled and miniature stars at left.','The six divisions describe layout. A second division at the small star remains possible.')
for j,(n,b,txt,near) in enumerate([
(39,[945,624,1095,687],'Low open bends followed by falling curve.','Flanked by taller forms. The fine tail passes outside the suggested cut.'),
(39,[1353,1001,1498,1059],'Stacked loop, low slants and rising return.','Other low curved groups on both sides.'),
(148,[1782,975,1932,1047],'Oval, high linked pair, low curve, stack and falling end.','A related pair to the left lacks the same bridge across its top.'),
(148,[1602,1516,1756,1588],'Low horizontal and paired heights crowded by the next row.','Neighbouring ink enters the cut.'),
(38,[1110,693,1284,756],'Low bar and ring followed by a tall pair and small loops.','Raised ends reach into the row above.'),
(38,[1130,901,1280,955],'Low link, short slants, final upward turn.','Below a similar sloping return further left.'),
(148,[1555,463,1653,523],'Large open hook with two low curled forms.','High pairs to the left and beyond an oval to the right.'),
(148,[1777,683,1893,752],'Crossing followed by tall pair with falling loop.','The upper ends approach low strokes in the previous row.')]):
    add('swap',n,b,'example' if j<4 else 'counter',txt,near,'Interior of guide · pair '+str(j//2+1),covers[n-1]['layout'],'Assignment correct, possible resemblance only.' if j<4 else 'Neighbour matching misplaced both fragments.')
with open(D/'sites.tsv','w') as f:
    o=csv.writer(f,delimiter='\t');o.writerow('entry scan x0 y0 x1 y1 turn role visible neighbours position illustration caution'.split());o.writerows(sites)
loc={(int(r['scan']),int(r['row'])):r for file in ('restart/check/l.tsv','restart/l1.tsv','restart/l2.tsv') for r in read(file)}
hooks=[r for r in read('restart/hook/results.csv') if r['prior']=='Y' or r['hook']!='N']
for r in [dict(scan=189,row=j,hook='Y' if j!=16 else 'N',prior='Y') for j in [5,9,14,16]]+hooks:
    n,j=int(r['scan']),int(r['row'])
    now,prev=loc[n,j],loc[n,j-1]
    x,y=int(now['x']),int(now['y'])
    role='uncertain' if r['hook']=='U' else 'example' if r['hook']==r['prior']=='Y' else 'counter'
    add('curl',n,[x-18,y-38,x+140,y+62],role,now['note'],'Row above · '+prev['note'],f'Row {j} at left','Starred section','Discovery example, outside scoring' if n==189 else 'Shuffled crop '+r['item']+' · curl judgments '+r['a']+' / '+r['b'])
with open(D/'sites.tsv','a') as f:
    csv.writer(f,delimiter='\t').writerows(r for r in sites if r[0]=='curl')
import json
sel={r['card']:r for r in read('challenge/selection.tsv')}
answers={(r['card'],r['feature']):r['both'] for r in read('challenge/decoded.tsv')}
observations={'3':'Low open ring, high pair, low loop and tail, then another stretch ending high.','5':'Similar short runs side by side. Keep the low curves between the two tall pairs separate.','6':'A small ring followed by an open pair. The right end meets a hand.','7':'Low oval beside a row of short low bends between two figures.','12':'Oval and low slants finish high. Another hooked stretch follows.','26':'Oval separated from high hook, low slants then a higher return.','4':'A crossing before an internal round and a high pair. Check whether two runs meet.','38':'A falling loop leads to the tall pair and short low shapes.','67':'A downward loop immediately before a high linked pair.','51':'Pale low bends and a lifted hook with a lower sequence to the right.','69':'Long low line with two small stacks and a hooked ending.'}
for k in [*observations,*(k for k in sel if k not in observations)]:
 r=sel[k];o,p=answers[k,'O'],answers[k,'P']
 if '?' in o+p:continue
 note=('Free left oval' if o=='10' else 'No free left oval')+(' with' if p=='10' else ' without')+' paired high shafts in the left half.'
 sites.append(['pair',int(r['scan']),*[int(r[j])for j in ('x0','y0','x1','y1','turn')],'example' if o==p=='10' else 'counter',observations.get(k,note),note if k in observations else 'Compare the shorter runs by figures in adjacent slots.',f"Wheel {r['wheel']} · {r['ray']} · card {k}",'Outer circuit of figures','Retrospective comparison of independent feature judgments. The two features need not touch.'])
boxes=json.loads((D/'../maps.json').read_text())
for idx,((n,k,score),txt) in enumerate(zip(json.loads((D/'ranked.json').read_text()),[
'Free oval then the high pair, second oval, narrow crossing, stack and hook.',
'Free ring and pair, then open bends, small stack and tail. The second ring and crossing are unclear.',
'Low horizontal cuts across both heights. A small ring and crossing follow without the same stack.',
'Ink thickens across the paired feet. Several open bends before the tail.',
'Stack at left before one high shaft with a double crossing. The stack and tail at right are closer.',
'Small oval, single high double crossing, stack and slants rising at right.',
'Round and one stepped upright with an open lower bar, round and stack.',
'Faint pair crossed by low link, descending stroke, then more open bends below a light cap.',
'Low link crosses the pair. Three short slants and a rising return follow.',
'High pair and low oval then short slants ending in an upward stroke.',
'Round, dark high pair and low horizontal. The right edge is close to pigment.'])):
 r=next(r for r in boxes[str(n)] if r['id']==k)
 add('taper',n,r['b'],'example' if not idx else 'variant' if idx==1 else 'counter',txt,r.get('visible','')+' '+r.get('note',''),f"Map box {k} · "+('query' if not idx else f'rank {idx}'),covers[n-1]['layout'],'Selected by image resemblance. Compare the entire original row.')
with open(D/'sites.tsv','a') as f:
 csv.writer(f,delimiter='\t').writerows(r for r in sites if r[0] in ('pair','taper'))
