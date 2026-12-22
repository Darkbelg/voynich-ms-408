"""Use an isolated dictionary instance to check real filters, links and the photo page."""
import tempfile,threading,subprocess,sys
from pathlib import Path
from prepare import HERE
sys.path.insert(0,str(HERE.parents[1]))
import editor

# Only this temporary server appends checks to the end of the app scripts.
# Respect the existing cookie and CSP. No saved entries are edited.
class Checked(editor.Handler):
    def respond(self,data,*args,**kwargs):
        if kwargs.get('Location')=='/' and self.server.detail:
            kwargs['Location']='/visual/g7/index.html#200010001'
        if self.path=='/app.js':
            data=data.removesuffix(b'\n').removesuffix(b'start()')+b'\nstart().then(testEditor)\n'+EDITOR.encode()
        if self.path=='/visual/g7/forms.js':
            data=data+b'\n'+CATALOGUE.encode()
        return super().respond(data,*args,**kwargs)

EDITOR="""
function testEditor(){
 try{
  const get=sel=>document.querySelector(sel)
  if(!get('a[href="visual/g7/index.html#review"]'))throw Error('missing review link')
  get('[data-at-mode="groups"]').click()
  get('[data-at-family="Group 3"] summary').click()
  for(const name of ['G3a','G3b','G3u']){
   const selector=$('atG3')
   selector.value=name
   selector.dispatchEvent(new Event('change'))
   const hits=[...document.querySelectorAll('.family[open] [data-number]')]
   if(!hits.length || hits.some(b=>!b.textContent.includes(name)))throw Error('signs '+name)
  }
  get('[data-with-group="G3u"]').click()
  if($('atWord').value!=='G3u'||!get('.run-parts').textContent.includes('G3u'))throw Error('G3 words')
  get('[data-at-mode="groups"]').click()
  get('[data-at-family="Group 7"] summary').click()
  for(const name of ['G7a','G7b','G7m','G7u','G7x']){
   const selector=$('atG7')
   selector.value=name
   selector.dispatchEvent(new Event('change'))
   const hits=[...document.querySelectorAll('.family[open] [data-number]')]
   if(!hits.length || hits.some(b=>!b.textContent.includes(name)))throw Error('signs '+name)
  }
  get('[data-with-group="G7x"]').click()
  if($('atWord').value!=='G7x'||!get('.run-parts').textContent.includes('G7x'))throw Error('word group')
  $('atFind').querySelector('input').value='200010001'
  $('atFind').requestSubmit()
  const link=get('dialog a[href*="g7/index.html"]')
  if(!link||link.hash!=='#200010001'||!$('body').textContent.includes('G7b'))throw Error('detail')
  document.title='PASS G7 editor'
 }catch(e){document.title='FAIL '+e.message+' '+e.stack}
}
"""
CATALOGUE="""
async function checkCatalogue(){
 try{
  await ready
  const loaded=await document.fonts.load('28px "MS 408 Forms"','◬■₂◢')
  if(!loaded.length)throw Error('missing sign font')
  for(const selector of ['#examples','#tabs','#cards','#record','#guideList']){
   const sample=document.querySelector(selector+' .sign')
   if(!sample||!getComputedStyle(sample).fontFamily.includes('MS 408 Forms'))throw Error('sign font in '+selector)
  }
  if(!$('detail').open || !$('record').textContent.includes('G7b'))throw Error('deep link')
  document.title='Waiting for sheets'
  const image=$('record').querySelector('img')
  if(!image.complete)await new Promise((ok,fail)=>{image.onload=ok;image.onerror=fail})
  if(!image.naturalWidth)throw Error('missing sheet')
  document.title='Waiting for context'
  $('wider').click()
  for(let i=0;i<200&&!$('record').querySelector('canvas');i++)await new Promise(r=>setTimeout(r,50))
  if(!$('record').querySelector('canvas'))throw Error('context')
  $('close').click()
  document.querySelector('[data-form="G7b"]').click()
  if(shown.length!==212)throw Error('extended')
  $('next').click()
  if(offset!==12)throw Error('paging')
  $('source').value='dictionary'
  $('source').oninput()
  if(shown.length!==179)throw Error('dictionary')
  $('reset').click()
  $('query').value='200007001'
  $('query').oninput()
  if(shown.length!==1||shown[0].code!=='G7m')throw Error('ink filter')
  $('cards').querySelector('button').click()
  $('close').click()
  $('reviewMode').click()
  if(shown.length!==46 || document.querySelectorAll('#cards input').length!==46)throw Error('combined review')
  const tab=name=>document.querySelector('[data-form="'+name+'"]').click()
  const tile=id=>document.querySelector('[data-ink="'+id+'"]')
  const sign=code=>document.querySelector('.useSign[data-code="'+code+'"]')
  if(guide.definitions.length!==19||guide.definitions.some(d=>d.code!=='G3'&&!sign(d.code).querySelector('img')))throw Error('sign examples')
  if(narrow.matches)$('bulk').querySelector('.openGuide').click()
  if(!$('dictionary').offsetWidth||$('guideList').scrollHeight<=$('guideList').clientHeight)throw Error('dictionary layout')
  const searchGuide=q=>{$('guideSearch').value=q;$('guideSearch').oninput()}
  searchGuide('two shafts')
  if(!sign('G3a').offsetWidth||!sign('G3b').offsetWidth||sign('G1').offsetWidth)throw Error('shape search')
  for(const code of ['G3a','G3b']){
   const img=sign(code).querySelector('img')
   await img.decode()
   if(img.naturalWidth!==422)throw Error('left tip photo')
  }
  searchGuide('')
  sign('G87').click()
  if($('chosen').textContent!=='▲'||$('chosen').hidden||$('reading').selectedOptions[0].text.includes('▲'))throw Error('chosen form')
  if(choice()!=='G87'||picks.size||Object.keys(saved).length)throw Error('choose sign from dictionary')
  if(!narrow.matches)$('guideList').scrollTop=560
  tab('G7u')
  if(shown.length!==37)throw Error('unclear')
  tile('52001046').querySelector('.photo').click()
  tab('G7x')
  if(shown.length!==9||picks.size!==1)throw Error('challenged')
  tile('124051027').querySelector('button').click()
  if(narrow.matches)$('detail').querySelector('.openGuide').click()
  if(!$('detail').contains($('dictionary'))||!$('dictionary').offsetWidth)throw Error('dictionary in detail')
  if(!narrow.matches&&$('guideList').scrollTop!==560)throw Error('scroll in detail')
  sign('G7a').click()
  $('pickDetail').click()
  $('close').click()
  await new Promise(resolve=>setTimeout(resolve,100))
  if(choice()!=='G7a'||!$('workspace').contains($('dictionary')))throw Error('choose in detail')
  if(!narrow.matches&&$('guideList').scrollTop!==560)throw Error('scroll on return')
  tab('review')
  if(picks.size!==2||document.querySelectorAll('#cards input:checked').length!==2)throw Error('selection')
  Object.defineProperty(navigator,'clipboard',{value:undefined})
  $('copyPicks').click()
  if($('copyFallback').value!=='G7a — ink 52001046, 124051027')throw Error('copy fallback')
  await commit(false)
  const check=local?readBrowser():await dictionary()
  if(picks.size||saved['52001046']!=='G7a'||saved['124051027']!=='G7a')throw Error('save '+$('feedback').textContent)
  if(!local && (check.decisions['ink-52001046'].variant!=='G7a'||check.decisions['ink-124051027'].label!=='Group 7'))throw Error('stored form')
  if(local && check.saved['52001046']!=='G7a')throw Error('browser save')
  $('copyChoices').click()
  if(!$('copyFallback').value.includes('124051027'))throw Error('copy saved')
  await commit(true)
  if(picks.size!==2||Object.keys(saved).length)throw Error('undo')
  $('clearPicks').click()
  tab('G7x')
  $('selectAll').click()
  if(picks.size!==9)throw Error('select shown')
  for(const code of ['G3a','G3b','G3u','G3']){
   if(code==='G3')$('reading').value=code
   else{
    if(narrow.matches)$('bulk').querySelector('.openGuide').click()
    sign(code).click()
   }
   await commit(false)
   if(Object.keys(saved).length!==9||saved['124051027']!==code)throw Error('alternative group '+code)
   if(!local){
    const d=(await dictionary()).decisions['ink-124051027']
    if(d.label!=='Group 3'||(d.variant||'G3')!==code)throw Error('stored G3 '+code)
   }
   await commit(true)
   if(Object.keys(saved).length)throw Error('undo group')
  }
  tab('review')
  $('selectAll').click()
  $('reading').value='G7m'
  await commit(false)
  if(Object.keys(saved).length!==46)throw Error('all entries '+$('feedback').textContent)
  await commit(true)
  if(Object.keys(saved).length||picks.size!==46)throw Error('undo all')
  document.title='PASS G7 dictionary'
 }catch(e){document.title='FAIL '+e.message+' '+e.stack}
}
checkCatalogue()
"""
def run(browser):
    with tempfile.TemporaryDirectory() as d,editor.server(Path(d)/'test.json') as app, \
            tempfile.NamedTemporaryFile(mode='w',suffix='.html',dir=HERE) as page:
        app.RequestHandlerClass=Checked
        server=threading.Thread(target=app.serve_forever,daemon=True)
        server.start()
        try:
            html=(HERE/'index.html').read_text()
            page.write(html.replace('</html>','<script>window.addEventListener("load",()=>{'+CATALOGUE+'})</script></html>'))
            page.flush()
            for name in ['editor','dictionary','file','narrow']:
              app.detail=name=='dictionary'
              url=Path(page.name).as_uri()+'#200010001' if name in ('file','narrow') else 'http://'+app.host+'/open/'+app.key
              result=subprocess.run([browser,'--headless','--disable-gpu','--disable-background-networking',
                  '--no-first-run','--no-default-browser-check','--user-data-dir='+d+'/'+name,
                  '--window-size='+('540,850' if name=='narrow' else '1280,920'),'--virtual-time-budget=60000','--dump-dom',
                  url],capture_output=True,timeout=180,check=True)
              title=result.stdout.decode().partition('<title>')[2].partition('</title>')[0]
              print(name,title)
              assert title=='PASS G7 '+('editor' if name=='editor' else 'dictionary')
        finally:
            app.shutdown()
if __name__=='__main__':run(sys.argv[1])
