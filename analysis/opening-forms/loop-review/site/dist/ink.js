const $=id=>document.getElementById(id), main=$('main'), spots=data.spots
const archive='ms408-votes-v1'
let votes={},filter='All',place='right',scale=1
try{votes=JSON.parse(localStorage.getItem(archive)||'{}')}catch{}
function download(name,obj){
 const a=document.createElement('a')
 a.href=URL.createObjectURL(new Blob([JSON.stringify(obj,null,2)],{type:'application/json'}))
 a.download=name+'.json';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000)
}
$('sources').onclick=()=>download('ms408-image-records',data)
function photo(key,label,boxes=[]){
 const marks=boxes.map(([x,y,w,h])=>`<i class="focus" style="--x:${x}%;--y:${y}%;--w:${w}%;--h:${h}%"></i>`).join('')
 return `<button class="photo" data-image="${key}" aria-label="Enlarge ${label}"><img src="${key}.png" alt="${label}">${marks}</button>`
}
function fig(key,label,text,boxes=[]){
 return `<figure><div class="loc">${label}</div>${photo(key,label,boxes)}<figcaption>${text}</figcaption></figure>`
}
function head(k,title,sub){
 return `<div class="kicker">${k}</div><h1>${title}</h1><p class="intro">${sub}</p>`
}
function guide(title){
 return `<div class="titleline"><span class="tag">${title}</span><label><input id="guide" type="checkbox" ${main.classList.contains('clean')?'':'checked'}>Show guides</label></div>`
}
function spot(s,title,review=false){
 const name=`${s.scan.padStart(3,'0')} · ${s.folio} · line ${s.row}`
 return `<figure><div class="loc"><span>${name}</span><span>${review?'x '+s.x+' · y '+s.y:''}</span></div>
 ${photo(s.key,name,[[19,19,25,57]])}
 ${review?`<div class="shape muted">Shape · ${s.shape} &nbsp; / &nbsp; ${s.contact==='none'?'no mark':'contact · '+s.contact}</div>`:`<h3>${title}</h3>`}
 <figcaption>${s.note}</figcaption>
 ${review?`<div role="group" aria-label="Compare ${name} at x ${s.x} with f7r" class="vote">${['Group','Separate','Unsure'].map(v=>`<button data-spot="${s.key}" aria-pressed="${votes[s.key]===v}" class="${votes[s.key]===v?'on':''}">${v}</button>`).join('')}</div>`:''}</figure>`
}
function grid(content,two=false){return `<div class="grid ${two?'two':''}">${content}</div>`}
function compare(){
 main.innerHTML=head('Folio 7  ·  Both sides of the leaf','One sign, three shapes?','Look just above the short horizontal bar. Two low curves hang from its ends. The mark above changes from a hook to a narrow loop to a wider arch.')+
 guide('Same scale · Select any picture to enlarge')+
 grid(['The hook','The narrow loop','The open arch'].map((t,i)=>spot(spots[i],t)).join(''))+
 `<p class="finding">I would look these up together. The two examples on f7v repeat a longer stretch of writing. On f7r the match stops at the bar and its raised mark.</p>
 <section><h2>Follow the writing to the right</h2><p>In the first complete line below, compare the two outlined stretches. Both begin with the marked bar, a short bend, an oval and two stacked loops. Only the second continues into slants and a broad curl. The pair at the far left has a bare bar and a separate curl beyond the oval.</p>
 ${fig('verso','016 · f7v · line 6','The longer sequence starts again with a different shape above the bar. A shared opening does not settle where a word ends.',[[23.3,30,17.1,27],[42.1,34,17.4,27]])}</section>
 <section><h2>Which two on f7v?</h2><p>There is another pair at the very top of the page. I’ve included both possibilities. On f7r the target is the first low bar after the wide gap, just before the small oval.</p>`+
 grid(fig('recto','015 · f7r · first line','The small hook sits to the left of the tall looped shape. The low pair goes straight into an oval, with no extra low bend.',[[51,25,13,28]])+
 fig('first','016 · f7v · first line','The left mark is a faint bent slant. The one to its right looks more like an eye. Only the second has an extra low bend before the descending end.',[[28,39,12,25],[46,38,12,25]]),true)+
 `</section><section><h2>What happens without the mark?</h2><p>On the next leaf, look at the two outlined stretches on the top row. A low bar, oval and crossed loop occur with and without a raised curve. The third row repeats the pattern with a tighter loop. So the continuation alone cannot tell us whether to supply a mark.</p>${fig('next','018 · f8v · lines 1–3','The dark speck above the first oval sits to the right of the arch. It is separate from the arch.',[[15,18,22,25],[62,29,20,19],[75,61,20,24]])}</section><section><h2>What would settle it?</h2><p>A mark added to a common base could distinguish two readings. The bare versions are a reason to keep that possibility open. If well-preserved open and closed forms repeatedly take different continuations in comparable passages, I would split them. So far this helps us find repetitions. We still cannot assign a letter, sound or meaning.</p><div class="controls"><a class="action" href="#groups">Review the examples</a><a href="#more">Compare three more forms</a></div></section>`
}
function light(){
 const right=place==='right'
 const box=right?[[67,49,16,31]]:[[16,20,16,25]]
 main.innerHTML=head('Folio 8r  ·  The next leaf','Does the hook touch the bar?','The public multispectral set contains neither side of folio 7. It also omits f87r. On f8r we can check a similar mark in the same position under different lighting.')+
 `<div class="controls">${[['right','Faint hook at right'],['left','Pointed arch at left']].map(([key,title])=>`<button data-side="${key}" aria-pressed="${place===key}" class="${place===key?'on':''}">${title}</button>`).join('')}</div>`+
 guide('017 · f8r · first line · Different cameras and scales')+
 grid(fig(place,'Yale · visible colour',right?'The hook looks as if it stops short of the bar.':'The right leg of the pointed arch seems to reach the bar.',right?[[64,43,15,24]]:[[14,31,16,25]])+
 fig(place+'004','Capture 004 · green light',right?'Look closely for a fine diagonal descending to the left.':'The fine right leg is faint but traceable.',box)+
 fig(place+'007','Capture 007 · 365 nm UV',right?'The fine diagonal is easier to trace all the way to the bar.':'The right leg appears to meet the bar. The left leg ends above it.',box))+
 `<p class="finding">${right?'I would change this f8r entry from “apparent gap” to “probable contact”. A faint line is also visible in green light. UV makes it easier to follow.':'Both exposures support contact on one side. A mark can touch the bar and still be open.'} Neither observation establishes what the pen did on f7.</p>
 <section><h2>Check the comparison</h2>`+grid(fig(place+'017','Capture 017 · UV with blue filter','This view is softer. Compare the same junction with 004 and 007.',box)+
 fig(right?'left':'right',right?'Same line · near the start':'Same line · near the end',right?'The next bare pair has an oval and high curl much like the ending at right. A dot above it does not trace a hook.':'The marked pair at far right also precedes an oval and high curl.'),true)+
 `<p>The spectral crops are rotated 90° clockwise and stretched separately for visibility, clipping 1% at each end. Compare the path of a stroke, not absolute darkness. No line has been drawn into the image. Select any picture for its original and pixel box.</p></section>`
}
function groups(){
 main.innerHTML=head('Visual dictionary  ·  32 locations','Group the marks','The first hook on f7r is the reference. These suggestions include all 23 previously flagged windows on folio 7, a second mark in one window, bare comparisons and six examples from folio 8.')+
 `<p>Use <b>Group</b> for forms you would search with that hook. Choose <b>Separate</b> or <b>Unsure</b> where needed. Select a choice again to clear it. Your decisions stay in this browser. Export them to share or keep a copy.</p>
 <div class="controls"><button id="export">Export decisions</button><span id="count" class="muted" aria-live="polite"></span></div>
 <div class="controls" id="filters"></div>`+guide('All pictures at the same scale')+
 `<div id="cards" class="grid catalog"></div><section><h2>How these were selected</h2><p>The earlier inventory’s first readers marked a hook, eye or compact spot above a low bar without a crossing upright in 3,050 of 27,542 windows across 168 scans. This is a list of places to check. A window can contain several forms or miss a faint one. The labels here come from a fresh look at the ink. Coordinates identify the centre of the low bar in the original Yale image.</p><p>Earlier readers agreed on a raised mark in the second f7v opening example but disagreed about closure. In the first f7r example one fresh reader saw a gap and another could not rule out a fine join.</p></section>`
 $('export').onclick=()=>download('voynich-groups',{reference:spots[0],choices:spots.filter(s=>votes[s.key]).map(s=>({...s,decision:votes[s.key]}))})
 catalog()
}
function catalog(){
 const labels=['All','Hook','Eye','Arch','Faint','Bare','Decided']
 $('filters').innerHTML=labels.map(t=>`<button aria-pressed="${filter===t}" class="${filter===t?'on':''}" data-filter="${t}">${t}</button>`).join('')
 const selected=spots.filter(s=>filter==='All'||s.shape===filter.toLowerCase()||(filter==='Decided'&&votes[s.key]))
 $('cards').innerHTML=selected.map(s=>spot(s,'',true)).join('')||'<p>No decisions yet. Choose All to begin.</p>'
 $('count').textContent=Object.keys(votes).length+' of 32 decided · '+selected.length+' shown'
}
function breaks(){
 main.innerHTML=head('Scan 159  ·  Folio 87r','Where does a word end?','One edition splits this run into three pieces. Another leaves it whole. Look at the two outlined sequences first. Each has a high bend, a low loop, two short slants and a sweeping return.')+
 guide('The first line · Compare the spaces before the curls')+
 fig('line','159 · f87r · line 1','The first starts about 11–13 pixels after the oval. The one near the plant follows a gap of about 23 pixels.',[[38.6,33,15.2,32],[77,30,13.4,31]])+
 `<p class="finding">Both readers found the repetition without seeing either edition. Neither picked a strong break before the first copy. I would index the whole run and keep the repeated ending searchable.</p>
 <section><h2>Try the same ending elsewhere</h2>`+
 grid(fig('fifteen','159 · f87r · line 15','The middle line has space on both sides of the curling sequence. It could also occur inside a longer group.',[[37,32,28,37]])+
 fig('late','186 · f104v · line 6','Compare the crossed low bar, short bend and oval on the middle row. Its overhead stroke turns back much sooner.',[[30,28,22,32]]),true)+
 `<p>Zandbergen–Landini line 5643 gives <code>ypcho.cpheo.saiin</code>. Takahashi line 3657 gives <code>ypchocpheosaiin</code>. Those dots are editorial spaces. The two larger surrounding gaps are about 55 and 41 pixels. The inner boundaries remain uncertain.</p></section>
 <section><h2>Another kind of loop</h2><p>Look at the upper left of the two tall uprights crossing the low bar. This question is separate from the small marks on folio 7.</p>`+
 grid(fig('five','159 · f87r · line 5','Two upper enclosures are visible.',[[33,24,17,46]])+
 fig('thirteen','159 · f87r · line 13','Only the right enclosure is clear. The left upright ends in a short point.',[[34,22,18,55]]),true)+
 `<p>The similar continuation makes this a useful pair to search together. It does not show whether the missing left enclosure changes the reading.</p></section>
 <section><h2>Other leads from the proposal</h2>`+
 grid(fig('nine','020 · f9v · line 1','The descending curl lies close to the next tall stem. A clean break before the curl is hard to defend.')+
 fig('sixteen','031 · f16r · line 10','After the oval the next low curve sits very close. There is no large space separating the proposed ending.')+
 fig('fifty','101 · f51r · line 13','The oval after the crossed bar comes close to the stacked loops. The editions differ about that gap.'))+
 `</section><section><h2>Does a long stroke require first position?</h2>`+
 grid(fig('top','160 · f87v · upper block','Compare the long span above the first line with the descending curl at the left of line five.')+
 fig('lower','160 · f87v · lower block','The tiny oval between two rows lies near the top of the lower uprights. Its membership is uncertain.')+
 fig('inside','161 · f88r · line 18','The long span is partway along the row. This is the next scan, not 160. It is still the first row of a block.'))+
 `<p>The long stroke need not come first. The evidence leaves open whether the start of a block matters.</p>`+fig('plain','161 · f88r · line 27','A low pair with short bends and a descending end also appears without a tall opening on the second row, toward the right.',[[57,42,29,18]])+'</section>'
}
function route(){
 const page=location.hash.slice(1)
 const routes=new Map(Object.entries({compare,more,light,groups,breaks}))
 const key=routes.has(page)?page:'compare'
 document.querySelectorAll('nav a').forEach(a=>a.hash==='#'+key?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current'))
 routes.get(key)()
 window.scrollTo(0,0)
}
main.addEventListener('change',e=>{if(e.target.id==='guide')main.classList.toggle('clean',!e.target.checked)})
main.addEventListener('click',e=>{
 const b=e.target.closest('button')
 if(!b)return
 const d=b.dataset
 if(d.image)openImage(d.image,b.querySelector('img').alt)
 if(d.side){place=d.side;light()}
 if(d.filter){filter=d.filter;catalog()}
 if(d.spot){
  if(votes[d.spot]===b.textContent)delete votes[d.spot];else votes[d.spot]=b.textContent
  catalog()
  try{localStorage.setItem(archive,JSON.stringify(votes))}catch{$('count').textContent='Storage unavailable. Export before closing.'}
 }
})
function zoom(n){scale=Math.max(1,Math.min(6,n));$('detail').style.width=100*scale+'%';$('minus').disabled=scale<=1;$('plus').disabled=scale>=6}
function openImage(name,label){
 const c=data.crops.find(r=>r.file===name+'.png'),s=data.sources.find(r=>r.file===c.original)
 $('detail').src=c.file;$('detail').alt=label;$('lensTitle').textContent=label
 $('meta').innerHTML=`Original box (${c.xyxy_exclusive}) · ${c.display} · <a target="_blank" rel="noopener" href="${s.original}">Original exposure</a> · <a download href="${c.file}">Save detail</a>`
 zoom(1);$('lens').showModal();$('view').scrollTo(0,0)
}
$('minus').onclick=()=>zoom(scale-1);$('plus').onclick=()=>zoom(scale+1);$('close').onclick=()=>$('lens').close()
window.addEventListener('hashchange',route);route()
