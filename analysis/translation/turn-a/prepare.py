from pathlib import Path
import hashlib, csv, subprocess
P=Path(__file__).resolve().parent
R=P.parents[2]
src={int(x['order']):x for x in csv.DictReader(open(R/'analysis/dictionary/10-review/corpus/sources.csv'))}
regions=[('f44v',88,860,920,2120,1530),('f44v-detail',88,994,1163,1880,1280),('f114v-upper',202,1485,930,2642,1460),('f114v-upper-detail',202,1610,1150,2530,1255),('f114v-lower',202,1170,2495,2510,3090),('f114v-lower-detail',202,1366,2760,2310,2875),('upper-neighbours',202,1810,1080,2510,1295),('lower-neighbours',202,1620,2730,2110,2900)]
def hashfile(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
with open(P/'sources.tsv','w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow(['detail','scan','folio','original_box','scale','tiff','yale','institution','retrieved','sha256','detail_sha256'])
    for name,n,x,y,r,b in regions:
        z=src[n]
        t=R/z['file']
        assert hashfile(t)==z['sha256']
        file=P/(name+'.png')
        cmd=['vips','crop',t,file,str(x),str(y),str(r-x),str(b-y)]
        if name.endswith('-detail'):
            cmd[3]=P/(name+'-native.png')
        subprocess.run(cmd,check=True)
        outs=[(cmd[3],1)]
        if name.endswith('-detail'):outs.append((file,2))
        if name.endswith('-neighbours'):outs.append((P/name.replace('neighbours','check.png'),2.7 if name.startswith('upper') else 3.75))
        for out,scale in outs:
            if scale!=1:subprocess.run(['vips','resize',cmd[3],out,str(scale),'--kernel','nearest'],check=True)
            w.writerow([out.name,n,z['yale_label'],f'{x},{y},{r},{b}',scale,'../../../'+z['file'],z['yale_original_url'],z['institution'],z['retrieved'],z['sha256'],hashfile(out)])
