from pathlib import Path
import re
html=Path('tmp/inline.html').read_text()
script="""
const test=(ok,n)=>{if(!ok)throw Error(n)};
test(data.length===75 && index===0,'initial');
$('right').click();test(marks['01']==='right'&&index===1,'first');
$('wrong').click();test(index===2&&marks['02']==='wrong','wrong');
$('back').click();$('clear').click();test(!marks['02'],'clear');
$('skip').click();test(index===2,'skip');
for(let i=0;i<75;i++){
 $('jump').value=i;$('jump').dispatchEvent(new Event('change'));
 test(index===i&&pairs.filter(v=>!v.hidden).length===1&&!pairs[i].hidden,'goto '+i);
 test($( 'source').href===data[i].source,'link '+i);
 test(pairs[i].querySelectorAll('img').length===2,'images '+i);
}
pairs[74].querySelector('img').click();test(!$('zoom').hidden,'zoom');$('return').click();test($('zoom').hidden,'return');
$('wrong').click();test(index===1,'wrap');for(let i=0;i<73;i++)$('right').click();test($('answers').open&&$('result').value.split('\\n').length===75,'results');
document.body.innerHTML='<p>Review controls passed for all 75 entries.</p>';
"""
Path('tmp/verify.html').write_text(html.replace('</script>',script+'</script>'))
