function comparePool(){
 const examples=[
  ['oval',0,'Above the wheel · second',1524,1541,547,'The extra oval lies just to the right of a low bend. A high link between the two tall strokes is uncertain.'],
  ['oval',1,'Above the wheel · third',1797,1816,548,'The oval is still visible. The upper lobe beyond it is faint on the right.'],
  ['oval',2,'On the rim · over a crown',2140,2169,848,'The same ending, but there is an attached angle before the first oval.'],
  ['oval',5,'On the rim · under the third figure',1817,1832,733,'The open bend reaches the stack without a second oval.'],
  ['carry',1,'Above the pool · second space',793,805,437,'The upright at the left has a narrow tip. The bend leads straight to the stack.'],
  ['carry',0,'Above the pool · fourth space',1346,1358,453,'The two large tops resemble those in the curved line. There is no separate oval here either.'],
  ['carry',2,'Below the pool · row one',829,843,900,'The upper loops meet the green rim. The low bend touches the lower loop.'],
  ['carry',3,'Below the pool · row two',1380,1397,988,'The shorter arrangement occurs in ordinary writing as well.']
 ];
 root.innerHTML=`<h1>Is there room for another oval?</h1>
 <p class="lead">Compare the space after the open bend. The red marks locate the extra oval or the junction to inspect. Select a detail to see adjacent rows and the illustration.</p>
 <div class="row bar"><label><input id="out" type="checkbox" checked> Show marks</label>
 ${href('outlines/pool/report.md','Reading and alternatives')}${href(key('meaning-ME01'),'Other pool on f75v')}${href(page(134),'Wheel')}${href(page(153),'Pool')}</div>
 <div id="wheelPool" class="two">${examples.map(([k,j,label,x,u,y,note])=>{
  const id='outlines-pool-'+k,r=sites[id][j],p=pages[r.scan-1],b=r.b;
  return `<article class="paper"><h3>${label}</h3>
   <a href="${key(id,j)}"><svg viewBox="${b[0]-6} ${b[1]-5} ${b[2]-b[0]+12} ${b[3]-b[1]+10}" aria-label="${label}"><image width="${p.w}" height="${p.h}" href="../08-concordance/${p.frame}" />
   <path class="outline" stroke="#af3120" stroke-width="1" fill="none" d="M${x} ${y-15}h${u-x} M${x} ${y+15}h${u-x}"/></svg></a>
   <p>${note}</p><small>${h(fol(r.scan))} · x${x}–${u} near y${y} · ${href(key(id,j),'Inspect the ink')}</small></article>`;
 }).join('')}</div>
 <p>These are related shapes. The upper figures, the curved writing and the pool boundary do not establish what the writing means. See the ${href('meaning/report.md','earlier study')} for the other pool.</p>`;
 $('out').onchange=()=>root.classList.toggle('off',!$('out').checked);
}
