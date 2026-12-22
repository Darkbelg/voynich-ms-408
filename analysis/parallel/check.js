// Test the shipped code in a scratch copy of the page, with the original files unchanged.
window.addEventListener('load',async()=>{
  const check=(v,msg)=>{ if(!v) throw new Error(msg) }
  // Keep the user's clipboard intact. Simulate both success and a local
  // file with the Clipboard API unavailable, checking the actual selection.
  const copied=[]
  const clipboard={writeText:async text=>copied.push(text)}
  Object.defineProperty(navigator,'clipboard',{value:clipboard})
  document.execCommand=command=>{
    check(command==='copy','copy fallback command')
    copied.push(window.getSelection().toString())
    return true
  }
  async function checkCopy(m) {
    pinned=true
    showPair(m)
    const buttons=$('ink').querySelectorAll('button')
    const ids=[m.id,...(m.aliases || [])]
    check(buttons.length===ids.length && !$('copyStatus').textContent,'copy buttons '+m.id)
    for(const [i,button] of buttons.entries()) {
      const rect=button.getBoundingClientRect()
      check(button.contains(document.elementFromPoint(rect.x+rect.width/2,rect.y+rect.height/2)),'copy target '+ids[i])
      button.click()
      await Promise.resolve()
      check(copied.pop()===String(ids[i]) && $('copyStatus').textContent==='Copied '+ids[i],'copy '+ids[i])
      check(pinned && focus===m,'copy keeps pin')
    }
    clearPair()
  }
  const numbers=new Set()
  const query=new URLSearchParams(location.search)
  const pages=book.pages.slice(Number(query.get('start')||0),Number(query.get('end')||book.pages.length))
  let panels=0, questionMarks=0, pairs=0, combinations=0, digits=0, separate=0
  try {
    const tokens=new Set([...Object.values(book.key),'◢',...forms.slice(1),
      ...pages.flatMap(pg=>Object.values(pg.extraKey || {})),
      ...Object.values(book.variants).map(v=>v.symbol).filter(Boolean)])
    // A check() alone also succeeds for system fallback. Require the actual
    // CSS font face for every sign and both G3 tip modifiers.
    for(const char of new Set([...tokens].join(''))) {
      if('?~×'.includes(char)) continue
      const faces=await document.fonts.load(formsFont,char)
      check(faces.some(face=>face.status==='loaded' && face.family.includes('MS 408 Forms')),
        'missing font mapping '+char)
    }
    const ink=document.createElement('canvas').getContext('2d')
    useForms(ink)
    check(ink.measureText('■₁').width===ink.measureText('■').width &&
          ink.measureText('■₂').width===ink.measureText('■').width,'G3 tip ligatures')
    check(ink.measureText('⚀').width<ink.measureText('⚁').width &&
          ink.measureText('⚁').width<ink.measureText('⚂').width,'G13 slant widths')
    const usesForms=node=>getComputedStyle(node).fontFamily.startsWith('"MS 408 Forms"')
    check(usesForms($('token')) && usesForms($('find')),'card and search font')
    openKey(true)
    $('key').click()
    check($('legend').hidden && $('key').getAttribute('aria-expanded')==='false','collapse key')
    $('key').click()
    check(!$('legend').hidden && $('key').getAttribute('aria-expanded')==='true','expand key')
    for (const [option,expected] of [
      ['forms',['?','⚀','⚁','⚂']],
      ['joined',['✦▷','✦▼▷','✦▼▷','✦▼▷']],
      ['parts',['✦▷','✦▼▷','✦▼▼▷','✦▼▼▼▷']]
    ]) {
      $('reading13').value=option
      $('reading13').dispatchEvent(new Event('change'))
      specimens.examples.forEach((id,i)=>{
        check(expand13({id}).map(m=>m.token).join('')===expected[i],'split '+id)
      })
    }
    for(const img of document.querySelectorAll('#legend img')) await img.decode()
    for(const pg of pages) {
      let per=0
      let folio=''
      const byRun=new Map()
      for(let i=1;i<=pieces(pg);i++) {
        await go(pg.scan,i,false)
        check(scene && $('status').hidden && scene.img.naturalWidth===pg.width, 'image '+pg.scan)
        check(scene.img.naturalHeight===pg.height,'height '+pg.scan)
        check($('transcript').hidden===!pg.transcript,'transcription link '+pg.scan)
        for(const [id,parts] of Object.entries(pg.details || {})) {
          const matches=scene.marks.filter(m=>m.id===+id)
          if(!matches.length && pieces(pg)>1) continue
          check(matches.length===parts.length && matches.every((m,i)=>m.group===parts[i][0] &&
            m.tentative===parts[i][1] && [m.l,m.t,m.r,m.b].join()===parts[i].slice(2).join()), 'parts '+id)
        }
        if(!pg.transcript && pg.inkNotes) {
          if(pg.scan===75 || pg.scan===78 || (pg.scan===158 && i===6)) {
            const [id,other]=pg.scan===75 ? [75008004,75008005] :
              pg.scan===78 ? [78002039,78002038] : [158144002,158144003]
            for(const input of [String(id),'ink '+other]) {
              $('choose').click()
              $('find').value=input
              list()
              $('results').lastElementChild.click()
              check(pinned && !$('peek').hidden && focus.id===id && focus.aliases?.[0]===other,'ink search '+input)
              if(pg.scan===158) {
                check($('ringAngle').textContent==='Rotated 97° clockwise','turn to follow the inner label')
                await checkCopy(focus)
              }
              clearPair()
              fit()
            }
          }
          if(pg.scan===201) {
            for(const id of [201024023,201024024,201024025]) {
              $('choose').click()
              $('find').value='ink '+id
              list()
              $('results').lastElementChild.click()
              check(pinned && focus.id===201024024 && focus.token==='◤' &&
                focus.aliases.join()==='201024023,201024025' &&
                [focus.l,focus.t,focus.r,focus.b].join()==='1146,1622,1234,1699',
                'crossing search '+id)
              await checkCopy(focus)
              fit()
            }
          }
          for(const m of scene.marks) {
            if(!(m.id in pg.inkNotes)) continue
            showPair(m)
            const prior=scene.rows.find(row=>row[0]===m.id)[2]
            const others=(pg.joined||[]).filter(([id])=>id===m.id).map(([,other])=>other)
            check(others.join()===(m.aliases||[]).join(),'joined numbers '+m.id)
            const original=[prior,...others.map(id=>groupName(scene.rows.find(r=>r[0]===id)[2]))].join(' / ')
            check(m.originalGroup===original && m.token!=='?' &&
              $('construction').textContent.includes(pg.inkNotes[m.id]),'reading note '+m.id)
            if(m.id===24005014) check(m.aliases?.[0]===24005015 && m.token==='★' &&
              [m.l,m.t,m.r,m.b].join()==='1482,2207,1537,2256','shared waist on f11v')
            if(m.id===40002019) check(m.aliases?.[0]===40002018 && m.token==='●◣'[m.part-1] &&
              !scene.marks.some(v=>v.id===40002018),'cup and crossing on f20v')
            if(m.id===78002039) check(m.aliases?.[0]===78002038 && m.token==='■' &&
              [m.l,m.t,m.r,m.b].join()==='2081,440,2127,507' &&
              !scene.marks.some(v=>v.id===78002038),'one tall pair on f39v')
            if([197022037,197025035].includes(m.id)) check(m.aliases?.[0]===m.id+1 && m.token==='◣' &&
              m.group==='Group 4' && !scene.marks.some(v=>v.id===m.aliases?.[0]),
              'both feet of the crossing on f112r '+m.id)
            if(m.id===95001024) check(m.aliases?.[0]===95001025 && m.token==='◉' &&
              [m.l,m.t,m.r,m.b].join()==='1127,346,1181,406' &&
              !scene.marks.some(v=>v.id===95001025),'one marked pair on f48r')
            if(m.id===99004020) check(!m.part && m.token==='◇' &&
              [m.l,m.t,m.r,m.b].join()==='1268,620,1298,700' &&
              scene.marks.filter(v=>v.id===99005019 && v.token==='■').length===1,
              'triangle above the tall pair on f50r')
            if(m.id===114017005) check(m.token==='∧' && scene.tally['∧']===9 &&
              specimens.covers[m.group]===m.id && specimens.images[m.id].angle===-32 &&
              scene.marks.some(v=>v.id===114017006 && v.token==='◐'),
              'uncapped peak and capped fork on f57v')
            if([121092006,122021008,196016048,196021049].includes(m.id)) check(m.aliases?.[0]===m.id-1 &&
              m.group==='Group 799' && m.originalGroup==='Held aside / G8 · Slant' &&
              !scene.marks.some(v=>v.id===m.aliases?.[0]) && $('ink').textContent.includes(m.originalGroup),
              'numbered slant belongs to the low foot '+m.id)
            if(m.id===134018008) check(m.aliases?.[0]===134018009 && m.group==='Bare' &&
              m.originalGroup==='Held aside / G296' && !scene.marks.some(v=>v.id===m.aliases?.[0]) &&
              [m.l,m.t,m.r,m.b].join()==='1694,1454,1735,1480','two feet of one Bare on f73v')
            if(m.id===142019005) check(m.aliases?.[0]===142019004 && m.group==='Group 64' &&
              [m.l,m.t,m.r,m.b].join()==='1165,1426,1205,1466' &&
              !scene.marks.some(v=>v.id===m.aliases?.[0]),'one lower cup on f78v')
            if(m.id===143004016) check(m.aliases?.[0]===143004015 &&
              m.group===['Group 64','Group 63'][m.part-1] &&
              !scene.marks.some(v=>v.id===m.aliases?.[0]),'one lower cup followed by a high curl on f79r')
            if(m.id===143043022) check(m.aliases?.[0]===143043023 && m.group==='Group 799' &&
              [m.l,m.t,m.r,m.b].join()==='1528,2986,1573,3060' &&
              !scene.marks.some(v=>v.id===m.aliases?.[0]),'one upper eye with a long descent on f79r')
            if(m.id===148023016) check(m.aliases?.[0]===148023017 &&
              m.group===['Marked','Group 296'][m.part-1] &&
              !scene.marks.some(v=>v.id===m.aliases?.[0]),'one marked pair and a separate cup on f81v')
            if(m.id===155019013) check(m.aliases?.[0]===155019014 && m.group==='Crossed return' &&
              [m.l,m.t,m.r,m.b].join()==='737,1654,807,1726' &&
              !scene.marks.some(v=>v.id===m.aliases?.[0]),'one crossed return on f85r')
            if(m.id===204037002) check(m.aliases?.[0]===204037001 &&
              m.token==='■◉'[m.part-1] && m.originalGroup==='Held aside / G1',
              'high pair followed by a marked pair on f115v')
            if(m.id===205008030) check(m.aliases?.[0]===205008031 && m.token==='■' &&
              [m.l,m.t,m.r,m.b].join()==='1270,562,1326,624','one pair on f116r')
            if(m.id===27008005) check(m.token==='▨' && $('group').textContent==='G24' &&
              specimens.covers[m.group]===m.id,'wide dictionary form on f14r')
            if(m.id===165001001) check(m.token==='▥' && $('group').textContent==='G23' &&
              specimens.covers[m.group]===m.id,'long return across two low bars on f90r')
            if(m.id===178016027) check(m.token==='▩' && $('group').textContent==='G25' &&
              specimens.covers[m.group]===m.id && scene.marks.some(v=>v.id===178016028 && v.group==='Bare'),
              'return above a separate pair on f101r')
            if(m.id===48001036) check(m.token==='◎' && $('group').textContent==='G21' &&
              specimens.covers[m.group]===153015006,'stepped stems on f24v')
            if(m.id===71001004) check(m.token==='◌' && $('group').textContent==='G22' &&
              specimens.covers[m.group]===m.id,'high hanging loop on f36r')
            if(m.id===49002001) check(m.token==='◍' && $('group').textContent==='G15' &&
              specimens.covers[m.group]===102004001,'left opening on f25r')
            if(m.id===158037002) check(m.token==='◐' && $('group').textContent==='G10' &&
              m.originalGroup==='Held aside','splayed fork on ring 2')
            const tag=m.part ? pg.partVariants?.[m.id]?.[m.part-1] : pg.inkVariants?.[m.id]
            if([136006007,139037033,141045017,194015030,200015038].includes(m.id)) {
              check(tag==='G63a' && m.group==='Group 63' && matchesMark(m,'◈') &&
                matchesMark(m,'G63a') && !matchesMark(m,'G9a'),'long upright foot '+m.id)
            }
            if(m.id===68004025) check(m.token==='▼▼▼▷'[m.part-1] &&
              matchesMark(m,'G9a')===(m.part===4) && matchesMark(m,'▷')===(m.part===4),
              'three slants and one open return on f34v')
            if(tag) check(matchesMark(m,tag) && matchesMark(m,book.key[book.variants[tag].group]) &&
              $('group').textContent.startsWith(tag+' · '),'outline variant '+m.id)
            clearPair()
          }
        }
        if(pg.openReview) {
          for(const m of scene.marks) {
            const reviewed=pg.openReview[m.id]
            if(!reviewed || m.separate) continue
            showPair(m)
            check(m.token==='?' && $('group').textContent===reviewed[0] &&
              $('construction').textContent.includes(reviewed[1]),'open condition '+m.id)
            clearPair()
          }
        }
        if(pg.returnTips) {
          for(const [id,[tag,contact]] of Object.entries(pg.returnTips)) {
            const parts=scene.marks.filter(m=>m.id===+id)
            const tip=parts.at(-1)
            check(parts.length===(group13[id] || pg.local13[id]).length && tip.component==='Group 30001014' && tip.variant===tag &&
              parts.slice(0,-1).every(m=>!m.variant),'only the return '+id)
            check(matchesMark(tip,tag) && matchesMark(tip,'▷') && matchesMark(tip,'Group 13'),'tip filters '+id)
            showPair(tip)
            check($('group').textContent==='G13 · '+tag+' Return' &&
              $('construction').textContent.includes(contact),'return card '+id)
            clearPair()
          }
        }
        if(pg.scan===4) {
          for(const id of [793,923,957,1043]) {
            const cup=scene.marks.find(m=>m.id===id)
            check(cup.token==='●' && cup.originalGroup==='Held aside' && matchesMark(cup,'Group 296'),'cup '+id)
            showPair(cup)
            check($('construction').textContent.includes(pg.inkNotes[id]),'cup note '+id)
            clearPair()
          }
        }
        if(pg.scan===81) {
          for(const [option,expected] of [['forms','★✦□⚀'],['joined','★✦□✦▼▷'],['parts','★✦□✦▼▷']]) {
            $('reading13').value=option
            $('reading13').dispatchEvent(new Event('change'))
            const run=scene.marks.filter(m=>m.word===8101004)
            check(run.map(m=>m.token).join('')===expected,'f41r ending '+option)
            const ending=run.slice(3)
            check(ending.every(m=>m.slants===1 && m.id===81010021 && m.aliases.join()==='81010022' &&
              m.originalGroup==='Group 57 / G63'),'f41r source numbers '+option)
            check(ending.filter(m=>m.tentative).map(m=>m.token).join()===(option==='forms'?'⚀':'▼'),
              'f41r slant count '+option)
            if(option==='forms') {
              const m=ending[0]
              check([m.l,m.t,m.r,m.b].join()==='2128,535,2208,578','f41r combined bounds')
            } else {
              check(ending[2].variant==='G9a' && hit(2172,562,true)===ending[1] &&
                hit(2201,548,true)===ending[2],'f41r slant and return')
            }
          }
        }
        if(pg.scan===202) {
          const first=scene.marks.filter(m=>m.id>=202001001 && m.id<=202001053)
          const hook=first.find(m=>m.id===202001019)
          check(hook.aliases?.[0]===202001018 && hook.token==='◈' && !first.some(m=>m.id===hook.aliases?.[0]),'single hook')
          check([hook.l,hook.t,hook.r,hook.b].join()==='1159,234,1196,297','hook outline')
          check(hit(1169,287,true)===hook && hit(1180,238,true)===hook,'foot and arc target')
          check(first.filter(m=>m.token==='?').map(m=>m.id).join()==='202001023','unreadable on 114v')
          check(scene.marks.filter(m=>m.token==='?').length===5,'114v unresolved')
          for(const [id,also] of pg.joined) {
            check(scene.marks.find(m=>m.id===id)?.aliases?.[0]===also && !scene.marks.some(m=>m.id===also),'joined '+id)
          }
          for(const [id,note] of Object.entries(pg.inkNotes)) {
            const m=scene.marks.find(m=>m.id===+id)
            showPair(m)
            check((m.token==='?' ? $('group') : $('construction')).textContent.endsWith(note),'114v card '+id)
            clearPair()
          }
        }
        if(pg.scan===203) {
          const eye = scene.marks.find(m=>m.id===203019064)
          check(eye.group==='Group 799' && eye.token==='▽' && !eye.tentative &&
            scene.marks.filter(m=>m.token==='?').length===3,'eye and faint tail on f115r')
          for(const option of ['forms','joined','parts']) {
            $('reading13').value=option
            $('reading13').dispatchEvent(new Event('change'))
            const parts=expand13({id:131038})
            check(parts.map(m=>m.token).join('')==='▼▼◈' && parts.every(m=>m.slants===undefined),'high hook '+option)
            for(const [group,token,count,id,part] of [
              ['Group 4','◣',9,131222,'G3'], ['Crossed return','◤',2,203013051,'G7']
            ]) {
              const crossings=scene.marks.filter(m=>m.group===group)
              check(scene.tally[token]===count && crossings.length===count &&
                crossings.every(m=>m.token===token && !m.part),'whole crossings '+token+option)
              if(group==='Group 4') check(crossings.every(m=>m.form.height>40 && m.form.width>40),
                'allow room for both shafts of G4')
              const button=[...$('keylist').children].find(b=>b.filter===token)
              check(button?.querySelector('small').textContent==='×'+count && button.title.includes(part),'crossing key')
              showPair(crossings.find(m=>m.id===id))
              check($('token').textContent===token && $('group').textContent===groupName(group) &&
                $('construction').textContent.includes(part+' through ◆ G2 Bare') &&
                $('ink').textContent==='Ink '+id && button.classList.contains('match'),'crossing card '+id)
            }
            const loops=scene.marks.find(m=>m.id===131456)
            check(loops.group==='Group 64' && loops.token==='★' && loops.originalGroup==='Held aside' &&
              scene.tally['★']===193 && scene.marks.find(m=>m.id===131218).tentative,'upright loops '+option)
            showPair(loops)
            check($('token').textContent==='★' && $('group').textContent==='G64' && !$('construction').textContent &&
              $('ink').textContent==='Ink 131456 · Held aside in index','upright loops card')
            for(const [id,token] of [[203014044,'✦'],[203014045,'◈']]) {
              const mark=scene.marks.find(m=>m.id===id)
              showPair(mark)
              check(mark.token===token && mark.tentative && $('group').textContent.includes('Tentative'),'line 14 '+id)
              if(id===203014045) clipboard.writeText=undefined
              await checkCopy(mark)
              clipboard.writeText=async text=>copied.push(text)
            }
            clearPair()
            for(const [id,note] of Object.entries(pg.inkNotes)) {
              const m=scene.marks.find(m=>m.id===Number(id))
              showPair(m)
              check((m.token==='?' ? $('group') : $('construction')).textContent.endsWith(note),'review '+id)
              if(m.token!=='?') check($('group').textContent.startsWith(book.codes[m.group]),'code '+id)
              if(m.variant) check($('group').textContent.startsWith((pg.g3?.[id] || pg.g7?.[id] || pg.inkVariants[id])+' · '),'variant '+id)
              clearPair()
            }
          }
          for(const [text,code] of [['■₂','G3b'],['◬','G7b'],['◢','G13']]) {
            $('find').value=text
            list()
            const result=$('results').querySelector('button')
            check(result?.querySelector('b').textContent===code && usesForms(result.querySelector('.sigil')),
              'search by form '+code)
          }
          for(const input of ['g9','30001014','Group 30001014','G8','G13','Bare']) {
            $('choose').click()
            $('find').value=input
            list()
            const result=$('results').querySelector('button')
            check(result,'find '+input)
            result.click()
            check(keyPin===({G8:'▼',G13:'Group 13',Bare:'◆'}[input]||'▷'),'group search '+input)
            if(keyPin==='▷') {
              const found=scene.marks.filter(m=>matchesMark(m,keyPin))
              check(found.length===scene.tally['▷'] && found.filter(m=>m.variant).length===2,'all returns')
            }
            keyPin=null
            syncKey()
          }
        }
        if(pg.scan===200) {
          for(const [code,id,symbol] of [['G7a',200010051,'△'],['G7b',200010001,'◬'],['G7m',200007001,'△~']]) {
            $('choose').click()
            $('find').value=code
            list()
            $('results').firstElementChild.click()
            const m=scene.marks.find(v=>v.id===id)
            check(keyPin===code && matchesMark(m,code) && matchesMark(m,'△'),'G7 search '+id)
            showPair(m)
            check($('token').textContent===symbol && $('group').textContent.startsWith(code) &&
              $('construction').querySelector('a').hash==='#'+id,'G7 detail '+id)
            clearPair()
            $('variant').click()
          }
        }
        const tagged=pg.scan===203 ? [['G9a',203011047],['G9b',203036005]] :
          pg.scan===139 ? [['G63a',139037033]] : []
        for(const [code,id] of tagged) {
          $('choose').click()
          $('find').value=code.toUpperCase()
          list()
          check($('results').children.length===1,'one variant '+code)
          $('results').firstElementChild.click()
          const found=scene.marks.filter(m=>matchesMark(m,keyPin))
          check(keyPin===code && found.length===1 && found[0].id===id,'variant search '+code)
          check(!$('variant').hidden && $('variant').textContent.startsWith(code+' ×1'),'variant filter '+code)
          $('variant').click()
          check(keyPin===null && $('variant').hidden && !$('counts').hidden,'clear '+code)
        }
        const context=panes[0].firstElementChild.getContext('2d')
        const marks=scene.marks
        check($('straight').disabled===!scene.lines.length,'line availability '+pg.scan)
        if(scene.lines.length) {
          $('straight').click()
          check(straight && $('straight').getAttribute('aria-pressed')==='true','aligned '+pg.scan)
          for(const row of scene.lines) {
            for(const m of row.members) {
              const p=placement(m)
              check(p.n===row.n && p.y===row.y && !m.angle,'row '+m.id)
              check(context.isPointInPath(scene.clip,p.x,p.y),'row outside '+m.id)
              check(hit(p.x,p.y,false)===m,'row hit '+m.id)
            }
          }
          if(pg.scan===202 || pg.scan===203) {
            const count=pg.scan===202?12:13
            check(!$('blocks').hidden && $('blocks').length===count+1,'block count '+pg.scan)
            $('blocks').value='6'
            $('blocks').onchange()
            const row=scene.lines.find(line=>line.block===6)
            check(row.n===(pg.scan===202?18:19),'sixth start')
            const m=row.members[0]
            pinInk(m)
            check($('detail').textContent.startsWith('Block 6 · Line '+row.n+' · x '+m.l),'line card')
            check(hit((m.l+m.r)/2,(m.t+m.b)/2,true)===m,'line photo '+m.id)
            clearPair()
            fit()
          }
          $('straight').click()
          check(!straight && $('blocks').hidden && marks.every(m=>placement(m)===m),'restore position')
        }
        check($('rings').hidden===!pg.rings,'ring picker visibility '+pg.scan)
        if(pg.rings) {
          check(pieces(pg)===9 && panel===i && !$('spread').hidden,'ring navigation')
          check([scene.l,scene.t,scene.r,scene.b].join()===pg.rings[i-1].join(),'ring bounds '+i)
          const inkIds=new Set(marks.flatMap(m=>[m.id,...(m.aliases || [])]))
          check(inkIds.size===[218,223,313,226,300,203,295,197,356][i-1],'ring size '+i)
          const sample=marks.find(m=>i===1 ? m.id===158009002 : Math.abs(m.angle)>1)
          showPair(sample)
          check($('ringLine').hidden,'compact hover '+i)
          pinned=true
          showPair(sample)
          check(!$('ringLine').hidden && !$('peek').hidden && $('ringAngle').textContent.includes('°'),'line detail '+i)
          if(i===1) check($('ringAngle').textContent==='Rotated 56° clockwise','angle on ring 1')
          const angle=$('ringAngle').textContent
          $('halfTurn').click()
          check($('ringAngle').textContent!==angle && focus===sample && pinned,'turn nearby ink '+i)
          if(i===1) check($('ringAngle').textContent==='Rotated 124° anticlockwise','reverse ring 1')
          $('halfTurn').click()
          check($('ringAngle').textContent===angle && $('halfTurn').getAttribute('aria-pressed')==='false','restore angle '+i)
          await checkCopy(sample)
          for(const m of marks) {
            check(m.l>=scene.l && m.r<=scene.r && m.t>=scene.t && m.b<=scene.b,'cut ink '+m.id)
            if(byRun.has(m.word)) check(byRun.get(m.word)===i,'cut run '+m.word)
            byRun.set(m.word,i)
            if(m.word===15823901) check(i===9,'diagonal note')
          }
          if(i===5) {
            $('rings').click()
            check($('ringPicker').open && $('ringMap').querySelectorAll('button').length===9 &&
              $('ringMap').querySelector('[aria-current]').textContent==='5','ring picker')
            $('ringPicker').close()
          }
        }
        per+=new Set(marks.map(m=>m.id)).size
        check($('keylist').children.length===Object.keys(displayKey()).length+1,'core forms')
        check(usesForms($('keylist').querySelector('.sigil')) && usesForms($('examples').querySelector('.sigil')),'key font')
        panels++
        for(const m of marks) {
          check(m.separate || m.folio || m.token==='?' || tokens.has(m.formToken || m.token),'missing canvas form '+m.id)
          if(m.aliases) await checkCopy(m)
          if(!m.part || m.part===1) {
            for(const id of [m.id,...(m.aliases || [])]) {
              check(!numbers.has(id),'duplicate '+id)
              numbers.add(id)
            }
          }
          if(m.separate) {
            const [label,reason]=pg.separate[m.id]
            check(!m.token && m.unmasked && !matchesMark(m,'?') && matchesMark(m,'separate'),'excluded '+m.id)
            showPair(m)
            const centre=label==='Month label' && zodiacCentres[Math.floor(m.id/1000)]
            const heading=centre ? centre[1]+' picture · Later month label · '+centre[2] : label
            if(centre) check($('construction').querySelector('.zodiac-guide')?.hash==='#f'+centre[0],
              'month guide '+m.id)
            check($('token').hidden && $('group').textContent===heading &&
              $('construction').textContent.includes(reason) &&
              (!pg.openReview?.[m.id] || $('construction').textContent.includes(pg.openReview[m.id][1])),
              'separate card '+m.id)
            clearPair()
            separate++
          } else if(m.group==='Group 13') {
            const boxes=group13[m.id] || pg.local13?.[m.id]
            check(m.part && m.token===(m.part===1?'✦':m.part===boxes.length?'▷':'▼'),'part '+m.id)
            check(boxes[m.part-1].join() === [m.l,m.t,m.r,m.b].join(),'guide '+m.id)
            if(m.part===1) {
              combinations++
              check(marks.filter(v=>v.id===m.id).length===boxes.length,'all parts '+m.id)
            }
          } else if(m.reading) {
            check(m.id===131038 && m.group==='Held aside' && m.token==='▼▼◈'[m.part-1],'reading '+m.id)
            check(pg.raisedReturn[m.id][m.part-1].join()===[m.l,m.t,m.r,m.b].join(),'guide '+m.id)
            showPair(m)
            check($('group').textContent.includes(m.reading) && $('ink').textContent.includes(m.group),'reading card')
            clearPair()
          } else if(m.folio) {
            check(pg.folio.ids[folio.length]===m.id && m.folio===pg.folio.value,'folio '+m.id)
            check(m.faint===pg.folio.faint.includes(m.id),'faint '+m.id)
            showPair(m)
            check($('token').textContent===m.token && $('group').textContent.startsWith('Folio '+m.folio) &&
              $('ink').textContent.includes(groupName(m.group)),'folio card '+m.id)
            clearPair()
            folio+=m.token
            digits++
          } else {
            // Wider shapes enter the key per occurrence. A prior assignment
            // of the same index group elsewhere on the leaf can stay open.
            const key=pg.localGroups?.[m.id] ? displayKey() : book.key
            check((key[m.group]||'?')===m.token,'group '+m.id)
            if(pg.g3?.[m.id] && m.group==='Group 3') check(m.variant===pg.g3[m.id] &&
              m.formToken===book.variants[m.variant].symbol && matchesMark(m,m.variant) && matchesMark(m,'■'),'G3 variant '+m.id)
            if(m.group==='Group 7') check(m.variant && m.variant===pg.g7[m.id] &&
              m.formToken===book.variants[m.variant].symbol && matchesMark(m,m.variant),'G7 variant '+m.id)
            if(m.id===156055009) check(m.token==='?' && !matchesMark(m,'◍') &&
              pg.openReview[m.id][0]==='Unclassified','rightward turn on the foldout')
            if(m.id===156026031) check(m.token==='◍' && matchesMark(m,'◍'),
              'left-facing tips on the foldout')
          }
          check(m.x>=m.l && m.x<=m.r && m.y>=m.t && m.y<=m.b,'centre '+m.id)
          check(context.isPointInPath(scene.clip,m.x,m.y),'outside '+m.id)
          pairs++
          if(m.token==='?') questionMarks++
          check(hit(m.x,m.y,false)===m,'symbol '+m.id)
          check(hit((m.l+m.r)/2,(m.t+m.b)/2,true)===m,'ink '+m.id)
        }
        check(scene.digits===marks.filter(m=>m.folio).length,'digit count '+pg.scan)
        const aside=marks.filter(m=>pg.separate?.[m.id])
        check(scene.separate===aside.length && $('separate').hidden===!aside.length,'separate count '+pg.scan)
        if(aside.length) {
          $('separate').click()
          check(keyPin==='separate' && marks.filter(m=>matchesMark(m,keyPin)).length===aside.length,'set aside filter')
          $('separate').click()
          check(keyPin===null,'release set aside filter')
          if(pg.scan===2) await checkCopy(aside.find(m=>m.id===2911001))
        }
        check((scene.tally['?']||0)===marks.filter(m=>m.token==='?').length,'question count '+pg.scan)
        const m=marks.find(m=>m.folio) || marks.find(m=>m.part && m.size>=20) || marks.find(m=>m.size>=20)
        if(!m) continue
        for(const p of panes) {
          const bb=p.getBoundingClientRect(), left=p===panes[0]
          const x=left?m.x:(m.l+m.r)/2,y=left?m.y:(m.t+m.b)/2
          p.dispatchEvent(new PointerEvent('pointermove',{clientX:bb.left+x*scale+camera.ox,clientY:bb.top+y*scale+camera.oy,pointerType:'mouse'}))
          check(focus===m && panes.every(p=>!p.lastElementChild.hidden) && !$('peek').hidden,'hover '+m.id)
          clearPair()
        }
      }
      check(per+(pg.shared||[]).length+(pg.joined||[]).length===pg.size,'panels '+pg.scan)
      check(folio===(pg.folio?.value||''),'leaf number '+pg.scan)
      if(pieces(pg)>1) {
        await go(pg.scan,0,false)
        check(new Set(scene.marks.map(m=>m.id)).size===per,'full '+pg.scan)
        if(pg.rings) check(!panel && byRun.size===503 && $('spread').textContent==='Ring 9','ring overview')
      }
    }
    check(numbers.size===pages.reduce((n,p)=>n+p.size,0),'record count')
    document.title='PASS '+JSON.stringify({pairs,panels,questionMarks,records:numbers.size,combinations,digits,separate})
  } catch(error) {
    document.title='ERROR '+page?.scan+' '+error.message+' '+error.stack
  }
})
