// Exercise the gallery with synthetic v1 data. No browser, profile or saved user data.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict')
const read=file=>fs.readFileSync(__dirname+'/'+file,'utf8')
const keep={state:'Keep for review',note:''}
const fixture={
  '203/H072':keep,
  '141/H084/features/root':{state:'Plausible',note:'Root <test>'},
  '141/H084':keep,
  '69/H080':{state:'Uncertain',note:'Faint'},
  '94/H134':{state:'Rule out',note:''},
  '105/H095':keep
}
const data=new Map([['ms408-visualize-roots-v1',JSON.stringify(fixture)]])
const stub=()=>({value:'',checked:false,hidden:true,classList:{remove(){},toggle(){}},
  close(){},querySelector(){return null},querySelectorAll(){return []},insertAdjacentHTML(){}})
const elements={}
const dom=id=>elements[id]??=stub()
dom('drawingOrder').value='score'
dom('map').querySelector=()=>stub()
const location={hash:''}
const context=vm.createContext({
  console,assert,location,document:{...stub(),getElementById:dom,body:stub(),addEventListener(){}},
  history:{replaceState(a,b,url){location.hash=url}},window:{addEventListener(){},scrollTo(){}},
  localStorage:{getItem:k=>data.get(k),setItem:(k,v)=>data.set(k,v)},
  clearTimeout(){},setTimeout(){},confirm:()=>true
})
for(const [,file] of read('index.html').matchAll(/<script defer src="([^"]+)"/g)){
  vm.runInContext(read(file),context,{filename:file})
}
assert.equal(data.get('ms408-visualize-roots-v1'),JSON.stringify(fixture))
vm.runInContext(`
  // The tests inspect generated markup and navigation. Skip canvas painting.
  drawPhotos=()=>{};updateDetails=()=>{};listCandidates=()=>{}
  const stage=()=>$('stage').innerHTML
  const queueIds=()=>filtered.map(e=>e.id).join(',')
  const visit=hash=>{location.hash=hash;route()}
  assert.equal(matchesByDrawing.size,3)
  assert.equal(filtered.length,169)
  assert.equal(x.id,'212')
  assert(stage().includes('3.5-point lead · Both readers chose the same plant'))
  for(const [drawing,parts] of Object.entries(comparisons)){
    for(const {items} of Object.values(parts)){
      const guide=scoreGuide(items)
      const gap=items[4].score-items[3].score
      assert.equal(guide.includes('tied at'),gap===0)
      const agree=items.slice(0,4).every(c=>[0,1].every(j=>total(c.readings[j])<total(items[4].readings[j])))
      assert.equal(guide.includes('Both readers chose the same plant'),agree,drawing)
    }
  }
  visit('#top/213/root')
  assert(stage().includes('0.5-point lead · Reader B tied 3 for first'))
  visit('#top/222/leaf')
  assert(stage().includes('0.5-point lead · Reader B tied 2 for first'))
  visit('#top/212')
  assert(filtered.includes(entries['69'])&&filtered.includes(entries['94']))
  assert(!filtered.includes(entries['141']))
  actions('matchFilter','matched')
  assert.equal(filtered.length,3)
  assert($('gallery').innerHTML.includes('f37v'))
  assert($('gallery').innerHTML.includes('Saved match'))
  actions('small','141');route()
  assert.equal(organ,'root')
  assert(stage().includes('href="#141/H084/features/root"'))
  assert(stage().includes('href="#141/H084"'))
  assert.equal((stage().match(/proposal matched/g)||[]).length,1)
  actions('matchFilter','all')
  assert.equal(filtered.length,172)
  actions('matchFilter','todo')
  visit('#saved')
  assert(stage().includes('Root &lt;test&gt;'))
  assert(stage().includes('3 of 172 drawings matched'))
  assert(stage().includes('<b>3</b> distinct pairs'))
  assert(stage().includes('<b>2</b> with a readable caption'))
  assert(stage().includes('<b>1</b> with a repeat'))
  assert(stage().includes('<b>0</b> with firm spacing'))
  assert(stage().includes('#141/H084/writing/root'))
  assert(stage().includes('Repeated with doubtful spacing'))
  assert(stage().includes('No separate caption indexed'))
  assert(stage().includes('No indexed repeat'))
  actions('remove','141/H084')
  assert(!filtered.includes(entries['141']))
  actions('remove','141/H084/features/root')
  assert(filtered.includes(entries['141']))
  actions('resume');route()
  assert.equal(x.id,'212')
  const before=queueIds()
  const check=filtered[7],prev=filtered[6],next=filtered[8]
  const part=galleryPart(check)
  visit(pairURL(check.id,best(check,part),'features',part))
  actions('bookmark')
  assert(!filtered.includes(check))
  assert(stage().includes('Next unmatched'))
  assert.equal(matchesFor(check).length,1)
  move(1);route();assert.equal(x,next)
  move(-1);route();assert.equal(x,prev)
  visit('#'+matchesFor(check)[0].id)
  move(-1);route();assert.equal(x,prev)
  visit('#'+matchesFor(check)[0].id)
  actions('bookmark')
  assert.equal(queueIds(),before)
  visit('#69/H080')
  $('decision').value='Plausible';$('comment').value='one'
  actions('saveNote')
  assert(!filtered.includes(x))
  $('decision').value='Rule out';actions('saveNote')
  assert(filtered.includes(x))
  assert.equal(saved['69/H080'].note,'one')
  $('query').value='#203';drawGallery()
  assert.equal(filtered.length,0)
  assert($('gallery').innerHTML.includes('Show matched drawings'))
  actions('matchFilter','matched')
  assert.equal(queueIds(),'203')
  resetFilter();actions('matchFilter','todo')
  $('drawingOrder').value='folio';drawGallery()
  assert(!filtered.includes(entries['203']))
  visit('#map/180')
  assert(stage().includes('✓ 203'))
  // All 172 have a match, then the last two are reopened.
  saved=Object.fromEntries(small.map(e=>[e.id+'/'+best(e,mainPart(e)),{state:'Plausible',note:''}]))
  indexMatches();drawGallery()
  assert.equal(filtered.length,0)
  visit('#top');assert.equal(location.hash,'saved')
  visit('#saved');assert(stage().includes('172 of 172 drawings matched'))
  const last=Object.keys(saved).slice(-2)
  actions('remove',last[0]);actions('remove',last[1])
  assert.equal(filtered.length,2)
  actions('resume');route();assert.equal(x,filtered[0])
  move(1);route();assert.equal(x,filtered[1])
  console.log('Passed existing saves, all 172 drawings, part-specific matches, writing checks, filtering, navigation, notes and removal.')
`,context)
