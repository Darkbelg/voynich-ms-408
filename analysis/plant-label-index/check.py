"""Check the published register, local evidence paths, text lines and reader controls."""
from details import jobs,read,Path,subprocess
from urllib.parse import unquote,urlsplit
import re
for url in re.findall(r'\]\(([^)]+)\)',Path('README.md').read_text()):
    ref=urlsplit(url)
    if not ref.scheme: assert Path(unquote(ref.path)).is_file(),url
rows=read('index.csv')
assert len(rows)==len(set(r['id'] for r in rows))==238
assert len(read('comparisons.csv'))==51984
imgs=list(jobs())
assert len(imgs)==664
for img,src,*_ in imgs:
    assert Path(img).stat().st_size>0 and Path(src).is_file(),img
for r in rows:
    for side in ['source_file','target_file']:assert Path(r[side]).is_file(),r[side]
for ed in ['ZL3b','IT2a']:
    lines=Path('../../handoff/sources/'+ed+'-n.txt').read_text().splitlines()
    for r in rows:
        for a,b in [('line','raw'),('textline','context')]:
            n=r[ed[:2]+'_'+a]
            if n:
                v=lines[int(n)-1].split('>',1)[1].strip()
                assert v==r[ed[:2]+'_'+b].strip(),(r['id'],ed,n,v,r[ed[:2]+'_'+b])
print('All report links, image files, indexed lines and row counts passed.',flush=True)
stub="""const ui={}; const document={querySelector(q){return ui[q]??={value:'',children:[],innerHTML:'',clientHeight:0}},addEventListener(){}},location={hash:''};
const assert=require('node:assert/strict');
"""
tests="""
assert.equal(matches.length,238);assert.equal(matches[at].id,'93');
$('#q').value='#212';filter();assert.equal(matches.length,1);assert($('article').innerHTML.includes('koldarod'));
$('#q').value='';$('#page').value='top';filter();assert.equal(matches.length,153);
$('#page').value='176';filter();assert.equal(matches.length,20);
$('#page').value='';$('#res').value='primary';filter();assert.equal(matches.length,77);
$('#res').value='Exact';filter();assert.equal(matches.length,1);assert.equal(matches[0].id,'93');
$('#res').value='';filter();
for(let j=0;j<data.length;j++){select(j);assert(!$('article').innerHTML.includes('undefined'));assert(!$('article').innerHTML.includes('src=""'))}
"""
for doc in ['index.html','portable.html']:
    js=Path(doc).read_text().split('<script>')[1].split('</script>')[0]
    subprocess.run(['node'],input=stub+js+tests,text=True,check=True)
    print(doc,'passed filters, search and all 238 detail views.')
