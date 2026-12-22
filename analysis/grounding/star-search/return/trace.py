from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from corpus import *
from itertools import product,groupby
# Recover the three original readings in memory without modifying any book data.
before='--before' in sys.argv
if before:
    for ink_id,changes in groupby(read('return/correction.tsv'),key=lambda r:r['ink']):
        old,*current=[list(r.values())[1:] for r in changes]
        w=int(old[1])
        pos=marks[w].index(current[0])
        assert marks[w][pos:pos+len(current)]==current
        by[index[w]['k']].remove(index[w])
        marks[w][pos:pos+len(current)]=[old]
        index[w]['k']=index[w]['signs']=sequence(marks[w])
        by[index[w]['k']].append(index[w])
A='▲■●●★✚';B='◆●■✦□'
assert sig(sites['V40'])==A+' '+B
bands=defaultdict(list)
for z in read('../lunar-actions/label_test.tsv'):
    if z['kind'].startswith('band'):bands[z['wheel'],z['kind']].append(int(z['runs']))
inband={w:key for key,ws in bands.items() for w in ws}
def streams():
    for (n,s),ws in segments.items():
        for (p,held),gg in groupby(ws,key=lambda w:(index[w]['p'],index[w]['skip'])):
            yield 'held' if held else 'segment',list(gg),False
    for ws in bands.values():yield 'ring',ws,True
    # This can cross labels, lines and drawings. Use as a sensitivity check only.
    for (n,p),gg in groupby(words,key=lambda r:(r['n'],r['p'])):
        yield 'register',[r['w'] for r in gg],False
    for w in sorted(set(marks)-set(index)):yield 'unlinked',[w],False
def tokens(ws):
    return [(w,j,c)for w in ws for j,c in enumerate(sequence(marks[w]))]
def blocks():
    for how,ws,wrap in streams():
        stream=tokens(ws)
        if not stream:continue
        size=len(stream)
        if wrap:stream+=stream[:16]
        yield how,stream,size
def describe(how,ts):
    ws=list(dict.fromkeys(t[0] for t in ts));w=ws[0]
    split=' '.join(''.join(c for _,_,c in gg) for _,gg in groupby(ts,key=lambda t:t[0]))
    def boundary(w,v):
        if w not in index or v not in index:return 'unlinked'
        if index[w]['s']==index[v]['s']:return index[w]['after']
        if w in inband and inband[w]==inband.get(v):return 'ring join'
        return 'segment join'
    left=ts[0][1]==0;right=ts[-1][1]+1==len(marks[ws[-1]])
    return dict(inventory=how,scan=marks[w][0][0],panel=index[w]['p'] if w in index else '',runs=' '.join(map(str,ws)),ink=' '.join(dict.fromkeys(marks[w][j][2]for w,j,c in ts)),indexed=split,whole=int(left and right),joins=' | '.join(boundary(a,b) for a,b in zip(ws,ws[1:])),boxes=' | '.join(index[v]['box'] if v in index else '' for v in ws))
def forms():
    for side in ['out','in']:
        for i,j in product(['▲■●●★✚','▲■◆★✚'],['◆●■✦□','◆▼■✦□','◆■✦□','●●●■✦□','●●▼■✦□']):
            yield (i+j if side=='out' else j+i),side,i,j
def scan():
    variants={x:(side,i,j) for x,side,i,j in forms()}
    targets={**variants,B:('outer','',B),'◆▼■✦□':('slant','','◆▼■✦□')}
    find(targets,[A+B,B+A],2,12,False)

def find(targets,similar,small,large,long):
    # Exact or with 1–2 unknown boxes, at most three supplied components.
    masked=defaultdict(set)
    for x in targets:
        for i in range(len(x)):
            for d in (1,2,3):
                if i+d>len(x):continue
                pat=x[:i]+'?'+x[i+d:]
                masked[pat].add(x)
                for j in range(i+1,len(pat)):
                    for e in range(1,4-d):
                        if j+e<=len(pat):masked[pat[:j]+'?'+pat[j+e:]].add(x)
    out=[];seen=set();near=[];saw=set()
    # Enumerate 1-insertion, 1-deletion and 1-substitution neighbours in the displayed inventory.
    substitutions={}
    for x in similar:
        for i in range(len(x)+1):
            if i<len(x):substitutions[x[:i]+x[i+1:]]=x
            for c in symbols:
                if c=='?':continue
                substitutions[x[:i]+c+x[i:]]=x
                if i<len(x) and x[i]!=c:substitutions[x[:i]+c+x[i+1:]]=x
    for how,ts,size in blocks():
        string=''.join(c for _,_,c in ts)
        for start in range(size):
            for d in range(small,min(len(ts)-start,large)+1):
                k=string[start:start+d]
                if k not in substitutions and k not in targets and k not in masked:continue
                t=ts[start:start+d]
                key=tuple(t)
                if k in substitutions and key not in saw:
                    saw.add(key);near.append(dict(lookup=substitutions[k],**describe(how,t)))
                if key in seen:continue
                seen.add(key)
                for x in ([k] if k in targets else sorted(masked[k])):
                    side,i,j=targets[x]
                    if '?' in k:assert re.fullmatch(k.replace('?','.{1,3}'),x)
                    out.append(dict(direction=side,pattern=x,missing=len(x)-len(k.replace('?','')),**describe(how,t)))
    if long:
        save('return/triple-windows.tsv',out)
        if near:save('return/triple-neighbours.tsv',near)
        for r in out+near:print(r.get('missing','near'),r['panel'],r['indexed'],r['whole'],r['inventory'],r['runs'])
        return
    save('return/stretches.tsv',out)
    if near:save('return/neighbours.tsv',near)
    print(Counter((z['direction'],z['missing'])for z in out))
    print('full pair candidates',[(z['direction'],z['panel'],z['runs'],z['indexed'],z['pattern'])for z in out if len(z['pattern'])>5][:40])
    print('near',len(near),[(r['panel'],r['runs'],r['indexed'])for r in near if r['panel']!='f70v1'][:40])
    print('other band results',[(z['panel'],z['runs'],z['indexed'])for z in out if z['direction'] in ['slant','outer'] and int(z['missing'])<2 and 127<=int(z['scan'])<=134])
if __name__=='__main__' and not before:
    if '--triples' in sys.argv:
        from itertools import permutations
        targets={''.join(x):(' '.join(x),'','') for x in permutations([A,'◆●★✦□','▲■●●✚'])}
        find(targets,targets,14,17,True)
    else:scan()
