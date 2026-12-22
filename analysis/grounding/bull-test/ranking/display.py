"""Pack only local data. No requests at run time, so file:// works."""
from trials import *
def read(name):return list(rows(here/(name+'.tsv')))
src={r['order']:r for r in rows(base/'sources.tsv')}
pics=read('windows')
for r in pics:
    s=src[r['scan']]
    r.update(local='../../'+s['file'],yale=s['yale_original_url'],link='../../../parallel/index.html#'+r['scan']+'/0/'+r['ink'].split()[0])
    assert (here/r['local']).exists() and (here/r['photo']).exists()
    if r['run'] in ('13003501','13007703','12500406'):
        r['detail']={'13003501':'../plates/02.png','13007703':'../plates/08.png','12500406':'../plates/04.png'}[r['run']]
for h in hist:h['offline']='history/'+h['offline']
d=dict(singles=read('singles'),terms=glosses,pairs=read('pairs'),windows=pics,sources=hist)
(here/'results.js').write_text('const data = '+json.dumps(d,ensure_ascii=False,indent=None)+';\n',encoding='utf-8')
