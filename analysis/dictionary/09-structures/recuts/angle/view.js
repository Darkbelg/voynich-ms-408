'use strict';
const shaftAt=new Map();
for(const r of shaftCases)for(const k of [r.first,r.second])shaftAt.set(r.scan+'/'+k,r.id);
function shaftLink(n,k){
 const i=shaftAt.get(n+'/'+k);
 return i?'<p>'+href('#shafts/'+i,'Try the masked continuation')+'</p>':'';
}
function shaftImage(r,side){
 const j=+r[side]-1,sheet=Math.floor(j/20)+1,x=26+462*Math.floor(j%20/10),y=j%10*175+4;
 const path='recuts/angle/'+side+'/';
 return `<svg role="img" aria-label="Masked ${side} half" viewBox="${x} ${y} 432 163"><image width="924" height="1750" href="${path+sheet}.jpg"/></svg>
 <small>${href(path+sheet+'.jpg','Sheet '+sheet+' · item '+(j%20+1))} · ${href(path+'read.md','Reader guide')}</small>`;
}
function shafts(r){
 const n=+r.scan,i=r.id,p=pages[n-1];
 const goto=j=>href('#shafts/'+j,j>i?'Next →':'← Previous');
 const labels={T:'Joined tall pair',X:'Narrow crossed loop',O:'Other continuation',N:'No clear angle and round','?':'Uncertain','-':'Disagreement'};
 root.innerHTML=`<div class="row bar">${href('#cuts/0/judged/0','Whole and divided views')}${href('recuts/report.md','What worked')}${href('recuts/angle/scores.csv','All judgments')}${i>1?goto(i-1):''} <span>Opening ${i} / ${shaftCases.length}</span> ${i<shaftCases.length?goto(i+1):''}</div>
 <h1>What comes after the angle and ring?</h1>
 <p>Look at the row through the middle. If you expect a pair of tall strokes joined high after the hidden angle and ring, choose “Pair”. A single loop or a low curve counts as “Other”. Some views may lack the angle or be unclear.</p>
 <div class="two"><section class="paper">${shaftImage(r,'left')}</section><section class="paper" id="reveal"><div class="row bar"><button>Pair</button><button>Other</button><button>Unsure</button></div></section></div>
 <div id="answer"></div>`;
 $('reveal').onclick=e=>{
  if(e.target.tagName!=='BUTTON')return;
  const choice=e.target.textContent;
  $('reveal').innerHTML=shaftImage(r,'right');
  $('reveal').onclick=null;
  const left={Y:'Present',N:'Absent','-':'Disagreement','?':'Uncertain'};
  $('answer').innerHTML=`<p class="note">You chose ${choice}. Readers on the right · <strong>${labels[r.next]}</strong> (${r.ra}, ${r.rb}). Pair on the left · ${left[r.pair]} (${r.la}, ${r.lb}). ${r.copy===''?'Omitted from comparison.':r.copy?'Copying the previous height works here.':'Copying the previous height fails here.'}</p>
   <div class="row">${href(page(n)+'/'+r.first,name(n)+' · '+r.first)}${href(page(n)+'/'+r.second,r.second)}${i<shaftCases.length?goto(i+1):''}</div>
   ${picture(p,getBox(n,r.second),'context')}${source(p)}`;
 };
}

function fiveRuns(){
 const ss=sites['recuts-chain'];
 const span=(s,i)=>{
  const [x,y,a,b]=s.b;
  return `<a href="#entry/recuts-chain/${i}"><rect class="box" x="${x-375}" y="${y-2130}" width="${a-x}" height="${b-y}"><title>${h(s.visible)}</title></rect></a>`;
 };
 root.innerHTML=`<div class="row bar">${href('#entry/recuts-chain/0','Five stretches')}${href('#entry/pools-02/0','Earlier pair')}${href('#entry/trials-early-loops/17','Earlier fourth reading')}${href('#map/135/G70.1','Page map')}${href('recuts/report.md','Results')}</div>
 <h1>Five variations by the pool</h1>
 <p class="lead">Follow the long line beside the green edge on f75r. Look between the paired shafts and the two stacked loops. The first two stretches have two small bends. The next two appear to have one. Two return in the fifth.</p>
 <p>Click a frame to inspect the strokes and neighbours. <label><input id="frameFive" type="checkbox" checked> Frames</label></p>
 <div class="paper" id="five"><svg viewBox="0 440 1410 327"><image href="recuts/angle/page2.png" width="1675" height="930"/>${ss.slice(0,5).map(span).join('')}</svg>
 <div class="grid">${ss.slice(0,5).map((s,i)=>card('recuts-chain',i)).join('')}</div></div>
 <div class="two bar"><section class="paper"><h2>Above the line</h2>${href('#shafts/349','Where the tall pair fails')}${picture(pages[134],getBox(135,'G65.2'))}
 <p>After the low ring there is a narrow loop and oblique descending line. No pair intervenes. Compare ${href('#shafts/162','a success two rows below')}.</p></section>
 <section class="paper"><h2>Another page</h2>${href('#shafts/372','A different high construction')}${picture(pages[137],getBox(138,'G2.7'))}
 <p>The upper row near the hands on f76v has a short high return. Compare ${href('#shafts/137','the next row')} where two long shafts reach the low writing.</p></section></div>
 ${href('recuts/angle/page2.png','Entire pool passage') } · ${href('recuts/angle/page1.png','Entire upper passage on f76v')} · ${href('recuts/angle/chain-a.md','Reader A')} · ${href('recuts/angle/chain-b.md','Reader B')}`;
 $('frameFive').onchange=()=>root.classList.toggle('off',!$('frameFive').checked);
}
