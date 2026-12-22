import sys,subprocess
sys.dont_write_bytecode=True
R='./analysis/claim-review/'
sys.path.insert(0,R+'tools')
from genera import load
P={p['id']:p for p in load()}
runs={'r1':[(57,49,6),3],'r2':[(106,149,82),3],'r3':[(159,89,143),4],'r4':[(202,234,185),3],'r5':[(217,250,200),3],'r6':[(228,205,212),3],'r7':[(341,359,351),4]}
for r,((a,b,c),n) in runs.items():
    args=[]
    for bk,s in(('jac',a),('nap',b),('m652',c)):
        if args: args.append('/')
        for i in range(n):
            p=P[f'{bk}-{s+i:04d}']; print(r,p['id'],p['location'],p['label'],p['image'][-14:])
            if p['image']: args.append(p['image'].removeprefix('analysis/'))
    subprocess.run(['python3',R+'packets/work/ch-k-2/m.py',f'k058{r}.jpg','420',*args],check=True,stdout=subprocess.DEVNULL)
