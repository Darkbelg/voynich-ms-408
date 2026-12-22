"""Check the local single-gap reader in a temporary Chrome profile."""
import argparse
from pathlib import Path
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
REVIEW = """
    const check = (v,msg)=>{if(!v) throw Error(msg)}
    check(cases.length===112 && saved.size===0,'new profile')
    check($('comparison').hidden && $('accept').hidden,'initial masking')
    await keyReady
    const faces=await document.fonts.load('24px "MS 408 Forms"','■')
    const usesForms=el=>getComputedStyle(el).fontFamily.startsWith('"MS 408 Forms"')
    check(faces.length && usesForms($('key').querySelector('.form')),'guide font')
    const buttons=Array.from($('key').children)
    const pick=code=>buttons.find(b=>b.dataset.code===code)
    check(buttons.length===21 && buttons.every(b=>b.querySelector('canvas')?.redraw &&
          b.textContent.includes(guide[b.dataset.code].symbol)),'illustrated key')
    const positionsInStrip=()=>{
      const gap=$('signs').querySelector('.gap')
      check(gap?.title.startsWith('Ink '+item.ink+' · Open') && gap.offsetTop===0,'unknown '+item.ink)
      const mid=$('line').clientWidth/2
      check(Math.abs(parseFloat(gap.style.left)-mid)<1,'center '+item.ink)
      return [...$('signs').children].map(a=>[a.title,parseFloat(a.style.left)-mid])
    }
    for(let i=0;i<cases.length;i++) {
      await go(i)
      check(photo && closeup && photo.naturalWidth===scans[item.scan].width,'photo '+item.ink)
      check($('comparison').hidden && !$('save').disabled && item===cases[i],'case '+i)
      check($('open').hash.endsWith('/'+item.ink),'link '+i)
      check(!$('reading').value && !$('decision').value,'no suggestion '+i)
      check(document.documentElement.scrollWidth<=innerWidth,'width '+i)
      for(const id of ['detail','map','line']) {
        const c=$(id)
        check(c.width>50 && c.height>50,'canvas '+i)
      }
      const signs=positionsInStrip()
      check(signs.length>1,'context '+item.ink)
      $('rotate').click()
      check(flipped,'flip')
      const turned=positionsInStrip().reverse()
      check(signs.length===turned.length && signs.every(([title,x],j)=>
            turned[j][0]===title && Math.abs(turned[j][1]+x)<0.1),'rotate signs '+item.ink)
      $('reveal').click()
      await examplesReady
      check(!$('comparison').hidden && $('notes').children.length===6,'readers '+i)
      check($('examples').children.length>=2,'references '+i)
      for(const canvas of $('examples').querySelectorAll('canvas')) {
        check(canvas.redraw && canvas.width>20 && canvas.width!==300,'example image '+i)
      }
      check($('proposal').textContent.replaceAll(' ','')===item.proposal,'parts '+i)
      check(document.documentElement.scrollWidth<=innerWidth,'width revealed '+i)
    }
    await go(0)
    check($('signs').querySelector('.gap').previousElementSibling.textContent==='▲G87','neighbour')
    check(usesForms($('signs').querySelector('.gap').previousElementSibling),'strip font')
    pick('G3').click()
    check(usesForms($('picked').querySelector('.form')),'draft font')
    check($('reading').value==='G3' && $('decision').value==='Group' && $('comparison').hidden,'pick')
    $('append').click()
    pick('G5').click()
    check($('reading').value==='G3+G5' && !saved.size && $('signs').querySelector('.gap').textContent==='?Gap','add')
    pick('G5').click()
    check($('picked').textContent==='■ G3 ×◉ G5 ×◉ G5 ×','repeated symbols')
    $('picked').lastElementChild.click()
    check($('reading').value==='G3+G5' && !saved.size,'remove part')
    await go(1)
    check(!$('append').checked && !buttons.some(b=>b.getAttribute('aria-pressed')==='true'),'clean case')
    await go(0)
    check($('reading').value==='G3+G5' && pick('G5').getAttribute('aria-pressed')==='true','draft')
    $('reveal').click()
    $('examples').lastElementChild.click()
    check($('more').value==='G9','alternative')
    $('accept').click()
    check($('reading').value==='G63' && !saved.size && pick('G63').getAttribute('aria-pressed')==='true','explicit save')
    $('save').click()
    check(index===1 && saved.size===1,'advance')
    await go(1)
    $('reading').value='g2 + 57'
    $('reading').dispatchEvent(new Event('input'))
    $('note').value='test'
    $('save').click()
    check(JSON.parse(localStorage.getItem(storageKey+cases[1].ink)).reading==='G2+G57','storage')
    await go(2)
    $('decision').value='Open'
    $('save').click()
    check(exportChoices().length===3 && exportChoices()[2].decision==='Open','export')
    await go(0)
    check($('reading').value==='G63','resume')
    $('unseen').click()
    check(index===3,'next open')
    await Promise.all(Object.values(guide).map(async g=>{
      const p=g.photos[0]
      check(await detailFor(p),'reference '+p.ink)
    }))
"""
REPEATS = """
    const faces=await document.fonts.load('27px "MS 408 Forms"','■')
    const signs=document.querySelectorAll('.signs span')
    if(!faces.length || !signs.length ||
       ![...signs].every(el=>getComputedStyle(el).fontFamily.startsWith('"MS 408 Forms"')))
      throw Error('repeat font')
"""
BOOK = """
    for(const [scan,panel,ink] of [[3,0,194],[158,1,158014008],[158,5,158124005],[174,0,174001025]]) {
      history.replaceState(null,'','#'+scan+'/'+panel+'/'+ink)
      await fromURL()
      if(!pinned || focus?.id!==ink || focus.token!=='?' || $('peek').hidden) throw Error('book ink '+ink)
    }
    // Check the context against the book's actual default display, including
    // local assignments, split ink and expanded G13 outlines.
    for (const c of reviewData.cases) {
      page=book.pages[c.scan-1]
      const runs=new Set(c.line.map(m=>Number(m.run)))
      const original=positions(await rowsFor(c.scan)).filter(m=>runs.has(m.word) && !m.separate)
      if(original.length!==c.line.length) throw Error('length '+c.ink)
      original.forEach((m,i)=>{
        const n=c.line[i], code=m.variant || book.codes[m.component || m.group] || ''
        if(String(m.id)!==n.ink || m.token!==n.symbol || code!==(n.formCode || n.code)
           || m.formToken!==n.formSymbol || Boolean(m.tentative)!==n.tentative
           || (m.l+m.r)/2!==n.x || (m.t+m.b)/2!==n.y) throw Error('sign '+m.id+' near '+c.ink)
      })
    }
"""
def check(browser, root, script, width):
    block = """
    <script>
    window.addEventListener('load',async()=>{
      try {
    """ + script + """
        document.title='PASS'
      } catch(e) {document.title='FAIL '+e.message}
    })
    </script>"""
    with tempfile.TemporaryDirectory() as profile, tempfile.NamedTemporaryFile(
            mode='w', dir=root, suffix='.html') as page:
        if root == HERE.parent:
            block = '<script src="review/candidates.js"></script>' + block
        page.write((root/'index.html').read_text().replace('</body>', block+'</body>'))
        page.flush()
        result = subprocess.run([browser, '--headless', '--disable-gpu', '--disable-background-networking',
                                 '--no-first-run', '--no-default-browser-check', '--user-data-dir='+profile,
                                 f'--window-size={width},860', '--virtual-time-budget=120000', '--dump-dom',
                                 Path(page.name).as_uri()], capture_output=True, check=True, timeout=300, text=True)
        title = result.stdout.partition('<title>')[2].partition('</title>')[0]
        assert title == 'PASS', title
        print(root.name, width, title, flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('browser')
    args = parser.parse_args()
    check(args.browser, HERE / 'gap-test', REPEATS, 1140)
    check(args.browser, HERE.parent, BOOK, 1140)
    check(args.browser, HERE, REVIEW, 1240)
    check(args.browser, HERE, REVIEW, 500)
