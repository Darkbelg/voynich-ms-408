import csv, subprocess, sys
herb = {int(row['id'][1:]):row for row in csv.DictReader(open('analysis/plant-label-index/herbal.csv'))}
idx = {row['order']:row for row in csv.DictReader(open('index.csv'))}
for arg in sys.argv[1:]:
 n,x,y,w,h = map(int,arg.split(','))
 d=herb[n]
 im=idx[d['scan']]
 print(n, d['folio'], im['file'], im['yale_original_url'], x,y,w,h)
 subprocess.run(['vips','crop',im['file'],f'analysis/grounding/f99r/sheets/a/{n}.jpg[Q=95]',str(x),str(y),str(w),str(h)],check=True)
