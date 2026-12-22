"""A labelled comparison sheet using only rectangular details from the scans."""
from pathlib import Path
import json
from PIL import Image, ImageDraw, ImageFont
here=Path(__file__).resolve().parent
def sheet():
    data=json.loads((here/'data.js').read_text().split('=',1)[1].strip().rstrip(';'))
    records={r['ink']:r for r in data['records']}
    captions=[
        'Twelve marks inside the band','Four groups of three bars','Three groups of three and a dot',
        'Dots in several loops','Arches between two posts','Hooks above and dots below',
        'A double outline','Two spans sharing a loop','An extra turn around the post',
        'A sweep over another tall sign','Two widely spaced uprights','A return crossing the stem twice'
    ]
    paper='#f9f7f0'
    ink='#173834'
    rust='#924224'
    label=ImageFont.truetype('DejaVuSans.ttf',25)
    title=ImageFont.truetype('LiberationSerif-Regular.ttf',65)
    sub=ImageFont.truetype('DejaVuSans.ttf',23)
    folio=ImageFont.truetype('LiberationSerif-Regular.ttf',43)
    number=ImageFont.truetype('DejaVuSans.ttf',21)
    strong=ImageFont.truetype('DejaVuSans-Bold.ttf',21)
    w,h,margin,gap,caption,top,bottom=638,360,48,30,116,164,72
    for n,name in [(6,'patterns'),(12,'selection')]:
        W,H=2*margin+3*w+2*gap,top+n//3*(h+caption)+bottom
        out=Image.new('RGB',(W,H),paper)
        d=ImageDraw.Draw(out)
        d.text((margin,28),'BEINECKE MS 408    /    YALE UNIVERSITY LIBRARY',font=strong,fill=rust)
        d.text((margin,61),'Dots, stripes and hooks' if n==6 else 'Decorated and extended initials',font=title,fill=ink)
        d.text((W-margin,109),'Ordinary colour photographs',font=label,fill=ink,anchor='rs')
        for i,k in enumerate(data['highlights'][:n]):
            r=records[k]
            x,y=margin+i%3*(w+gap),top+i//3*(h+caption)
            # Match the aspect ratio with a wider crop whenever possible.
            a,b,c,e=map(int,r['focus'].split())
            factor=max((c-a+69)/w,(e-b+34)/h)
            ww,hh=round(w*factor),round(h*factor)
            l=round(a-(ww-c+a)*.42)
            t=round(b-(hh-e+b)*.45)
            with Image.open(here/r['local']) as src:
                rect=(l,t,l+ww,t+hh)
                assert 0<=l<l+ww<=src.width and 0<=t<t+hh<=src.height
                out.paste(src.crop(rect).resize((w,h),Image.Resampling.LANCZOS),(x,y))
            f='f102r' if r['scan']==180 else r['folio']
            d.text((x,y+h+8),f,font=folio,fill=ink)
            d.text((x+w,y+h+44),f"Row {r['row']}   ·   Ink {k}",font=number,fill=rust,anchor='rs')
            d.text((x,y+h+59),captions[i],font=sub,fill=ink)
        d.line((margin,H-70,W-margin,H-70),fill='#b9c9bf',width=2)
        d.text((margin,H-54),'Details shown at different scales. Row and ink numbers follow the MS 408 visual book.',font=sub,fill=ink)
        out.save(here/(name+'.jpg'),quality=96,subsampling=0)
if __name__=='__main__':sheet()
