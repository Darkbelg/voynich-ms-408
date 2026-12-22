// Labels describe windows. Their initials are search keys, not a transcription.
const edgeNames={A:'Angle on a descent',O:'Low oval',D:'Round with falling tail',U:'Upward return',X:'Crossing or crossed eye',S:'Stacked loops',B:'Low bar over feet',C:'Bend, slant or tick',T:'Tall stroke at edge',Z:'Other visible shape','?':'Unclear edge'};
const pairNames={N:'No high pair',R:'Right projection',L:'Left projection',P:'Both projections',H:'Neither projects',T:'Pair with unclear top','?':'Pair uncertain'};
const cutNames={K:'Usable cut',F:'Stroke possibly clipped',J:'Possible combination',I:'Possible drawing','?':'Doubtful cut'};
const outlineByBox=new Map(outlineRows.map(t=>[t[0]+'/'+t[1],t]));
const outlinePeer=new Map();
for(const t of outlineRows){
 const parts=/^G(\d+)\.(\d+)$/.exec(t[1]);
 if(!parts)continue;
 const b=outlineByBox.get(t[0]+'/G'+parts[1]+'.'+(+parts[2]+1));
 if(b)outlinePeer.set(t,b);
}
function profileWords(code){
 return [edgeNames[code[0]],pairNames[code[1]],edgeNames[code[2]],cutNames[code[3]]].join(' · ');
}
function profileIssue(t){return t&&t[5][3]!=='K'?cutNames[t[5][3]]:''}
function profileAddress(code){return '#profiles/'+code.replaceAll('?','q')+'--/0/0'}
function profileNotes(t){
 if(!t)return '';
 const [n,k,sheet,item,a,v,b,w]=t;
 const label=(r,c)=>`<p>${href('outlines/readings/'+r+'.md','Reader '+r)} · ${profileWords(c)}</p>`;
 return `<div class="note"><b>Left edge · High pair · Right edge · Cut</b>
 ${label(a,v)}${w?label(b,w):''}
 ${href(profileAddress(v.slice(0,3)+'-'),'Compare these three features')} · ${href('outlines/sheets/'+sheet+'.jpg','Sheet '+sheet+', item '+item)}
 <p class="sub">Readers describe positions within a proposed cut. The middle may contain additional strokes.</p></div>`;
}
function outlineSearch(raw,scope,offset){
 const filters=[['Left edge',edgeNames],['High pair',pairNames],['Right edge',edgeNames],['Cut',cutNames],['Second reading',{both:'Two readings',exact:'Same four judgments',conflict:'Any difference',single:'One reading'}],['Next left edge',edgeNames]];
 const flags={both:'b',exact:'e',conflict:'c',single:'s'};
 const mask=/^[A-Zqbecs-]{6}$/.test(raw)?raw.replaceAll('q','?'):'---K--';
 const selected=outlineRows.filter(t=>{
  const [n,,,,,v,,w]=t;
  if(scope&&scope!==n)return false;
  for(let f=0;f<4;f++)if(mask[f]!=='-'&&v[f]!==mask[f])return false;
  if(mask[4]!=='-'&&!(mask[4]==='b'?w:mask[4]==='s'?!w:mask[4]==='e'?v===w:w&&v!==w))return false;
  return mask[5]==='-'||outlinePeer.get(t)?.[5][0]===mask[5];
 });
 const move=i=>'#profiles/'+mask.replaceAll('?','q')+'/'+scope+'/'+i;
 const start=offset>=0&&offset<selected.length?Math.floor(offset/12)*12:0;
 const choose=filters.map(([label,choices],i)=>`<label class="profile-select">${label}<select id="trait${i}"><option value="-">Any</option>${Object.entries(choices).map(([v,name])=>`<option value="${flags[v]||v}" ${mask[i]===(flags[v]||v)?'selected':''}>${name}</option>`).join('')}</select></label>`).join('');
 const tile=t=>{
  const [n,k,s,j,,v,,w]=t,p=pages[n-1],r=getBox(n,k),u=outlinePeer.get(t);
  return `<article class="paper"><div class="row"><a href="${page(n)}/${k}"><b>${h(name(n))} · ${k}</b></a>${href('outlines/sheets/'+s+'.jpg','Sheet '+s+' / '+j)}</div>
  <a href="${page(n)}/${k}">${picture(p,r,'crop')}${picture(p,r,'context')}</a>
  <p>${ledger[n][maps[n].indexOf(r)][3]?'<b>Possible repeated view · </b>':''}${profileWords(v)}</p>${w?`<p class="note">Second · ${profileWords(w)}</p>`:''}
  <div class="row sub">${href(profileAddress(v.slice(0,3)+'-'),'Same three features')}${u?href(page(n)+'/'+u[1],'Next on guide · '+edgeNames[u[5][0]]):''}</div></article>`;
 };
 const step=`<div class="row bar">${start?href(move(start-12),'← Previous'):''}<strong>${selected.length?(start+1)+'–'+Math.min(start+12,selected.length)+' of ':''}${selected.length.toLocaleString('en')} windows · ${new Set(selected.map(r=>r[0])).size} scans</strong>${start+12<selected.length?href(move(start+12),'Next →'):''}</div>`;
 root.innerHTML=`<h1>Find a shape across pages</h1>
 <p class="lead">Choose a left edge, a pair of tall strokes or a right edge. Change one feature at a time. Open the photograph to check how the ink continues.</p>
 <div class="row bar" id="traits">${choose}
 <label class="profile-select">Scan<select id="profileScan"><option value="0">All reviewed scans</option>${[...new Set(outlineRows.map(t=>t[0]))].map(n=>`<option value="${n}" ${n===scope?'selected':''}>${h(name(n))}</option>`).join('')}</select></label>
 ${href('#profiles/------/0/0','Clear all')} ${href('outlines/report.md','Evidence and limits')}</div>
 <p class="sub">Filters use the first reading. “Next” follows consecutive map numbers on one guide in increasing local x. It requires two reviewed windows. A common outline can hide different interiors or a different division.</p>
 ${step}<div class="two" id="profiles">${selected.slice(start,start+12).map(tile).join('')||'No recorded window has this combination.'}</div>${step}`;
 $('traits').onchange=()=>{location.hash='#profiles/'+filters.map((_,i)=>$('trait'+i).value).join('').replaceAll('?','q')+'/'+$('profileScan').value+'/0'};
}
const gapEntry='outlines-contact-contact';
function gapSquares(n){
 return gapsRead.map(([m,l,r,j,x,u,y,v],i)=>n===m&&v==='YY'?`<a href="${key(gapEntry,i)}" aria-label="Inspect stroke between ${l} and ${r}"><rect class="gapMarker" x="${x}" y="${y-32}" width="${u-x}" height="64"><title>Ink across both edges · inspect wider view</title></rect></a>`:'').join('');
}
function gapCaption(n,r){
 const links=[];
 gapsRead.forEach(([m,l,k,j,x,u,y,v],i)=>{
  if(n!==m||!(l===r.id||k===r.id))return;
  links.push(href(key(gapEntry,i),`${l} to ${k} · ${v==='YY'?'Ink across cut':v==='NN'?'Separate':v==='AA'?'Other crossing':'Undecided'}`));
 });
 return links.length?'<p>'+links.join(' / ')+'</p>':'';
}
function inkAcross(i){
 const [n,l,r,j,x,u,y,v]=gapsRead[i],p=pages[n-1];
 const tiles=[getBox(n,l),getBox(n,r)];
 const a=Math.min(x-145,tiles[0].b[0]-15),b=Math.max(u+145,tiles[1].b[2]+15);
 return `<aside class="note"><b>Inspect the original cuts</b>
 <svg class="context" viewBox="${a} ${y-96} ${b-a} 192">
 <image width="${p.w}" height="${p.h}" href="../08-concordance/${p.frame}"/>
 ${tiles.map(({b:[x0,y0,x1,y1]})=>`<rect class="outline" stroke="#085e53" fill="none" stroke-width="1.6" x="${x0}" y="${y0}" width="${x1-x0}" height="${y1-y0}"/>`).join('')}
 ${[x,u].map(k=>`<path class="outline" d="M${k} ${y-48}v16 M${k} ${y+48}v-16" stroke="#b12514" stroke-width="2"/>`).join('')}</svg>
 ${href(page(n)+'/'+l,l)} · ${href(page(n)+'/'+r,r)} · ${href('outlines/contact/p'+Math.ceil(j/10)+'.png','Reader sheet · '+j)}
 <p>Red ticks mark the interval. Use Outline to hide both guides. A single stroke can reach back into an opening without joining the neighbouring ink.</p></aside>`;
}
const predictionByBox=new Map();
for(const [n,k,q,...details]of edgeScores){
 predictionByBox.set(n+'/'+k,[n,k,q,...details]);
 predictionByBox.set(n+'/'+q,[n,k,q,...details]);
}
function profilePrediction(n,id){
 const record=predictionByBox.get(n+'/'+id);
 if(!record)return '';
 const [,a,b,g,...tests]=record;
 const titles=['Right edge within '+a,'Left edge within '+a,'Left edge of '+b,'Right edge of '+a];
 const block=(s,i)=>{
  const choices=i<2?['Layout','Other edge','High pair','Both features']:['Layout','Layout and gap','Facing edge','Three features'];
  return `<details><summary>${titles[i]} · ${edgeNames[s[0]]}</summary>
  ${choices.map((t,j)=>`<p>${t} → ${edgeNames[s[j+1]]} · ${s[j+1]===s[0]?'Hit':'Miss'}</p>`).join('')}</details>`;
 };
 return `<aside class="note" id="forecasts"><h3>Predict an edge</h3>
 ${href(page(n)+'/'+a,a)} · ${g} px on guide · ${href(page(n)+'/'+b,b)}
 <p>Each heading gives the first reader’s observation. Open it to see the guesses from other scans.</p>
 ${tests.map(block).join('')}${href('outlines/report.md','Results and limits')}</aside>`;
}
