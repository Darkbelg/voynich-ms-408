from panels import *
# Left, top, right, bottom of final or isolated line incl gap for close inspection. 
boxes=[(333,550,527,669),(269,485,486,608),(350,545,636,695),(341,540,573,690),
       (297,510,661,643),(376,513,651,664),(315,420,691,551),(269,415,721,560),
       (350,532,550,670),(295,445,559,656),(261,577,535,689),(204,476,628,599)]
if __name__=='__main__':
    src=Image.open(P)
    for i,(l,t,r,b) in enumerate(boxes,1):
        a,b1,u,c,d,v=transform(i)
        k=3
        im=src.transform(((r-l)*k,(b-t)*k),Image.Transform.AFFINE,(a/k,b1/k,u+a*l+b1*t,c/k,d/k,v+c*l+d*t),Image.Resampling.BICUBIC)
        im.save(D/f'line{i:02d}.png')
