"""Pack search results and neighbouring photographs into the editor's visual index."""
from search import *
from collections import Counter
import os

def unit(z):
    return z/np.maximum(np.linalg.norm(z,axis=1,keepdims=True),.00001)

def index(folder):
    layout={int(r['scan']):r for r in csv.DictReader(open(HERE/'readings/ov-a.tsv'),delimiter='\t')}
    out={'rows':[], 'manualRefs':{}, 'cases':json.loads((HERE/'cases.json').read_text()),'scans':{},'groups':[]}
    result=out['rows']
    state=json.load(open(REVIEW/'decisions.json'))['decisions']
    items={f[0]:f for p in sorted((REVIEW/'pages').glob('*.json')) for f in json.load(open(p))['forms']}
    manual=np.load(HERE/'features.npz')
    ids=manual['ids']
    labels=np.array([state.get('ink-'+str(i),{}).get('label') or items[i][3] for i in ids])
    boxes=np.array([items[i][2] for i in ids])
    groupnames=sorted(set(labels)-{'Held aside'})
    out['groups']=groupnames
    anchor=unit(manual['z'])
    wh=np.log(boxes[:,2:]-boxes[:,:2])
    def similarity(q,sz):
        dist=unit(q)@anchor.T
        dist-=.085*(abs(sz[:,0,None]-wh[:,0])+abs(sz[:,1,None]-wh[:,1]))
        dist[:,labels=='Held aside']=-100
        return dist
    sim=similarity(manual['z'],wh)
    np.fill_diagonal(sim,-100)
    for i,num in enumerate(ids):
        a=int(sim[i].argmax())
        sim[i,labels==labels[a]]=-100
        b=int(sim[i].argmax())
        out['manualRefs'][int(num)]=[int(ids[a]),int(ids[b])]
    out['manualRefs'].update({337:[364,178],1067:[870,979],579:[576,861],799:[813,797],813:[799,795]})
    current=max(items)
    missing=[]
    for n,r in sources.items():
        info=layout[n]
        out['scans'][n]={'kind':info['layout'].capitalize(),'note':info['note'],'regions':len(maps[n])}
        if n<5 or n>206:continue
        path=folder/f'{n:03}.npz'
        if not path.exists():
            missing.append(n)
            continue
        data=np.load(path)
        bb,p,z,meta=data['b'],data['p'],data['z'],data['meta']
        sizes=bb[:,2:]-bb[:,:2]
        directions=np.array([maps[n][int(j)][1] for j in meta[:,0]])
        sizes[directions%180!=0]=sizes[directions%180!=0,::-1]
        sim=similarity(z,np.log(np.maximum(sizes,1)))
        cats=p.argmax(1); first=p.max(1); margin=first-np.partition(p,-2)[:,-2]
        # Only combine mutually agreeing detections from the two input sizes.
        # A match is a retrieval aid. Do not interpret network scores as probabilities.
        for i in range(len(bb)):
            j,scale,cov,support=meta[i];region,rot,addr=maps[n][int(j)]
            cat=names[cats[i]]
            conf=first[i]
            if conf<.22 and support<2:continue
            if (bb[i,2:]-bb[i,:2]>[422,290]).any():continue
            best=np.argmax(sim[i]+(labels==cat)*.18)
            sim[i,labels==labels[best]]=-100
            second=np.argmax(sim[i])
            reliable=(conf>=.40 and support==2 and cov>=.55 and margin[i]>=.20 and
                      cat==labels[best] and cat not in ('Group 7','Crossed return'))
            if (rot or 121<=n<=134 or n in (114,157,158,206)) and conf<.62:reliable=False
            current+=1
            result.append([current,n,bb[i].tolist(),cat if reliable else 'Held aside',str(labels[best]),str(labels[second]),
                           int(ids[best]),int(ids[second]),addr,rot,round(float(conf)*100)])
    if missing:print('Missing',missing)
    print(len(result),Counter(r[3] for r in result))
    present=set(r[1] for r in result)
    print('No matches',[n for n in range(5,207) if n not in present and n not in missing])
    return out,missing
if __name__=='__main__':
    data,missing=index(Path(sys.argv[1]))
    dst=HERE/'atlas.json' if not missing else Path('/tmp/ink1v/partial.json')
    dst.write_text(json.dumps(data,ensure_ascii=False,separators=(',',':')))
