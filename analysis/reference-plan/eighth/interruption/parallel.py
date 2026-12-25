from geometry import *
selected=[(44,1490,535,2460,860),(23,1432,439,2140,790),(111,303,1030,1040,1370)]
im=Image.new('RGB',(970,1020),'#fafafa')
i=0
for s,*crop in selected:
    p=R/sources[s]['file'];assert hashlib.sha256(p.read_bytes()).hexdigest()==sources[s]['sha256']
    part=Image.open(p).crop(crop)
    im.paste(part,(0,i));i+=part.height+2
im.save(D/'parallel.png')
save('parallel.tsv',[dict(**sources[s],crop=' '.join(map(str,crop))) for s,*crop in selected])
