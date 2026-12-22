from review import *
raw=list(csv.reader(open('results/start.tsv'),delimiter='\t'))
index={}
for j,r in enumerate(raw):index.setdefault(r[2],j)
data=list(read('results/issues.tsv'))
def summary():
 for i,d in enumerate(data,1):
    a=index[d['ink']];b=a+len(d['ids'].split())
    print(i,d['ink'][3:] if d['scan']=='195' else d['ink'],d['pattern'],d['choice'],' '.join(m[5]+':'+m[7]+'–'+m[9] for m in raw[a-1:b+1]))
def enlarge(items,tag,scale=3):
    with tempfile.TemporaryDirectory(dir=ROOT) as td:
        paths=[]
        for i in items:
            d=data[i-1]
            f=Path(td)/f'{i}.png'
            n=int(d['scan'])
            x=int(d['left'])+24
            call('crop',ROOT.parents[2]/FACES[n]['file'],f,x,int(d['top'])+15,180,94)
            paths.append(str(f))
        tmp=Path(td)/'tmp.png'
        call('arrayjoin',' '.join(paths),tmp,'--across',3,'--shim',6,'--background',245)
        call('resize',tmp,f'plates/{tag}.png',scale)
if __name__=='__main__':
    summary()
    enlarge([2,3,4,5,6,14,17,18,20,21,24,27],'zoom1')
    enlarge([28,29,30,35,36,37,40,41,42,43,44,45],'zoom2')
    enlarge([46,49,53,56,57,58,59,60,61,62,63,64],'zoom3')
    enlarge([1,11,12,13,16,19,32,33,47,50,51,65],'zoom4')
