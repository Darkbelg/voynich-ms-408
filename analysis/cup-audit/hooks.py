"""Larger neighbourhoods of apparent raised marks and high hooks on horizontal lines."""
from inventory import *
import tempfile
def make(c,rows):
    sites=read('design/sites.tsv')
    src=sources()
    def call(*args):subprocess.run(['vips',*map(str,args)],check=True,env=dict(os.environ,VIPS_CONCURRENCY='1'))
    with tempfile.TemporaryDirectory() as tmp:
        files=[];record=[]
        for d in rows:
            s=sites[int(d['site'])-1]
            n=int(s['scan'])
            j=next((k for k,g in enumerate(d['a_reading'].split('+')) if g==c),0)
            bounds=s['boxes'].split()
            x,y,r,b=map(int,bounds[min(j,len(bounds)-1)].split(','))
            left=(x+r)//2-110;top=(y+b)//2-110
            filename=tmp+'/'+s['site']+'.tif';files.append(filename)
            call('crop',src[n]['file'],filename,left,top,220,165)
            record.append(dict(site=s['site'],ink=s['ink'],scan=n,x=left,y=top,angle=s['angle'],box=bounds[min(j,len(bounds)-1)]))
        save('editor/'+c+'.data',record)
        for k in range(0,len(files),9):
            call('arrayjoin',' '.join(files[k:k+9]),tmp+'/all.tif','--across',3,'--shim',3,'--background',244)
            call('resize',tmp+'/all.tif','editor/'+c+'-'+str(1+k//9)+'.png','2','--kernel','linear')
if __name__=='__main__':
    for c in ('G63','G5'):
        make(c,[d for d in read('results/observations.tsv') if d['case']=='inspect' and c in d['a_reading'].split('+')])
