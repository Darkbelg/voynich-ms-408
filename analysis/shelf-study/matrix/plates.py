"""Small comparison sheets from Yale TIF files and shelf scans (including embedded JPEGs)."""
from PIL import Image,ImageDraw,ImageFont
from screen import OUT,ROOT,SHELF,Y,P,table
import hashlib

plates={
 'anchors':[
 ('H001',('bodl130',56),('bodl130',64),('canon408',6)),
 ('H004',('sloane4016',19),('canon408',20),('ljs46',51)),
 ('H072',('sloane4016',172),('canon408',4),('ljs419',54))],
 'peaks':[('H067',('ljs419',50),('sloane4016',52)),
          ('F180',('ljs62',129),('ljs62',131)),
          ('F233',('sloane4016',141),('ljs419',122))],
 'ordered':[
 ('H066','H067','H068'),
 (('sloane4016',51),('sloane4016',52),('sloane4016',53)),
 ('H092','H093','H094'),
 (('canon408',126),('canon408',124),('canon408',122))],
 'controls':[
 ('F235','F236','F237'),
 (('cpp_10a_131',218),('cpp_10a_131',219),('cpp_10a_131',220)),
 ('F090','F091','F092'),
 (('ljs220',266),('ljs220',268),('ljs220',270))],
 'opening':[
 ('H001','H002','H003'),
 (('canon408',6),('canon408',7),('canon408',8)),
 (('canon408',6),('canon408',8),('canon408',10))],
 'repeat':[
 (('canon408',78),('canon408',44),('canon408',113),('canon408',20)),
 (('ljs46',101),('ljs46',10),('ljs46',18),('ljs46',51))],
 'continued':[
 ('H071','H072','H073'),
 (('canon408',3),('canon408',4),('canon408',5)),
 (('canon408',2),('canon408',4),('canon408',6))]
}
focus={'H001':(420,360,2690,3630),'H004':(815,190,2550,3610),
       'H072':(1180,200,2730,3670),'H067':(790,220,2650,3710),
       ('canon408',4):(310,180,916,1300),('canon408',20):(195,141,1002,1520),
       ('ljs46',51):(275,100,1115,1550),('bodl130',56):(190,216,956,1442),
       ('bodl130',64):(240,132,1020,1500),('canon408',6):(170,211,1126,1449)}


def item(k):
    if type(k)==str:
        y=next(r for r in Y if r['id']==k)
        return k+'  '+y['folio'],ROOT/y['image'],tuple(map(int,y['box'].split(','))),y['url'],y['sha256']
    p=next(r for r in P if r['id']==k[0] and int(r['view'])==k[1])
    return p['shelfmark']+'   '+str(k[1]), SHELF/p['image'],None,p['source_url'],p['image_sha256']


def build():
    report=[]
    for name,runs in plates.items():
        w,h=(382,520) if name=='anchors' else (414,495)
        f=ImageFont.load_default(size=17)
        canvas=Image.new('RGB',(w*len(runs[0]),h*len(runs)),(250,248,241))
        d=ImageDraw.Draw(canvas)
        for i,run in enumerate(runs):
            for j,k in enumerate(run):
                label,path,bb,url,digest=item(k)
                assert path.exists() and hashlib.sha256(path.read_bytes()).hexdigest()==digest
                with Image.open(path) as src:
                    if name in ('anchors','peaks'):
                        bb=focus.get(k,bb)
                    bb=bb or (0,0,*src.size)
                    assert 0<=bb[0]<bb[2]<=src.width and 0<=bb[1]<bb[3]<=src.height
                    im=src.crop(bb).convert('RGB')
                    im.thumbnail((w-14,h-42),Image.Resampling.LANCZOS)
                    x=j*w+(w-im.width)//2
                    y=i*h+32+(h-39-im.height)//2
                    d.text((j*w+9,i*h+6),label,font=f,fill=(4,43,33))
                    canvas.paste(im,(x,y))
                report.append([name,i+1,j+1,label,path.relative_to(ROOT),','.join(map(str,bb)),url,digest])
        canvas.save(OUT/(name+'.jpg'),quality=92,optimize=True)
    table('plates.tsv','sheet row col label local box url sha256',report)


if __name__=='__main__':
    build()
