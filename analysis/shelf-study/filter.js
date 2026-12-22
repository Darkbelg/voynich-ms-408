'use strict';
const byId=id=>document.getElementById(id);
function queryRows(rows,term,mode) {
 const words=term.toLocaleLowerCase().trim().split(/\s+/).filter(Boolean);
 return rows.filter(([href,name,scale,description])=>
   (!mode || mode===scale) && words.every(w=>(name+' '+description).toLocaleLowerCase().includes(w)));
}
function render(){
 const out=byId('hits'), term=byId('keyword').value, mode=byId('scope').value;
 out.replaceChildren();
 if(!term.trim()&&!mode){byId('result').textContent='';return;}
 const matches=queryRows(indexRows,term,mode);
 byId('result').textContent=matches.length.toLocaleString()+' records';
 for(const [href,name,scale,desc] of matches){
  const a=document.createElement('a'),s=document.createElement('small');
  a.href=href;a.textContent=name+' · '+scale;s.textContent=desc.slice(0,170)+(desc.length>170?'…':'');
  a.append(s);out.append(a);
 }
}
byId('keyword').addEventListener('input',render);
byId('scope').addEventListener('change',render);
render();
