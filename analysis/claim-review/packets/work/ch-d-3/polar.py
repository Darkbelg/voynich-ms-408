import math,glob
from PIL import Image,ImageDraw
Image.MAX_IMAGE_PIXELS=None
W={ 'leo':(131,2290,1770,(858,239,3727,3329)),'cancer':(130,7010,1450,(5755,79,8262,2821)),'gemini':(130,5135,1410,(4030,0,6202,2555)),
'taupale':(130,1445,1410,(374,321,2557,2541)),'taured':(130,3220,1390,(2134,297,4346,2431)),'aries1':(128,1670,1660,(375,398,2964,2971))}
def polar(name,scan,cx,cy,box,r0=.25,r1=None):
    im=Image.open(glob.glob(f'./images/{scan:03d}_*.tif')[0]).convert('RGB')
    R=max(cx-box[0],box[2]-cx,cy-box[1],box[3]-cy); R1=R*(r1 or 1.0); R0=R*r0
    H=900; n=100; seg=20
    rows=[]
    for start in (-5,175):
        out=Image.new('RGB',(n*seg,H))
        mesh=[]
        for i in range(n):
            a0=math.radians(start+190*i/n); a1=math.radians(start+190*(i+1)/n)
            p=lambda a,r:(cx+r*math.sin(a),cy-r*math.cos(a))
            q=[*p(a0,R1),*p(a0,R0),*p(a1,R0),*p(a1,R1)]
            mesh.append(((i*seg,0,(i+1)*seg,H),q))
        out=im.transform((n*seg,H),Image.MESH,mesh,Image.BICUBIC)
        d=ImageDraw.Draw(out)
        for k in range(0,190,10):
            x=(k+5)/190*n*seg if False else k/190*n*seg
            d.text((x,2),str((start+k)%360),fill=(255,0,0)); d.line((x,14,x,24),fill=(255,0,0))
        rows.append(out)
    s=Image.new('RGB',(n*seg,H*2+10),'white'); s.paste(rows[0],(0,0)); s.paste(rows[1],(0,H+10)); s.save(f'polar-{name}.jpg',quality=90)
if __name__=='__main__':
    import sys
    for k in (sys.argv[1:] or W): polar(k,*W[k])
