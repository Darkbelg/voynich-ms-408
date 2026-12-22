from choose import *

def card(im,v):
    x,y,w=v['x'],v['y'],v['w']
    z=im.crop((x-w,y-3*w//2,x+w,y+3*w//2)).convert('RGB')
    # Integer enlargement duplicates original pixels. Tiny guide ticks in the guards only.
    scale=3
    z=z.resize((6*w,9*w),Image.Resampling.NEAREST)
    p=ImageDraw.Draw(z)
    for edge,d in [(w/2,-1),(1.5*w,1)]:
        X=int(edge*scale)
        axis=(v['left']-y+1.5*w+edge*(v['right']-v['left'])/(2*w))*scale
        for offset,col in [(-1,'cyan'),(-.5,'cyan'),(-.25,'yellow'),(.25,'yellow'),(0,'red')]:
            Y=round(axis+offset*scale*w)
            p.line((X+d,Y,X+10*d,Y),col,2)
        for Y in [0,9*w-1]:p.line((X,Y,X,Y+(7 if Y==0 else -7)),'lime',2)
    return z

if __name__=='__main__':
    paths={int(s['scan']):s['file'] for s in rows('sources.csv')}
    tiles={}
    V=readnum('map.csv')
    for s,path in paths.items():
        im=Image.open(path)
        for v in V:
            if v['scan']==s:tiles[v['id']]=card(im,v)
    for j in range(0,len(V),40):
        out=Image.new('RGB',(8*146,5*222),'#262626')
        p=ImageDraw.Draw(out)
        for i,v in enumerate(V[j:j+40]):
            X=i%8*146;Y=i//8*222
            out.paste(tiles[v['id']],(X,Y+18))
            p.text((X,Y),v['id']+'   w='+str(v['w']))
        out.save('blind/'+str(j//40)+'.png')
