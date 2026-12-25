from pathlib import Path
import html,re
h=Path(__file__).resolve().parent
src=h.parents[1]/'rescan/distinct/retry/prior-work/plan/castilian/originals/docs/text-gor.htm'
text=['']+[html.unescape(re.sub('<[^>]+>','',s)) for s in src.read_text('latin1').splitlines()]
if __name__=='__main__':
    for i in [*range(18468,18476),*range(19907,19915),*range(32226,32236),*range(28743,29203)]: print(i,text[i])
