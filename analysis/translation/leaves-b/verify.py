from photos import *
observations={}
for source in (HERE/'visual.txt').read_text().splitlines():
    ix,code,reading=source.split(' ',2)
    lo,*hi=map(int,ix.split('-'))
    for i in range(lo,1+(hi[0] if hi else lo)):
        assert i not in observations
        observations[i]=code,reading
assert list(observations)==list(plants)
check=[k for k,(code,t) in observations.items() if code.startswith('?') or k in [1,9,15,16,18,46,54,94,115,118,127,137,141,144,147,154,168,170,171,173,176,183,184,185,186,189,205,222,223,236,237,239,240]]
if __name__=='__main__':
    print(len(check),check)
    for i in range(0,len(check),9):contact(check[i:i+9],f'original-{i//9+1}.jpg',size=465,cols=3,yale=True)
extra=[41,94,98,116,131,136,146,181,191]
detail=[6,40,65,94,124,131,150,166,178,190,192,195,197,199,203,224,238]
if __name__=='__main__':
    contact(extra,'extra.jpg',size=465,cols=3,yale=True)
    for k in detail:
        r=plants[k]
        im=Image.open(ROOT/index[r['scan']]['file']).crop(r['box'])
        if k==94:im=im.crop((1330,0,2073,1050))
        if k==203:im=im.crop((120,0,985,678))
        im.save(HERE/f'detail-{k}.png')
