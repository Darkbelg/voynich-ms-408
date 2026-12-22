from common import *
W,H=900,560
windows=read('windows.csv')
def box(r):
    x,y=int(r['x']),int(r['y'])
    return (x,y,x+W,y+H)
if __name__=='__main__':
    Path('Y').mkdir(exist_ok=True)
    for r in windows:
        i=int(r['yale'])
        im=yale(i)
        img=im.crop(box(r))
        img.save('Y/'+r['id']+'.png')
        r.update(image_id=ys[i]['image_id'],file=ys[i]['file'],sha256=ys[i]['sha256'],url=ys[i]['yale_original_url'],x_end=box(r)[2],y_end=box(r)[3])
    write('yale-inputs.csv',windows)
