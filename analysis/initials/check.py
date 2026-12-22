"""Verify the initial collection, its source paths, ranges and example lookups."""
from survey import *
import argparse,hashlib,subprocess,tempfile
here=Path(__file__).resolve().parent

def verify():
    data=json.loads((here/'data.js').read_text().split('=',1)[1].strip().rstrip(';'))
    rows=list(table(here/'catalogue.tsv'))
    assert len({r['ink'] for r in rows})==len(rows)==len(data['records'])
    assert Counter(r['section'] for r in rows)==data['stats']['sections']
    assert len({(r['scan'],r['row']) for r in rows if r['section']=='initial'})==data['stats']['sections']['initial']
    for rec,row in zip(data['records'],rows):
        assert {k:str(v) for k,v in rec.items() if k!='glyph'}==row
    raw=list(table(base/'locations.tsv'))
    starts={(r['scan'],r['segment']) for r in raw if r['status'] in ['form','open']}
    audit=list(table(here/'survey.tsv'))
    assert len(audit)==len({(r['ink'],r['part']) for r in audit})==data['stats']['unique']
    assert {(r['scan'],r['segment']) for r in audit if r['start']=='1'}==starts
    assert len(starts)==data['stats']['starts']
    assert len({(r['scan'],r['row']) for r in audit if r['row']})==data['stats']['rows']
    assert {r['ink'] for r in raw if r['variant']=='G7b'}=={r['ink'] for r in rows if r['variant']=='G7b'}
    allids={r['ink'] for r in rows}|{i for r in rows for i in r['companions'].split()}
    assert all(r['ink'] in allids for p in (here/'readers').glob('??.tsv') for r in table(p))
    assert all(any(r['ink']==i and r['section']=='initial' for r in rows) for i in data['highlights'])
    assert {r['ink'] for r in rows if r['section']=='initial' and 'stripes' in r['features']}=={'141032001','142001001'}
    for r in rows:
        a,b,c,d=map(int,r['focus'].split())
        l,t,e,f=map(int,r['crop'].split())
        assert l<=a<c<=e and t<=b<d<=f,r['ink']
        assert r['book']==f"../parallel/index.html#{r['scan']}/0/{r['ink']}"
        assert (here/r['local']).is_file()
        assert r['yale']==sources[int(r['scan'])]['yale_original_url']
        assert r['section']!='initial' or r['position']=='1'
        assert r['section']!='elsewhere' or r['position']!='1'
    for s in table(here/'sources.tsv'):
        scan=s['order']
        assert (here/s['file']).resolve()==Path(sources[int(scan)]['file']).resolve()
        with (here/s['file']).open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==s['sha256']
        with Image.open(here/'../parallel/plates'/f'{int(scan):03}.jpg') as plate:
            assert list(plate.size)==data['sizes'][scan]
        group=[r for r in rows if r['scan']==scan]
        if not group:continue
        with Image.open(here/s['file']) as im:
            for r in group:
                with Image.open(here/r['photo']) as detail:
                    assert detail.tobytes()==im.crop(tuple(map(int,r['crop'].split()))).tobytes(),r['ink']
    for p in ['selection.jpg','patterns.jpg','../parallel/index.html','../font/forms.css','../font/MS408Forms.ttf','index.html','view.js','style.css','../dictionary/10-review/visual/reader-guide/index.html','README.md']:
        assert (here/p).exists(),p
    print(len(audit),'screened locations and parts,',len(rows),'lossless details. All original scan hashes and plate dimensions match.')

def browser(exe):
    check="""
    <script>
    window.addEventListener('load',()=>{
      try{
        const assert=(ok,t)=>{if(!ok)throw Error(t)}
        const wide=document.querySelector('.spread img')
        assert(wide.naturalWidth===gallery.sizes[141][0],'context')
        assert($('detail').scrollWidth<=$('detail').clientWidth,'modal size')
        assert(document.fonts.check('46px "MS 408 Forms"',document.querySelector('.glyph').textContent),'glyph')
        $('detail').close()
        assert(found.length===stats.sections.initial,'openings')
        document.querySelector('[data-id="marked"]').click()
        assert(found.length===8 && found[0].ink==='28001001','marks')
        assert(location.hash==='#initial/marked','permalink')
        locate()
        assert(filter==='marked' && found.length===8,'open selection')
        document.querySelector('#gallery button').click()
        assert($('detail').open,'open')
        $('next').click()
        assert(location.hash==='#141032001','next')
        $('toggle').click()
        assert($('outline').style.display==='none','outline')
        $('detail').close()
        document.querySelector('[data-id="elsewhere"]').click()
        $('find').value='G7b'
        render()
        assert(found.length===22,'elsewhere')
        reset('initial')
        $('find').value='G7b'
        render()
        assert(found.length===190,'all extended')
        $('find').value='f42v'
        render()
        assert(found[0].ink==='84001001','folio')
        $('find').value='84901008'
        render()
        assert(found.length===1 && found[0].ink==='84001001','companion')
        reset('initial')
        $('order').value='width'
        render()
        assert(found[0].ink==='83001001','width')
        for(const sec of Object.keys(sections)){
          reset(sec)
          assert($('gallery').children.length===stats.sections[sec],sec)
          assert(document.documentElement.scrollWidth<=innerWidth,'overflow '+sec)
        }
        document.title='PASS '+innerWidth
      }catch(e){document.title='FAIL '+e.message}
    })
    </script>"""
    html=(here/'index.html').read_text().replace('</body>',check+'</body>')
    with tempfile.NamedTemporaryFile(dir=here,suffix='.html',mode='w') as f,tempfile.TemporaryDirectory() as profile:
        f.write(html)
        f.flush()
        for size in ['1390,970','420,870']:
            a=subprocess.run([exe,'--headless','--disable-gpu','--disable-background-networking','--no-first-run',
                '--no-default-browser-check','--user-data-dir='+profile,'--window-size='+size,
                '--virtual-time-budget=8500','--dump-dom',Path(f.name).as_uri()+'#141032001'],text=True,stdout=subprocess.PIPE,timeout=100,check=True)
            result=a.stdout.split('<title>')[1].split('</title>')[0]
            print(result)
            assert result.startswith('PASS '),result
if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--browser')
    args=parser.parse_args()
    if args.browser:browser(args.browser)
    else:verify()
