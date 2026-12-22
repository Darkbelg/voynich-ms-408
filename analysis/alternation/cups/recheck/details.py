from prepare import *
rows=load()
assessed=read('results/paired.tsv')
def summary(a=1,b=31):
    for d in assessed[a-1:b]:
        n=int(d['position'])
        k=n+len(d['ids'].split())
        print(d['no'],d['ink'], d['pattern'].replace('G296','o').replace('G2','='), d['a_reading'],d['b_reading'] if d['b_reading']!=d['a_reading'] else '', 'x'+str(int(d['x'])+46), 'y'+str(int(d['y'])+24),' '.join(m['sign']+str(m['left'])+'-'+str(m['right']) for m in rows[n-1:k+1]))
if __name__=='__main__':summary()
def closer(nums,tag):
    with tempfile.TemporaryDirectory(dir=HERE) as name:
        tmp=Path(name)
        draws=[]
        for i in nums:
            d=assessed[i-1]
            f=tmp/f'{i}.png';draws.append(str(f))
            call('crop',src[int(d['scan'])]['file'],f,int(d['x'])+64,int(d['y'])+43,140,60)
        sheet=tmp/'zoom.png'
        call('arrayjoin',' '.join(draws),sheet,'--across',3,'--shim',3,'--background',244)
        call('resize',sheet,f'results/{tag}.png',4,'--kernel','linear')
if __name__=='__main__':
    closer([1,2,3,4,5,6,9,10,12,13,16,19,21,58,14],'evidence')
