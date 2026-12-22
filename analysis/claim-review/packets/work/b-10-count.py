import subprocess,re
G='figures/fertility/comparison/originals/green.pdf'
res={'E':{},'L':{}}
for side in 'EL':
    cur=0; txt={}
    s=''
    for p in range(89,211):
        if (p%2==0)!=(side=='E'): continue
        t=subprocess.run(['pdftotext','-layout','-f',str(p),'-l',str(p),G,'-'],capture_output=True,text=True).stdout
        t=t.translate({0xF730+i:str(i) for i in range(10)})
        s+='\n'.join(l.strip() for l in t.split('\n'))+'\n'
    s=re.sub(r'-\n','',s)
    parts=re.split(r'\[(\d+)\]',s)
    nxt=1
    for i in range(1,len(parts),2):
        n=int(parts[i])
        if n==nxt: cur=n; nxt+=1; txt[cur]=parts[i+1]
        elif cur: txt[cur]+='['+parts[i]+']'+parts[i+1]
    print(side,len(txt),max(txt))
    pats={'E':['nightshade','henbane','mandrake'],'L':['morell','solatr','cass?il+agin','iusquiam']}[side]
    for w in pats: print(w,[n for n in txt if re.search(r'\b'+w,txt[n],re.I)])
    res[side]=txt
for n in (48,66,70,155,218,219,223,230,252):
    print(n,re.findall(r".{60}(?:concei|concep|pregnan|steril|generat|impreg).{60}"," ".join(res["E"][n].split())))
print('-----')
