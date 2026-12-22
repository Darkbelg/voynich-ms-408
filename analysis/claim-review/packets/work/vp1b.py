import subprocess,re,sys
G=sys.argv[1]
def pg(a,b):
    t=subprocess.run(['pdftotext','-layout','-f',str(a),'-l',str(b),G,'-'],capture_output=True,text=True).stdout
    t=''.join(chr(ord(c)-0xF730+48) if 0xF730<=ord(c)<=0xF739 else c for c in t)
    return t
par={'L':{},'E':{}}
for L,start in (('E',0),('L',1)):
    s=''
    for p in range(89,211):
        if p%2==start: s+=pg(p,p)
    s=re.sub(r'[-\u00ad]\n\s*','',s); s=re.sub(r'\s+',' ',s)
    parts=re.split(r'\*?\[(\d+)\]',s)
    for i in range(1,len(parts),2): par[L].setdefault(int(parts[i]),'') ; par[L][int(parts[i])]+=parts[i+1]
    print(L,len(par[L]),sorted(set(range(1,313))-set(par[L]))[:10])
rx=r'(?i)henbane|nightshade|iusquiam|jusquiam|ca[s]+il+ag|solatr|morell|insan|canicul|dens cab|symph|strign|uva lup|uva vul|maurel|altercu|hyosc|simphon|symphon|apollin|dormid'
hits=sorted({n for L in par for n,t in par[L].items() if re.search(rx,t)})
print(hits)
for n in hits: print('\n##',n,[m for L in par for m in re.findall(rx,par[L].get(n,''))]); print(par['E'].get(n,'')[:1500])
conc=sorted(n for n,t in par['E'].items() if re.search(r'(?i)conceiv|concept|steril|barren|become pregnant|impregnat|generat',t))
print('CONC',conc, set(conc)&set(hits))
print('TRIF',[n for n,t in par['E'].items() if re.search('(?i)trifera',t)])
print('=======')
for n in (45,46,47,65,69,71,73,74,129,130,141,161,217,154,156,213,216,222): print('##',n,par['E'][n][:1300],'\n')
