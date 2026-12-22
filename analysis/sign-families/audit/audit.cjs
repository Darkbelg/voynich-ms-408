'use strict';
// Run with Node 22 from any directory. Reads the published offline visual book and visual index.
const fs=require('node:fs'), path=require('node:path'), vm=require('node:vm');
const assert=require('node:assert/strict'), crypto=require('node:crypto');
const root=path.resolve(__dirname,'../../..');
const sourceHash=crypto.createHash('sha256');
function read(name) {
  const s=fs.readFileSync(path.join(root,name),'utf8');
  sourceHash.update(name+'\0'+s+'\0');
  return s;
}
const viewer=name=>read('analysis/parallel/'+name);
const visual=name=>read('analysis/dictionary/10-review/visual/'+name);
const json=name=>JSON.parse(visual(name+'.json'));
const batches=json('batches'), overlaps=json('overlaps'), totals=json('totals');
const targets=['◇▲■◆●★✚','◇▲△◆●★✚'];
const pad=n=>String(n).padStart(3,'0');
const src=viewer('viewer.js');
function extract(a,b) {
  const i=src.indexOf(a), j=src.indexOf(b,i);
  assert(i>=0 && j>i);
  return src.slice(i,j);
}
// Run the viewer projection itself, including all local amendments and split parts.
const ctx=vm.createContext({receive:(scan,rows)=>{ctx.rows=rows;ctx.scan=scan;}});
const run=s=>vm.runInContext(s,ctx);
run(viewer('book.js')+'\n'+viewer('parts.js')+'\n'+viewer('lines/map.js')+'\n'+
    'let page;const clamp=(x,l,h)=>Math.max(l,Math.min(x,h));function mode(){return "parts"};'+
    extract('const partNames','function matchesMark')+extract('function expand13','async function rowsFor')+
    extract('function positions','function raster')+viewer('lines/layout.js'));
const pages=run('book.pages');
assert.equal(pages.length,totals.indexed);
const first=new Map(), firstRuns=new Map();
for(const name of json('index').lines) {
  const {scan,line,forms}=JSON.parse(visual(name));
  for (const [id] of forms) first.set(id,{scan:+scan,segment:line});
}
for(const [id,a,b,left,right] of json('words')) {
  const entry=first.get(a);
  assert.equal(first.get(b).segment,entry.segment);
  firstRuns.set(id,{id,...entry,left,right,held:false,ref:'words.json#L'+(id+1)});
}
function metadata(scan) {
  const batch=batches[scan];
  const map=new Map(), strips=new Map();
  function add(w) {
    if(!strips.has(w.segment)) strips.set(w.segment,[]);
    const strip=strips.get(w.segment);
    assert(!map.has(w.id));
    w.ix=strip.length+1;
    strip.push(w);
    map.set(w.id,w);
  }
  for(const w of firstRuns.values()) if(w.scan===scan) add(w);
  const initial=[...strips.keys()].sort((a,b)=>a-b);
  if(batch.segments.length) {
    let segment, ix=0, left;
    const filename='readings/'+pad(scan)+'.txt';
    for(const [index,line] of visual(filename).split('\n').entries()) {
      const [tag,group]=line.split('|')[0].trim().split(/\s+/);
      if(!tag || ['parts','near','!'].includes(tag)) continue;
      if(tag==='@') {segment=+group; ix=0; left='start'; continue;}
      const right=tag.split('~')[0];
      assert(/^(clear|possible|end)\^?$/.test(right));
      add({id:scan*100000+segment*100+(++ix),scan,segment,left,right,held:group==='?',ref:filename+'#L'+(index+1)});
      left=right;
    }
  }
  const segments=[...initial,...batch.segments];
  assert.equal(segments.length,batch.rows.length);
  assert.equal(segments.length,strips.size);
  const lines=new Map();
  segments.forEach((s,i)=>{
    const row=batch.rows[i], key=row===null?'S'+s:'R'+row;
    if(!lines.has(key)) lines.set(key,[]);
    const slice=strips.get(s);
    assert(slice?.at(-1).right==='end');
    for(const w of slice) {w.row=row;w.marks=[];lines.get(key).push(w);}
  });
  for(const [a,b,gaps] of batch.rings||[]) {
    for(let s=a;s<=b;s++) {
      const gap={c:'clear',p:'possible'}[gaps[s-a]];
      assert(gap);
      strips.get(s).at(-1).right=strips.get(s===b?a:s+1)[0].left=gap;
      for(const w of strips.get(s)) w.circle=true;
    }
  }
  return {lines,map};
}
const uniq=a=>[...new Set(a)];
const ids=marks=>marks.map(m=>String(m.id)+(m.part?'.'+m.part:'')).join(' ');
const tokens=marks=>marks.map(m=>m.token).join('');
const box=marks=>[Math.min(...marks.map(m=>m.l)),Math.min(...marks.map(m=>m.t)),
                  Math.max(...marks.map(m=>m.r)),Math.max(...marks.map(m=>m.b))];
const intersects=([l,t,r,b],[x,y,u,v])=>l<u && x<r && t<v && y<b;
const results=new Map(), display=new Map();
const spelled=marks=>marks.map(m=>m.tentative?'['+m.token+']':m.token).join('');
function inspect(marks,loop,order,pg,meta) {
  if(marks.length<7) return;
  const extended=loop?marks.concat(marks.slice(0,6)):marks;
  const s=tokens(extended);
  assert.equal(s.length,extended.length);
  for(const target of targets) {
    for(let i=s.indexOf(target);i>=0;i=s.indexOf(target,i+1)) {
      const ms=extended.slice(i,i+7), key=pg.scan+' '+ids(ms);
      if(results.has(key)) {results.get(key).orders.push(order); continue;}
      const words=uniq(ms.map(m=>meta.map.get(m.word)));
      const a=words[0], b=words.at(-1), segments=uniq(words.map(w=>w.segment));
      const firstIndex=a.marks.indexOf(ms[0]), lastIndex=b.marks.indexOf(ms.at(-1));
      const lead=tokens(a.marks.slice(0,firstIndex)), tail=tokens(b.marks.slice(lastIndex+1));
      const area=box(ms);
      const edges=words.slice(0,-1).map((w,j)=>w.segment===words[j+1].segment?
        w.right:'segment/'+w.right+'/'+words[j+1].left);
      const alt=words.filter(w=>overlaps[w.id]).map(w=>w.id+'->'+overlaps[w.id][0]);
      const incoming=Object.entries(overlaps).filter(([, [n,rect]])=>pg.scan===n && intersects(rect,area)).map(([id])=>id);
      const rec={
        target,scan:pg.scan,folio:pg.label,row:a.row??'',segments:segments.join(' '),
        runs:words.map(w=>w.id).join(' '),kind:segments.length>1?'split segments':words.length>1?'split runs':lead||tail?'embedded':'whole',
        lead,tail,left:a.left,right:b.right,internal:edges.join(' '),
        tentative:ids(ms.filter(m=>m.tentative)),held_runs:words.filter(w=>w.held).map(w=>w.id).join(' '),
        area:area.join(','),ink:ids(ms),aliases:ms.flatMap(m=>m.aliases||[]).join(' '),
        recorded:words.map(w=>spelled(w.marks)).join(' '),
        direction:uniq(ms.map(m=>Math.round(m.angle*180/Math.PI))).join(' '),
        orders:[order],wrap:+(i+7>marks.length),other_scan:alt.join(' '),incoming:incoming.join(' '),
        source:pg.source,yale:pg.yale,boundaries:words.map(w=>w.ref).join(' ')
      };
      results.set(key,rec);
    }
  }
}
let rawCount=0,count=0,runCount=0,held=0,doubt=0,displayRuns=0,level=0,levelCount=0,rows=0,segments=0;
const seen=new Set(),alias=new Set();
for(const pg of pages) {
  const n=pg.scan;
  const meta=metadata(n);
  run(viewer('data/'+pad(n)+'.js'));
  assert.equal(n,ctx.scan);
  rawCount+=ctx.rows.length;
  for(const [ink,word] of ctx.rows) {
    assert(meta.map.has(word),'Missing word '+word);
    assert(!seen.has(ink)); seen.add(ink);
  }
  const marks=run('page=book.pages[scan-1];positions(rows)');
  ctx.marks=marks;
  const aligned=run('straightRows(scan,marks)');
  for(const m of marks) {
    if(m.aliases) for(const id of m.aliases) alias.add(id);
    if(m.separate) continue;  // the viewer leaves ordinary ink here without a symbol
    assert(m.word && m.token.length===1);
    meta.map.get(m.word).marks.push(m); count++;
    if(m.level) levelCount++;
  }
  runCount+=meta.map.size;
  for(const w of meta.map.values()) {
    held+=+w.held;
    doubt+=+(w.right.startsWith('possible'));
    if(w.marks.length) displayRuns++;
    if(w.ix===1) segments++;
    inspect(w.marks,false,'run',pg,meta);
    display.set(String(w.id),spelled(w.marks));
    if(w.marks[0]?.angle) {
      const {angle}=w.marks[0], axis=m=>m.x*Math.cos(angle)+m.y*Math.sin(angle);
      inspect([...w.marks].sort((a,b)=>axis(a)-axis(b)),false,'turned',pg,meta);
    }
  }
  for(const [key,line] of meta.lines) {
    if(key.startsWith('R')) rows++;
    assert(line.every(w=>!!w.circle===!!line[0].circle));
    const ms=line.flatMap(w=>w.marks);
    inspect(ms,line[0].circle,'index',pg,meta);
    // Compare local display order. Deliberately keep the number and feature tokens.
    if(!line[0].circle && ms.every(m=>!m.angle)) {
      inspect([...ms].sort((a,b)=>a.x-b.x),false,'x',pg,meta);
    }
  }
  for(const line of aligned) {
    level++;
    inspect([...line.members],false,'aligned',pg,meta);
    inspect([...line.members].sort((a,b)=>a.level.x-b.level.x),false,'aligned-x',pg,meta);
  }
}
const outside=viewer('outside.csv').trim().split('\n').length-1;
assert.equal(rawCount+outside,totals.locations);
assert.equal(runCount,totals.words+totals.uncertain_runs);
assert.equal(held,totals.uncertain_runs);
assert.equal(doubt,totals.doubtful_breaks);
assert.equal(rows,totals.full_lines);
assert.equal(segments,totals.linked_segments);
const list=[...results.values()].sort((a,b)=>a.scan-b.scan||a.row-b.row||parseInt(a.area)-parseInt(b.area));
for(const w of list) {
  w.selection=w.orders.includes('index')?'index':'position only';
  assert(fs.existsSync(path.join(root,w.source)));
  if(w.incoming) for (const id of w.incoming.split(' ')) {
    assert(display.has(id));
    assert(!targets.some(t=>display.get(id).includes(t)));
  }
}
const tsv=[Object.keys(list[0]),...list.map(row=>Object.values(row))].map(fields=>fields.join('\t')).join('\n')+'\n';
fs.writeFileSync(path.join(__dirname,'matches.tsv'),tsv);
console.log({rawCount,outside,runCount,displayRuns,held,doubt,rows,segments,level,levelCount,count,aliases:alias.size,inputs:sourceHash.digest('hex')});
for (const target of targets) {
  const found=list.filter(r=>r.target===target), indexed=found.filter(r=>r.selection==='index');
  const whole=indexed.filter(r=>r.kind==='whole');
  console.log(target,{indexed:indexed.length,whole:whole.length,scans:uniq(whole.map(w=>w.scan)).length,
    possibleSides:[0,1,2].map(n=>whole.filter(w=>[w.left,w.right].filter(s=>s.startsWith('possible')).length===n).length),
    embedded:indexed.filter(r=>r.kind==='embedded').length,split:indexed.filter(r=>r.kind.startsWith('split')).length,
    tentative:indexed.filter(r=>r.tentative).length,positionOnly:found.length-indexed.length});
}
