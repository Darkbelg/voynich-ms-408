from pathlib import Path
import math,csv,subprocess,hashlib
D=Path(__file__).resolve().parent
R=D.parents[2]
src=next(r for r in csv.DictReader(open(R/'analysis/dictionary/10-review/corpus/sources.csv')) if r['order']=='122')
tiff=R/src['file']
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(tiff)==src['sha256']
def run(*args):
    subprocess.run(['vips',*args],check=True)
run('crop',tiff,D/'overview.png','2430','280','2480','2530')
run('resize',D/'overview.png',D/'orientation.png','0.6')
with open(D/'sources.tsv','w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow(['view','source','folio','scan','institution','yale','retrieved','sha256','derived_sha256','geometry'])
    def record(file,desc):
        w.writerow([file.name,'../../../'+src['file'],src['yale_label'],src['order'],src['institution'],src['yale_original_url'],src['retrieved'],src['sha256'],sha(file),desc])
    record(D/'overview.png','Native box 2430 280 4910 2810')
    record(D/'orientation.png','Overview 60 percent')
    for deg in (90,210,228,246,261,285,309,332):
        t=math.radians(deg-90)
        c,s=math.cos(t),math.sin(t)
        mat=' '+' '.join(map(str,(c,s,-s,c)))
        file=D/f'{deg:03d}.png'
        run('affine',tiff,file,mat,'--idx=-3690','--idy=-1520','--oarea=305 -160 870 320','--interpolate','nearest')
        record(file,f'Centre 3690 1520. Outward {deg} degrees clockwise from noon. Nearest pixel. Local box 305 -160 1175 160')
        focus=D/f'{deg:03d}-focus.png'
        mat=' '+' '.join(map(str,(3*c,3*s,-3*s,3*c)))
        run('affine',tiff,focus,mat,'--idx=-3690','--idy=-1520','--oarea=1080 -348 1440 648','--interpolate','nearest')
        record(focus,f'Centre 3690 1520. Outward {deg} degrees from noon, 3 times nearest pixel. Local box 360 -116 840 100')
    run('crop',tiff,D/'west.png','2770','650','1040','1730')
    record(D/'west.png','Native box 2770 650 3810 2380')
    run('crop',tiff,D/'crossing.png','2920','1530','400','400')
    record(D/'crossing.png','Native box 2920 1530 3320 1930')
    run('rot',D/'crossing.png',D/'crossing-flipped.png','d180')
    record(D/'crossing-flipped.png','Turn crossing 180 degrees')
    run('resize',D/'crossing-flipped.png',D/'crossing-large.png','3','--kernel','nearest')
    record(D/'crossing-large.png','Crossing turned 180 degrees and magnified 3 times nearest pixel')
