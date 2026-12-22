"""Group unresolved neighbours by visual similarity. No inference about sign identity."""
from build import *
from sklearn.cluster import MiniBatchKMeans
from PIL import ImageDraw
def batches(folder,atlas):
    vectors=[];ids=[]
    rows={r[0]:r for r in atlas['rows']}
    idx=max(int(n) for n in atlas['manualRefs'])
    for n in range(5,207):
        data=np.load(folder/f'{n:03}.npz')
        for b,p,z,meta in zip(*[data[k] for k in ('b','p','z','meta')]):
            if (max(p)<.22 and meta[3]<2) or (b[2:]-b[:2]>[422,290]).any():continue
            idx+=1
            r=rows[idx]
            if r[3]!='Held aside':continue
            assert r[1]==n and b.tolist()==r[2]
            size=b[2:]-b[:2]
            if r[9] in (90,270):size=size[::-1]
            vectors.append(np.r_[z/np.maximum(np.linalg.norm(z),.001),.32*np.log(size/55),.45*p])
            ids.append(idx)
    km=MiniBatchKMeans(n_clusters=144,batch_size=2048,random_state=8,n_init=3)
    mat=np.array(vectors,dtype='f')
    near=km.fit_predict(mat)
    dist=np.linalg.norm(mat-km.cluster_centers_[near],axis=1)
    groups=[]
    for i in range(len(km.cluster_centers_)):
        js=np.where(near==i)[0]
        if len(js)<1: continue
        grp=[ids[j] for j in js[dist[js].argsort()]]
        groups.append(grp)
    groups.sort(key=lambda grp:(rows[grp[0]][4],rows[grp[0]][5],-len(grp)))
    return groups
def sheet(rows,clusters):
    from collections import defaultdict
    keys=defaultdict(list)
    ims=[Image.new('RGB',(1416,1152),'white') for _ in range((len(clusters)+23)//24)]
    for i,grp in enumerate(clusters):
        ss=set();j=0;page=i//24
        for n in grp:
            r=rows[n]
            if r[1] in ss:continue
            ss.add(r[1])
            l=i%3*472+j*156;t=i%24//3*144
            keys[r[1]].append((n,page,l,t))
            d=ImageDraw.Draw(ims[page]);d.text((l+2,t+3),f'{i+1}   {n}',fill='black')
            j+=1
            if j==3:break
    for s,values in keys.items():
        with Image.open(ROOT/sources[s]['file']) as im:
            for n,page,l,t in values:
                _,_,(x,y,a,b),*_=rows[n];turn=rows[n][9]
                u=(x+a)//2;v=(y+b)//2
                patch=im.crop((u-100,v-100,u+100,v+100)).rotate(-turn).crop((23,40,177,160))
                ims[page].paste(patch,(l,t+21))
    for i,im in enumerate(ims):im.save(HERE/'readings'/f'sets-{i+1}.png')
if __name__=='__main__':
    data=json.load(open(HERE/'atlas.json'))
    clusters=batches(Path(sys.argv[1]),data)
    (HERE/'sets.json').write_text(json.dumps(clusters,separators=(',',':')))
    sheet({r[0]:r for r in data['rows']},clusters)
