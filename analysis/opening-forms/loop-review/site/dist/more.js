const studyKey='ms408-three-comparisons-v1'
let studyChoices={}
try{studyChoices=JSON.parse(localStorage.getItem(studyKey)||'{}')||{}}catch{}
const studies=[
 {key:'f87r-top',title:'Does the upper left loop matter?',
 left:['five','159 · f87r · line 5','Two enclosed tops.',[[33,24,17,46]]],
 right:['thirteen','159 · f87r · line 13','Only the right loop is clear.',[[34,22,18,55]]],
 prompt:'Would you look up these two tall forms together?',
 finding:'I would search them together and keep the left loop recorded. Both pairs cross a low bar. Two small bends and a descending curl follow each. The writing just before them differs, so the pair still leaves room for two readings.',
 row:['tops-row','Line 5 · Four pairs across one row','The two outer pairs have two upper loops. The two inner pairs have one clear loop each. All four cross low bars.',[[23,42,7.8,22],[43.5,40,7,22],[53.5,41,7,22],[66.5,37,8.5,23]]],
 extra:['tops-lower','Line 13 · Look farther right','The right-hand example has two upper loops but no clear bar through the feet. This lets us test the low crossing independently of the upper loops.',[[26,44,7.5,26],[73,47,7,23]]]},
 {key:'f104r-stems',title:'Where does the right stroke go?',
 left:['turn-left','185 · f104r · first row near x959','The right stroke turns left well above the low writing.',[[23,18,34,52]]],
 right:['two-legs','185 · f104r · first row near x1831','Both uprights reach the line.',[[32,22,26,43]]],
 prompt:'Would you look up these two paths together?',
 finding:'I would keep these apart in a precise search. The tops are similar, but the leftward arm and the shorter right stroke recur together. That helps us follow a faint stroke without deciding how many letters it represents.',
 row:['shafts-row','The first row beside the red star','Compare the returns above the low writing with the two long legs toward the right. The third return is faint.',[[5.4,15,4.7,23],[34.6,15,4.7,20],[43.8,13,7.5,18],[56.7,9,5.3,20],[79.5,8,4,16]]]},
 {key:'f75r-bends',title:'One low bend or two?',
 left:['two-bends','135 · f75r · first repeat','Two open curves between the tall pair and the stacked loops.',[[45,27,19,25]]],
 right:['one-bend','135 · f75r · third repeat','One clear curve meeting the stacked loops.',[[48,34,11,24]]],
 prompt:'Would you look up the short and long versions together?',
 finding:'I would search for both counts and keep them distinct in the record. The longer form returns near the illustration. That weakens the idea that the writer simply ran out of room. The ink does not settle whether a bend was omitted or two strokes ran together.',
 row:['bends-row','Five repeats near the green edge','My best count is 2, 2, 1, 1, 2. The second is crowded and the third runs into the stack. The fourth also begins with a rounder head.',[[12.7,45,3.8,9],[28.8,47,3.5,9],[44.5,51,2,9],[59.4,50,2,9],[72.7,48,3.3,9]]]}
]
function more(){
 main.innerHTML=head('Three comparisons · Ordinary light','Which forms belong together?','Start with the tall pair on f87r. Compare the ink on either side of the outlined strokes. You can mark a choice before opening the reading, or just look through the examples.')+
 guide('Select any image for a closer look')+
 studies.map((s,i)=>`<section class="study"><h2>${s.title}</h2>${grid(fig(...s.left)+fig(...s.right),true)}
 <p><b>${s.prompt}</b></p><div class="controls" role="group" aria-label="${s.prompt}">${['Together','Separate','Unsure'].map(v=>`<button data-study="${s.key}" aria-pressed="${studyChoices[s.key]===v}" class="${studyChoices[s.key]===v?'on':''}">${v}</button>`).join('')}</div>
 <details ${i===0?'open':''}><summary>Compare the surrounding lines</summary>${fig(...s.row)}${s.extra?fig(...s.extra):''}</details>
 <details><summary>My reading</summary><p class="finding">${s.finding}</p></details></section>`).join('')+
 '<section><h2>Your comparisons</h2><p id="studyStatus">Choices stay in this browser. Select a choice again to clear it. Export to share them.</p><button id="saveStudies">Export comparisons</button><p class="muted">The proposal and earlier dictionary studies supplied these locations. Two independent readers examined the rows without labels. Their observations help us compare the forms, but do not establish letter values.</p></section>'
 $('saveStudies').onclick=()=>download('voynich-comparisons',studies.map(s=>({comparison:s.title,images:[s.left[0],s.right[0]].map(key=>data.crops.find(c=>c.file===key+'.png')),decision:studyChoices[s.key]||null})))
}
document.addEventListener('click',e=>{
 const b=e.target.closest('button[data-study]')
 if(!b)return
 const k=b.dataset.study
 if(studyChoices[k]===b.textContent)delete studyChoices[k]
 else studyChoices[k]=b.textContent
 for(const item of b.parentElement.children){
  const active=item.textContent===studyChoices[k]
  item.classList.toggle('on',active)
  item.setAttribute('aria-pressed',String(active))
 }
 try{localStorage.setItem(studyKey,JSON.stringify(studyChoices))}catch{$('studyStatus').textContent='Browser storage unavailable. Export before closing.'}
})
