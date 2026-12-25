from pathlib import Path
import csv,json,re
d=Path(__file__).resolve().parent
def read(n):return csv.DictReader(open(d/(n+'.tsv')),delimiter='\t')
reg={r['name']:[*[int(r[k]) for k in ('scan','x','y','width','height')],r['output']] for r in read('regions')}
src={r['order']:[r['yale_label'],r['file'],r['yale_original_url']] for r in read('photos')}
path=d/'index.html';txt=path.read_text()
for key,data in [('regions',reg),('original',src)]:txt=re.sub('const '+key+'=.*','const '+key+'='+json.dumps(data),txt)
path.write_text(txt)
