function bendReading(i){
 const t=bends[i],x=+t.x,y=+t.y;
 const vote=j=>href('bends/'+j+Math.ceil(t[j]/32)+'.png',j.toUpperCase()+' · '+t[j])+' · '+h(t[j+'count'])+' · '+h(t[j+'note']);
 return `<aside class="note" id="bends"><h3>What comes after the two shafts?</h3>
 ${picture(pages[t.scan-1],{b:[x-3,y-80,x+154,y+39]},'crop')}
 <p>${vote('a')}<br>${vote('b')}</p>
 <p>Shared count · <b>${h(t.count)}</b>. Count open bends only. B means a bar over two feet. 3 means at least three. ? leaves the count open.</p>
 <p class="sub">Readers saw only the right side from x${x-3} through x${x+153}. The viewer includes a little extra ink around the edges. ${href('bends/report.md','Compare the forecasts')} · ${href(key('turns-arc',1),'Where this idea came from')}</p></aside>`;
}
function fourStarts(){
 const p=pages[184],rows=bends.slice(7,11);
 root.innerHTML=`<div class="row bar"><span class="tag">Scan 185 · f104r</span>${href(page(185),'Open page map')}${href('bends/185.png','Read adjacent rows')}${href('bends/report.md','Full test')}</div>
 <h1>Four similar starts, four different continuations</h1>
 <p class="lead">Fifth row from the bottom. Find the angle on a descending stroke, a low oval and two high shafts. Try to predict the low bends that follow. The order here is geometric.</p>
 <div class="row bar"><button id="uncover">Show the continuations</button><label><input id="frame" type="checkbox" checked> Mark the four places</label></div>
 <div class="sheet wide passage"><svg viewBox="267 2680 1340 348"><image width="${p.w}" height="${p.h}" href="../08-concordance/${p.frame}"/>
 ${rows.map(t=>`<rect class="outline" x="${+t.x-83}" y="${+t.y-65}" width="112" height="96" fill="none" stroke="#ad3419" stroke-width="2"/><rect class="cover" x="${+t.x+28}" y="${+t.y-29}" width="108" height="69" fill="#d4d8d1"/>`).join('')}</svg></div>
 <div id="answer" hidden><div class="grid bar">${rows.map((t,i)=>`<a class="card" href="${key('loss-hidden-mask',i+7)}"><div class="tag">x${t.x} · ${['Two bends','One bend','No bend','No bend'][i]}</div>${picture(p,{b:[+t.x-86,+t.y-69,+t.x+118,+t.y+45]},'crop')}<p>${h(t.bnote)}</p><small>See both readings →</small></a>`).join('')}</div>
 <p>The last two differ. One has a rounded head with a falling tail against the pair. The other has a crossing and a fine stroke descending from it. The spacing and top loops also vary.</p>
 <p>Across six scans, two bends occurred in 7 of 35 clear cases with a drop and 12 of 56 without one. A drop helps predict the little oval to its right. It gives little help farther along. ${href('#walk','Return to the hole on f115v')}</p></div>
 <p class="sub">This demonstration uses approximate covers on a known passage. The scoring sheets used independent crops. No reading direction or word boundary is implied.</p>${source(p)}`;
 $('frame').onchange=()=>root.classList.toggle('off',!$('frame').checked);
 $('uncover').onclick=()=>{
  const reveal=$('answer').hidden;
  $('answer').hidden=!reveal;
  root.querySelectorAll('.cover').forEach(r=>r.style.display=reveal?'none':'');
  $('uncover').textContent=reveal?'Cover the continuations':'Show the continuations';
 };
}
