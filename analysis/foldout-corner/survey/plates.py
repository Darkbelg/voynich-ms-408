"""Generate research plates directly from ordinary Yale TIFFs, via libvips."""
from pathlib import Path
import tempfile, os, csv, hashlib, subprocess
from base64 import b64encode
os.chdir(Path(__file__).resolve().parent)
root=Path('../../..')
register={int(r['order']):r for r in csv.DictReader(open(root/'index.csv'))}
def v(*args):
    subprocess.run(['vips', *map(str,args)], check=True)
scans=[114,*range(121,135),155,156,157,158]
def verify():
    with open('sources.csv','w') as f:
        out=csv.writer(f)
        master=list(csv.reader(open('../sources.csv')))
        out.writerow(master[0])
        for number in scans:
            r=register[number]
            filename=root/r['file']
            with open(filename,'rb') as scan:
                assert hashlib.file_digest(scan,'sha256').hexdigest()==r['sha256']
            row=next(row for row in master if row[5]==r['sha256'])
            row[0]=str(filename)
            out.writerow(row)
            if number!=158 and not Path(f'views/{number}.jpg').exists():
                v('resize',filename,f'views/{number}.jpg[Q=91]',0.195)
zodiac=[
    (127,'70v · Fish',1980,1210),(128,'70v · Ram',1640,1380),(129,'71r · Ram',1260,1480),
    (130,'71v · Bull',1430,1210),(130,'72r · Bull',3210,1140),(130,'72r · Pair',5100,1170),
    (130,'72r · Two crustaceans',7010,1240),(131,'72v · Lion',2270,1440),(131,'72v · Woman',4600,1470),
    (132,'72v · Scales',1660,1450),(133,'73r · Animal',1260,1490),(134,'73v · Archer',1650,1480)]
def plate(name,title,rows,cols,w,h,scale):
    pad=16
    tw,th=int(w*scale),int(h*scale)
    width=pad+(tw+pad)*cols
    height=56+((len(rows)+cols-1)//cols)*(th+50)
    svg=[f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{width}" height="{height}" font-family="DejaVu Sans" fill="#26353d"><rect width="100%" height="100%" fill="#faf7f0"/><text x="16" y="35" font-family="DejaVu Serif" font-size="25">{title}</text>']
    with tempfile.TemporaryDirectory(dir='.') as tmp:
        folder=Path(tmp)
        for i,(number,label,cx,cy,*rotation) in enumerate(rows):
            x=pad+(i%cols)*(tw+pad)
            y=86+(i//cols)*(th+50)
            filename=root/register[number]['file']
            img=folder/'crop.png'
            if rotation:
                v('crop',filename,folder/'square.v',cx-220,cy-220,440,440)
                v('rotate',folder/'square.v',folder/'turn.v',rotation[0])
                v('smartcrop',folder/'turn.v',img,w,h,'--interesting','centre')
            else:
                v('crop',filename,img,cx-w//2,cy-h//2,w,h)
            data=b64encode(img.read_bytes()).decode('ascii')
            svg.append(f'<text x="{x}" y="{y-9}" font-size="18">{label}</text><image x="{x}" y="{y}" width="{tw}" height="{th}" xlink:href="data:image/png;base64,{data}"/>')
        src=folder/'sheet.svg'
        src.write_text(''.join(svg)+'</svg>')
        v('svgload',src,'views/'+name+'.jpg[Q=96]')
if __name__=='__main__':
    verify()
    plate('zodiac','Above the twelve central pictures',zodiac,3,452,246,1)

    letters=[
        (158,'85v–86r · Beside the small disk',1337,6335,40),
        (132,'72v · Above the scales',1700,1441),
        (130,'72r · Above the red bull',3202,1145),
        (122,'67v · By the bent row of faces',2282,2487),
        (133,'73r · Near a star',1008,1440,38),
        (134,'73v · Between the figures',1385,1444,30),
        (134,'73v · On the arc to their left',1132,1396,53),
        (134,'73v · Higher on the same arc',1420,1144,27)]
    plate('writing','The writing beside the disk and seven comparisons',letters,2,272,124,1.8)
    figure=[
        (158,'85v–86r · Small disk',1209,6442),
        (122,'67v · Upper left',498,364),
        (122,'67v · Lower right',2182,2612),
        (122,'67v · Lower left',372,2461)]
    plate('links','Open and closed links',figure,4,564,608,0.5)

