import re,sys
t=open('./analysis/cappelli/work/all.txt',encoding='utf-8',errors='replace').read().split('\f')
lo,hi=int(sys.argv[1]),int(sys.argv[2])
for p in sys.argv[3:]:
    print('#####',p)
    for k in range(lo,hi):
        for m in re.finditer(p,t[k-1]):
            s=t[k-1][max(0,m.start()-45):m.end()+45]
            print(k,k-94 if k>=95 else '-','|',re.sub(r'\s+',' ',s))
