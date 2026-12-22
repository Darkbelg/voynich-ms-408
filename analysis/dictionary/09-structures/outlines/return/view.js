function splitReading(i){
 const r=splitViews[i-1],n=+r.scan,p=pages[n-1],x=+r.x,y=+r.y;
 const side=(s,label,yes,no)=>{
  const a=+r[s],j=Math.ceil(a/42),v=s==='left'?r.arm:r.return;
  const decision=q=>q==='Y'?yes:q==='N'?no:'Unclear';
  const tile=s==='left'?[x-85,y-24,x-4,y+67]:[x+4,y-24,x+86,y+67];
  return `<article class="paper"><h2>${label} · ${decision(v)}</h2>
  <svg class="crop" viewBox="${tile[0]} ${tile[1]} ${tile[2]-tile[0]} 91"><image width="${p.w}" height="${p.h}" href="../08-concordance/${p.frame}" /></svg>
  ${[1,2].map(k=>`<p>Reader ${k} · ${decision(r[s+k])} · ${h(r[s+k+'_note'])}</p>`).join('')}
  ${href('outlines/return/'+s+j+'.png','Exact view on sheet '+j+' · item '+a)}</article>`;
 };
 const step=(j,t)=>j>0&&j<=splitViews.length?href('#return/'+j,t):'';
 const others=splitViews.filter(q=>q.scan===r.scan&&q.row===r.row);
 const jump=type=>splitViews.find(q=>q.result===type&&+q.site>i)||splitViews.find(q=>q.result===type);
 root.innerHTML=`<h1>Can the left side predict the right?</h1>
 <p class="lead">If a middle arm reaches out on the left, expect a short return on the right. Otherwise expect a full upright. The test hides the central shaft and asks different readers about each side.</p>
 <div class="row bar">${step(i-1,'← Previous')}<b>${i} / ${splitViews.length} · ${h(name(n))} · row ${r.row}</b>${step(i+1,'Next →')}${['hit','miss','abstain'].map(t=>jump(t)?step(+jump(t).site,'Next '+t):'').join(' ')}${href('outlines/return/report.md','Results')}</div>
 <div class="two" id="halves">${side('left','Arm','Present','Absent')}${side('right','Right shaft','Turns back','Reaches low ink')}</div>
 <div class="row bar"><strong>${({hit:'Predicted correctly',miss:'Failed prediction',abstain:'Undecided'})[r.result]}</strong>
 <label><input id="out" type="checkbox" checked> Outline</label>${href(key('outlines-return',i-1),'Compare all forms')}${href(page(n)+'/site/outlines-return/'+(i-1),'Locate on page')}${href('outlines/return/l'+r.locator+'.md','Row limits')}</div>
 <div class="paper">${picture(p,{b:[x-85,y-24,x+86,y+67]},'context')}
 <p>Upper link near (${x}, ${y}) · ${h(r.note)} · Selected forms on this row in geometric order ${others.map(q=>step(+q.site,'x'+q.x)).join(' · ')}</p>
 ${source(p)}</div>`;
 $('out').onchange=()=>root.classList.toggle('off',!$('out').checked);
}
