"""Reconcile every sign, source and sheet. Test actual links and filters offline."""
from inventory import *
import tempfile,sys
from PIL import Image
from review import saved
def verify():
    rows=load()
    observed=read('results/observations.tsv')
    entries=json.loads(Path('entries.js').read_text().split('const survey=')[1])
    guides=read('design/guides.tsv')
    assert len(entries)==21739
    assert len({r[0] for r in entries})==203
    assert len(guides)==32869
    assert [int(r['pos']) for r in guides]==[m['pos'] for m in rows if m['code'] in ('G2','G296')]
    targets=[(i+1,s,m[0],m[1],m[3].rstrip('?')) for i,(s,_,marks,*_) in enumerate(entries) for m in marks if m[4]]
    assert targets==[(int(m['site']),int(m['scan']),m['ink'],int(m['part']),m['pattern']) for m in guides]
    for i in range(1,907):
        with Image.open(f'plates/{i:04}.png') as im:assert im.size==(1541,1274)
    for d in read('design/sources.tsv'):assert Path(d['file']).stat().st_size==int(d['bytes'])
    assert {str(i+1):r[11] for i,r in enumerate(entries) if r[11]}=={d['site']:d['case'] for d in observed}
    print(len(targets),'signs in',len(entries),'locations, 906 sheets',len(observed),'locations with observations',flush=True)
    counts=collections.Counter(o['case'] for o in observed)
    counts.update(m[3] for m in entries)
    counts.update('revised' if m[13][0]=='revised' else 'open' for m in entries if m[13])
    assert all(Path(m[13][2]).exists() for m in entries if m[13])
    counts['all']=len(entries)
    counts['paired']=len(observed)-counts['single']
    counts['angle']=sum(bool(m[10]) for m in entries)
    return dict(counts)
counts=verify()
if '--files' in sys.argv:sys.exit(0)
desk="""<script>
window.addEventListener('load',async()=>{
try{
  const check=(test,why)=>{if(!test)throw Error(why)}
  const counts=COUNTS
  for(const [tab,n] of Object.entries(counts)){
    if(!n)continue
    history.replaceState(null,'','#'+tab)
    render()
    check(get('summary').textContent.endsWith('of '+n+' locations'),tab)
    check(document.documentElement.scrollWidth<=innerWidth,'width '+tab)
    const a=document.querySelector('.chosen')
    a.focus()
    check(!a.closest('article').querySelector('.highlight').hidden,'highlight')
  }
  const revisions=survey.filter(r=>r[13]?.[0]==='revised')
  for(const [i,r] of revisions.entries()){
    if(i%6===0){
      history.replaceState(null,'','#revised/'+(1+i/6))
      render()
    }
    const card=get('cards').children[i%6],links=card.querySelectorAll('.now a')
    check(links.length===r[13][4].length,'revised links')
    for(const [j,[id,part]] of r[13][4].entries()){
      check(links[j].hash==='#'+r[0]+'/0/'+id+'/'+part,'route '+id)
    }
  }
  get('clear').click()
  get('next').click()
  check(get('cards').firstChild.dataset.site==='7','next')
  get('prev').click()
  get('search').value='195037019'
  change()
  check(get('cards').firstChild.querySelector('.chosen').hash==='#195/0/195037019/1','ink link')
  get('clear').click()
  get('scan').value='3'
  get('shape').value='G2'
  change()
  check(get('cards').firstChild.dataset.site==='1','scan+shape')
  history.replaceState(null,'','#site/21739')
  render()
  check(get('cards').firstChild.dataset.site==='21739','last')
  const im=get('cards').querySelector('img')
  await im.decode()
  check(im.naturalWidth===1541 && im.naturalHeight===1274,'sheet')
  document.title='PASS '+innerWidth+' '+counts.paired+' paired'
}catch(e){document.title='FAIL '+e.message}
})
</script>""".replace('COUNTS',json.dumps(counts))
with tempfile.TemporaryDirectory(dir=ROOT.parents[1]) as tmp:
    def chrome(*args):
        p=subprocess.run(['/usr/bin/google-chrome-stable','--headless','--disable-background-networking',
                         '--no-first-run','--disable-gpu','--no-default-browser-check','--disable-dev-shm-usage',
                         '--user-data-dir='+tmp,'--virtual-time-budget=180000',*args],env=dict(os.environ,TMPDIR=tmp),
                         capture_output=True,text=True,timeout=210)
        if p.returncode: print(p.stderr[-700:])
        p.check_returncode()
        return p.stdout
    chrome('--window-size=1280,1050','--screenshot='+str(ROOT/'examples.png'),(ROOT/'index.html').as_uri()+'#inspect')
    with tempfile.NamedTemporaryFile(dir=ROOT,mode='w',suffix='.html') as page:
        page.write((ROOT/'index.html').read_text().replace('</body>',desk+'</body>'))
        page.flush()
        for width in [1280,500]:
            dom=chrome(f'--window-size={width},850','--dump-dom',Path(page.name).as_uri())
            title=dom.partition('<title>')[2].partition('</title>')[0][:400]
            print(title,flush=True)
            assert title.startswith('PASS ')
    book=ROOT.parent/'parallel'
    probe="""<script>
window.addEventListener('load',async()=>{
try{
  const changed=EDITS
  let checked=0
  for(let i=0;i<200 && (!scene || !$('status').hidden);i++)await new Promise(r=>setTimeout(r,100))
  if(!scene)throw Error('load')
  for(const n of new Set(changed.map(d=>+d.scan))){
    await go(n,0,false)
    for(const d of changed.filter(d=>+d.scan===n)){
      for(const [i,[label,weak,l,t,r,b]] of JSON.parse(d.parts).entries()){
        const m=scene.marks.find(m=>m.id===+d.ink && (m.part||1)===i+1)
        if(!m || [m.l,m.t,m.r,m.b].join()!==[l,t,r,b].join() || m.token!==book.key[label])throw Error('part '+d.ink+'/'+i)
        if(d.also&&!m.aliases?.includes(+d.also))throw Error('alias '+d.also)
        showPair(m)
        if(!$('construction').textContent.includes(d.note))throw Error('note '+d.ink)
        checked++
      }
    }
  }
  document.title='PASS '+checked+' revised parts in book'
}catch(e){document.title='FAIL '+e.message}
})
</script>""".replace('EDITS',json.dumps(read('results/edits.tsv')))
    with tempfile.NamedTemporaryFile(dir=book,mode='w',suffix='.html') as page:
        page.write((book/'index.html').read_text().replace('</body>',probe+'</body>'))
        page.flush()
        dom=chrome('--window-size=1280,850','--dump-dom',Path(page.name).as_uri()+'?lines#195')
        title=dom.partition('<title>')[2].partition('</title>')[0][:400]
        print(title,flush=True)
        assert title.startswith('PASS ')
