"""Reconcile every location with the editor, photo sheets and live book."""
import csv,hashlib,io,json,re,subprocess
from PIL import Image
from prepare import HERE, ROOT, PAR, rows
from compare import read, compare, review
from publish import CODES,guide_data
def verify():
    catalogue=read('catalogue.tsv')
    forms=json.loads((HERE/'forms.json').read_text())
    obj=json.loads((HERE/'catalogue.js').read_text().split('=',1)[1].rstrip(';\n'))
    assert obj==dict(forms=forms,items=catalogue,guide=guide_data())
    expected=[{k:str(v) for k,v in r.items()} for r in rows()]
    assert expected==read('inventory.tsv')
    data=compare()
    assert len(data)==len(catalogue)==len(expected)==1847
    assert review(data)==read('checks.tsv')
    extra=read('review.tsv')
    assert [r['ink'] for r in extra]==[r['ink'] for r in review(data)]
    notes={r['ink']:r for r in extra}
    ids={r['ink']:r for r in catalogue}
    assert len(ids)==len(catalogue)
    sources={r['order']:r for r in read('sources.tsv')}
    assert set(sources)=={r['scan'] for r in catalogue}
    for ref in sources.values():
        p=HERE/ref['file']
        with p.open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==ref['sha256']
        assert ref['yale_original_url']=='https://collections.library.yale.edu/download/tiff/'+ref['image_id']
        assert ref['retrieved'] and ref['institution']
        assert (PAR/'plates'/f"{int(ref['order']):03}.jpg").exists()
    seen=set()
    for r,c in zip(data,catalogue,strict=True):
        assert all(c[k]==v for k,v in r.items())
        ink=r['ink']
        assert (ROOT/r['source']).samefile(HERE/sources[r['scan']]['file'])
        if ink in notes:
            assert c['review']==notes[ink]['note'] and c['review'].strip()
            assert c['code']==CODES[notes[ink]['vote']]
        else:
            assert not c['review'] and r['a']==r['b'] and c['code']==CODES[r['a']]
        assert forms[c['code']]==[c['symbol'],c['description']]
        p=HERE/'packets'/(c['packet']+'-'+c['sheet']+'.png')
        if p not in seen:
            with Image.open(p) as im:
                assert im.width==1372 and im.height in (245,494,743)
                im.verify()
            seen.add(p)
        with Image.open(p) as im:assert ((int(c['tile'])-1)//4)*249+245<=im.height
    assert len(seen)==160 and (HERE/'packets/arm576.png').exists()
    # Independently parse each original dictionary run and verify the split export.
    saved=[r for r in read('../symbols/words.tsv') if '△' in r['symbols']]
    runs=read('runs.tsv')
    dictionary=set()
    for run,c in zip(saved,runs,strict=True):
        assert all(c[k]==run[k] for k in ('scan','word','ink','segment','before','after','status'))
        assert c['original']==run['symbols']
        for n,t,f,s in zip(run['ink'].split(),re.findall(r'(?:\[[^\]]+\]|.)~?',run['symbols']),c['forms'].split(),c['symbols'].split(),strict=True):
            if t.startswith('△'):
                assert ids[n]['code']==f and ids[n]['symbol']==s
                dictionary.add(n)
            else:assert f==t==s
    assert dictionary=={n for n,r in ids.items() if r['dictionary']=='1'}
    buf=subprocess.check_output(['node',ROOT/'analysis/grounding/display.cjs',*map(str,range(1,214))],text=True)
    visible=[r for r in csv.reader(io.StringIO(buf),delimiter='\t') if r[3]=='G7']
    assert len(visible)==len(set(r[2] for r in visible))==1824
    assert {r[2]:r[4] for r in visible}=={n:r['code'] for n,r in ids.items() if r['book']=='1'}
    assert {r[2] for r in visible}|dictionary==ids.keys()
    assert {r['code'] for r in catalogue if r['ink'] in ('200010001','200021001','200045001','200047001')}=={'G7b'}
    print('Verified',len(catalogue),'locations,',2*len(data),'independent readings,',len(notes),'further readings,',len(runs),'runs,',len(visible),'book forms,',len(sources),'original scans.')
if __name__=='__main__':verify()
