'use strict'
// Preserve the distinction between an atlas entry, a recorded suggestion, and a visual match.
// The working identification is fixed in HYPOTHESES.md. Preserve the earlier scores below.
const workingPlantNames={H004:{common:'Vervain',latin:'Verbena officinalis',study:'../rescan/index.html#f3r'}}
const nameSearch=Object.fromEntries(Object.entries(plantRecords).map(([id,r])=>[id,
  (workingPlantNames[id]?workingPlantNames[id].common+' '+workingPlantNames[id].latin+' ':'')+
  [...r.atlas,...r.studies].map(c=>c.common+' '+c.latin+' '+(c.authors||[]).map(a=>a[0]).join(' ')).join(' ')+
  (r.pageOnly?'':' '+r.early.join(' '))]))
const researchers=['Theodore Petersen','Ethel Voynich · Grolier','Ethel Voynich · Beinecke']
const sharedSources={
  f41v:'Bax credits Sherwood for the coriander proposal on page 23.',
  f29v:'Bax cites both Velinska and Sherwood for black cumin on page 42.',
  f2r:'Bax cites Sherwood and Velinska for the genus Centaurea.',
  f3v:'Bax discusses Sherwood’s proposed hellebore. Agreement on the genus leaves the species open.'
}
function showNamePage(id){
  if($('modal').open)$('modal').close()
  const dest='#names/'+id+'/'+x.id+'/'+organ
  if(dest!==location.hash)location.hash=dest
}
function nameBox(e,compact=false){
  const r=plantRecords[e.id]
  const working=workingPlantNames[e.id]
  const sources=r.studies.slice(0,2).map(c=>`<span class="byline"><span>${esc(c.common)}</span><small>${esc(c.authors.map(a=>a[0]).join(' · '))}</small></span>`).join('')
  return `<button type="button" class="name-box${compact?' compact':''}" data-do="names" data-id="${e.id}" aria-label="Plant names and sources for ${fmt(e)}">
    ${working?`<span class="name-warning">Working identification · ${esc(working.common)}</span>`:''}
    <span class="name-caption">${working?'Earlier atlas':'Atlas'} · ${e.folio} ${icon('next',14)}</span>
    <span class="name-order">${r.atlas.slice(0,3).map((c,i)=>`<span title="${esc(c.latin)}"><b>${i+1}</b>${esc(c.common)}</span>`).join('')}</span>
    ${r.caution?`<span class="name-warning">${e.folio==='f29r'?'Foxglove disputed':e.folio==='f6v'?'First two tied':'Genus tentative'}</span>`:''}
    ${compact?'':`<span class="source-short">${sources||`<span>${r.pageOnly||r.unmapped.length?'Check page assignments':'Check earlier notes'}</span>`}</span>`}
    <span class="see-names">Names &amp; sources ${icon('next',14)}</span></button>`
}
function nameEvidence(e){
  const r=plantRecords[e.id]
  const working=workingPlantNames[e.id]
  const old=r.early.map((entry,i)=>entry?`<div><dt>${researchers[i]}</dt><dd>${esc(entry)}</dd></div>`:'').join('')
  const later=r.studies.map(c=>`<div><dt>${esc(c.common)} ${c.latin&&c.latin!==c.common?`<em>${esc(c.latin)}</em>`:''}</dt>
    <dd>${c.authors.map(([by,n])=>`<a href="names/garden.html#L${n}" target="_blank" title="Garden entry, line ${n}">${esc(by)} ↗</a>`).join(' · ')}</dd></div>`).join('')
  return `<section class="research-names">
    ${working?`<h2>${esc(working.common)} · <em>${esc(working.latin)}</em></h2>
    <p class="name-caution">Working identification for ${e.folio}. Use this name for description and formula tests. The writing and any link to a smaller drawing remain open. <a href="${working.study}">Compare the passages</a> · <a href="../rescan/f3r/README.md">Findings</a></p>`:''}
    <div class="row"><h2>${working?'Earlier atlas proposals':'Proposed plant names'}</h2><a href="plant-names.tsv" class="text" download>Export TSV</a></div>
    <p class="small">The atlas weighs historical availability and visible traits. A high rank leaves the plant’s identity open.</p>
    ${r.caution?`<p class="name-caution">${esc(r.caution)} ${e.folio==='f6v'?'':`<a href="../medieval-plant-calibration-independent/results.csv" target="_blank">Test results · ${e.folio==='f41v'?'K26':'K16'} ↗</a>`}</p>`:''}
    <ol class="atlas-names">${r.atlas.map((c,i)=>`<li><b>${i+1}</b><div><h3>${esc(c.common)} <em>${esc(c.latin)}</em></h3>
      <p>${esc(c.reason)}</p><small>${esc(c.context)} · Atlas row ${c.line}</small></div></li>`).join('')}</ol>
    <h2>Previous studies</h2>
    ${later?`<p class="small">Attributions recorded in The Voynich Garden. Linked names open the archived entries.</p>
      <dl class="name-entries">${later}</dl>`:''}
    ${sharedSources[e.folio]?`<p class="small">${sharedSources[e.folio]} <a href="../reproductive-tests/04-astronomy/bax.txt" target="_blank">Bax, 2014 · local text</a> · <a href="https://stephenbax.net/wp-content/uploads/2014/01/Voynich-a-provisional-partial-decoding-BAX.pdf" target="_blank">Paper ↗</a></p>`:''}
    ${r.unmapped.length?`<p class="name-caution">The Garden uses different plant or panel labels here. These records remain unassigned to this crop. ${r.unmapped.map(([id,n])=>`<a href="names/garden.html#L${n}" target="_blank">${id} ↗</a>`).join(' · ')}</p>`:''}
    <h3>Earlier notes on ${e.folio}</h3>
    ${r.pageOnly?'<p class="small">There are two plants on this folio. Check which side each note refers to.</p>':''}
    ${old?`<dl class="name-entries notebook">${old}</dl>`:'<p class="small">No entry in the earlier table.</p>'}
    <p class="small">Petersen sometimes quotes other botanists. The two Voynich notebooks share one author. Original spelling and question marks are retained.</p>
    <div class="bar source-links"><a href="names/early.html#L${r.earlyLine}" target="_blank">Zandbergen’s table</a> · <a href="https://www.voynich.nu/extra/herb_oldid.html" target="_blank">Original ↗</a>
    · <a href="names/garden.html" target="_blank">Garden register</a> · <a href="https://thevoynichgarden.cryptobotany.org/proposals_table" target="_blank">Original ↗</a> · <a href="names/sources.tsv">Source log</a></div>
  </section>`
}
function namesView(){
  const e=y,c=suggestion(e)
  document.title=fmt(e)+' · Plant names · Visualize Roots'
  const hits=small.flatMap(z=>hitParts(z,e.id).map(p=>[z,p]))
  $('stage').innerHTML=`<div class="top">
    <div class="tools">${control('browse','grid','Find drawing','','icon phone')}<h1>${e.folio} <span>${e.id}</span></h1>
    <span class="pager">${control('prev','prev','Previous plant')+control('next','next','Next plant')}</span></div>
    <div class="tools"><button class="btn" data-do="all">${icon('search',15)} All 134 plants</button>
    <button class="btn primary" data-do="candidate" data-id="${e.id}">${icon('compare',15)} Compare with #${x.id}</button></div></div>
    <div class="name-layout">
     <section class="plant-portrait"><div class="overline"><strong>${fmt(e)}</strong><button class="text" data-do="context" data-id="${e.id}">${icon('map',15)} Page context</button></div>
      <button class="plate-view" data-do="zoom" data-id="${e.id}" aria-label="Enlarge ${fmt(e)}">${c?plantPicture(e,c):`<img src="${tile(e)}" alt="${esc(e.note)}">`}</button>
      ${c?`<div class="row"><a href="${topURL(x.id,organ)}">#${x.id} · ${partNames[organ]}</a>${ringButton()}</div>`:''}
      <p class="small">${esc(plantRecords[e.id].review)}</p>
      ${hits.length?`<h3>Similar drawings</h3><div class="bar">${hits.map(([z,p])=>`<a href="${pairURL(z.id,e.id,'features',p)}" class="chip">#${z.id} · ${partNames[p]}</a>`).join('')}</div>`:''}
     </section>
     ${nameEvidence(e)}
    </div>
    ${foot(e)}
    <div class="sourceline"><a href="../../Historical%20Voynich%20atlas.html" target="_blank">Historical atlas</a><a href="../../Historical%20plant%20matches.csv" download>Full atlas CSV</a><a href="names/studies.tsv" download>Researcher attributions</a></div>`
}
