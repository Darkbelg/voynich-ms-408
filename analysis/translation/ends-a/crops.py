"""Re-create eight native boxes and orient their printed labels inward."""
from pathlib import Path
import math,csv,subprocess,hashlib
D=Path(__file__).resolve().parent
R=D.parents[2]
src=next(r for r in csv.DictReader(open(R/'analysis/dictionary/10-review/corpus/sources.csv')) if r['order']=='126')
tiff=R/src['file']
coords=R/'analysis/sky/scan-126/crops/coordinates.csv'
boxes={r['file']:r for r in csv.DictReader(coords.open())}
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(tiff)==src['sha256']
def run(*args):
    subprocess.run(['vips',*args],check=True)
with open(D/'sources.tsv','w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow(['view','source','folio','scan','institution','yale','retrieved','sha256','derived_sha256','geometry'])
    def record(file,desc):
        w.writerow([file.name,'../../../'+src['file'],src['yale_label'],src['order'],src['institution'],src['yale_original_url'],src['retrieved'],src['sha256'],sha(file),desc])
    run('crop',tiff,D/'left.png','0','0','3000','3876')
    record(D/'left.png','Native left side 0 0 3000 3876')
    run('resize',D/'left.png',D/'map.png','0.4')
    record(D/'map.png','Left side 40 percent')
    for num in (5,6,8,10,14,18,19,25):
        r=boxes[f'spoke-{num:02}.png']
        native=D/r['file']
        run('crop',tiff,native,r['x0'],r['y0'],r['width'],r['height'])
        record(native,'Native box '+' '.join(r[x] for x in ('x0','y0','x1_exclusive','y1_exclusive')))
        x,y=map(int,(r['tip_x_approx'],r['tip_y_approx']))
        t=math.atan2(1730-y,1875-x)
        c,s=math.cos(t),math.sin(t)
        file=D/f'{num:02}-in.png'
        mat=' '+' '.join(map(str,(3*c,3*s,-3*s,3*c)))
        run('affine',tiff,file,mat,f'--idx={-x}',f'--idy={-y}','--oarea=-927 -378 1278 744','--interpolate','nearest')
        record(file,f'Tip {x} {y} towards 1875 1730. Magnified 3 times nearest pixel. Local box -309 -126 117 122')
        # Exact right-angle turns retain the native pixel grid.
        quarter=round(-2*t/math.pi)%4
        file=D/f'{num:02}-native.png'
        temp=D/f'{num:02}-square.png'
        run('crop',native,temp,'145','120','295','295')
        if quarter:
            run('rot',temp,file,'d'+str(90*quarter))
        else:
            file=temp
        record(temp,f'295 pixel square in {native.name}, origin 145 120')
        if quarter:
            record(file,f'Turn square {90*quarter} degrees clockwise')
        large=D/f'{num:02}-large.png'
        run('resize',file,large,'4','--kernel','nearest')
        record(large,f'Enlarge {file.name} 4 times nearest pixel')
        # Identical local rectangle of the inward reading, focused on the low strokes.
        details=D/f'{num:02}-detail.png'
        mat=' '+' '.join(map(str,(6*c,6*s,-6*s,6*c)))
        run('affine',tiff,details,mat,f'--idx={-x}',f'--idy={-y}','--oarea=-968 -194 830 408','--interpolate','nearest')
        record(details,f'Tip {x} {y} towards 1875 1730. Nearest pixel. Local box in sixths -968 -194 -138 214')
