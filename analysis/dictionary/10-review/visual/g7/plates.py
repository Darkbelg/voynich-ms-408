"""Lossless review sheets. Libvips crops and turns only, no analysis of pixels."""
from pathlib import Path
from prepare import HERE, ROOT
import ctypes as c,ctypes.util,os,math,csv,itertools,tempfile,sys
os.environ['VIPS_CONCURRENCY']='2'
v=c.CDLL(c.util.find_library('vips'))
P=c.c_void_p
D=c.c_double
v.vips_image_new_from_file.restype=P
v.vips_error_buffer.restype=c.c_char_p
def check(rc):
    if rc:raise RuntimeError(v.vips_error_buffer())
def load(path):
    im=P(v.vips_image_new_from_file(os.fsencode(path),None))
    if not im:check(1)
    return im
def op(name,img,*args):
    out=P()
    check(getattr(v,'vips_'+name)(img,c.byref(out),*args,None))
    return out
def bounds(img):
    return v.vips_image_get_width(img),v.vips_image_get_height(img)
def save(im,path):
    check(v.vips_image_write_to_file(im,os.fsencode(path),None))
def release(*images):
    for im in images:v.g_object_unref(im)
def sheet(group,rows):
    out=HERE/'packets'/('-'.join(group)+'.png')
    W,H=340,214
    with tempfile.TemporaryDirectory() as d:
        tiles=[]
        for i,row in enumerate(rows):
            l,t,r,b,a=[int(row[k]) for k in ('left','top','right','bottom','turn')]
            x,y=(l+r)//2,(t+b)//2
            im=load(ROOT/row['source'])
            side=max(230,int(math.hypot(r-l,b-t)*1.6))
            images=[im]
            def step(name,*args):
                images.append(op(name,images[-1],*args))
            step('embed',side,side,bounds(im)[0]+2*side,bounds(im)[1]+2*side)
            step('crop',x,y,side*2,side*2)
            if a:step('rotate',D(-a))
            w,h=bounds(images[-1])
            zoom=min(1.7,148/math.hypot(r-l,b-t)) if a else min(1.7,156/(b-t),245/(r-l))
            tw,th=round(W/zoom),round(H/zoom)
            step('crop',(w-tw)//2,(h-th)//2,tw,th)
            step('resize',D(W/tw),b'vscale',D(H/th))
            assert bounds(images[-1])==(W,H)
            span=min(W-5,round((r-l)*W/tw)) if not a else 16
            label=Path(d)/f'{i}.svg'
            label.write_text(f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="31">
<rect width="100%" height="100%" fill="#faf7ef"/><g fill="#193935" font-family="DejaVu Sans" font-size="16">
<text x="7" y="20" font-weight="bold">{row['serial']}</text>
<text x="{W-8}" y="20" text-anchor="end">{row['ink']}</text></g>
<path d="M {W//2-span//2} 29 h {span}" stroke="#b04613" stroke-width="4"/>
<path d="M 164 16 h 12 l -6 8z" fill="#b04613"/></svg>""")
            hdr=load(label)
            head=op('flatten',hdr)
            tile=P()
            check(v.vips_join(head,images[-1],c.byref(tile),1,None))
            release(*images,hdr,head)
            tiles.append(tile)
        dest=P()
        check(v.vips_arrayjoin((P*len(tiles))(*tiles),c.byref(dest),len(tiles),b'across',4,b'shim',4,None))
        save(dest,out)
        release(dest,*tiles)
if __name__=='__main__':
    check(v.vips_init(b'g7'))
    v.vips_cache_set_max(25)
    if len(sys.argv)==1 or '01' in sys.argv or '01-01' in sys.argv:
        # The old guide for 576 covers only the shaft. Show its full arm in the catalogue.
        with (HERE/'inventory.tsv').open() as f:
            row=next(r for r in csv.DictReader(f,delimiter='\t') if r['ink']=='576')
        photo=load(ROOT/row['source'])
        context=op('crop',photo,153,2178,816,514)
        save(context,HERE/'packets/arm576.png')
        release(context,photo)
    for k,g in itertools.groupby(csv.DictReader(open(HERE/'inventory.tsv'),delimiter='\t'),key=lambda r:(r['packet'],r['sheet'])):
        if len(sys.argv)==1 or k[0] in sys.argv or '-'.join(k) in sys.argv:
            sheet(k,list(g))
            print(k,flush=True)
