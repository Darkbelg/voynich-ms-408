const fs=require('fs'),cp=require('child_process')
process.chdir(__dirname)
const original='../../../images/130_71v_and_72r_1006203.tif'
const v=(...args)=>cp.execFileSync('vips',args.map(String),{env:{...process.env,VIPS_CONCURRENCY:'2'}})
const dir=fs.mkdtempSync('prep-'),at=name=>dir+'/'+name
const slots=fs.readFileSync('../zodiac130/spaces.tsv','utf8').trim().split('\n').slice(1).map(s=>s.split('\t'))
const ink=cp.execFileSync('node',['../display.cjs','130'],{encoding:'utf8'}).trim().split('\n').map(s=>s.split('\t').slice(7,11).map(Number))
const svg=(w,h,items)=>'<svg xmlns="http://www.w3.org/2000/svg" width="'+w+'" height="'+h+'">'+items+'</svg>'
fs.writeFileSync(at('mask.svg'),svg(8865,3018,ink.map(([a,b,c,d])=>'<rect x="'+(a-3)+'" y="'+(b-3)+'" width="'+(c-a+6)+'" height="'+(d-b+6)+'" fill="#e1dfd7"/>').join('')))
v('composite2',original,at('mask.svg'),at('screened.v'),'over')
let seed=13019
for(let i=slots.length-1;i>0;i--){seed=seed*16807%2147483647;let j=seed%(i+1);[slots[i],slots[j]]=[slots[j],slots[i]]}
const centre=[[1455,1420],[3230,1390],[5135,1410],[7000,1450]]
const key=['id\tpanel\tband\thead\tx\ty\tangle']
for(let page=0;page<6;page++){
 let cards=[]
 for(let j=0;j<15;j++){
  const id=15*page+j+1, [p,ring,h,sx,sy]=slots[id-1], x=+sx,y=+sy
  const [a,b]=centre[p-1],t=Math.atan2(x-a,b-y),u=Math.round(x-66*Math.sin(t)),w=Math.round(y+66*Math.cos(t))
  key.push([id,p,ring,h,x,y,t*180/Math.PI].join('\t'))
  v('crop',at('screened.v'),at('raw.v'),u-200,w-200,400,400)
  v('rotate',at('raw.v'),at('pose.v'),(-t*180/Math.PI+360)%360)
  v('smartcrop',at('pose.v'),at('body.v'),174,256,'--interesting','centre')
  fs.writeFileSync(at('id.svg'),svg(174,256,'<rect x="0" y="0" width="31" height="23" fill="#13303a"/><text x="4" y="18" font-family="DejaVu Sans" font-weight="bold" font-size="17" fill="white">'+String(id).padStart(2,'0')+'</text>'))
  let f=at('p'+id+'.v');v('composite2',at('body.v'),at('id.svg'),f,'over');cards.push(f)
 }
 v('arrayjoin',cards.join(' '),at('full.v'),'--across',5,'--shim',6)
 v('flatten',at('full.v'),'sheet'+(page+1)+'.jpg[Q=95]','--background','245')
 console.log(page+1)
}
fs.writeFileSync('key.tsv',key.join('\n')+'\n')
for(const f of fs.readdirSync(dir))fs.unlinkSync(at(f))
fs.rmdirSync(dir)
