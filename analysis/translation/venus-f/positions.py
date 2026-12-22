from views import *
assert hashlib.sha256((H/'first.tsv').read_bytes()).hexdigest()==(H/'first.sha256').read_text().split()[0]
p=ROOT/'analysis/dictionary/10-review/visual/symbols/current'
def tab(name):
    with (p/(name+'.tsv')).open() as f:
        return [r for r in csv.DictReader(f,delimiter='\t') if r.get('scan','121')=='121']
def write(name,rows):
    with (H/(name+'.tsv')).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0],delimiter='\t',lineterminator='\n')
        w.writeheader();w.writerows(rows)
loc=tab('locations')
words=tab('words')
held=tab('held')
key=tab('key')
a=list(csv.DictReader((H/'first.tsv').open(),delimiter='\t'))
def project(r,k):
    x,y,u,v=map(int,r['box'].split())
    return shown(k,(x+u)/2,(y+v)/2)
segs=[84,88,92,96,100,104,108,112,117,122,126,130]
if __name__=='__main__':
    img=original()
    selected=[(1,331,581,377,642),(4,360,597,421,648),(5,345,530,391,591),(5,452,545,529,621),(11,287,578,346,657),(12,505,474,566,546)]
    photo=Image.new('RGB',(1260,910),'white')
    d=ImageDraw.Draw(photo)
    for i,(k,x0,y0,x1,y1) in enumerate(selected):
        im=margins(rotated(img,k),k).crop((40+x0,30+y0,40+x1,30+y1))
        x=i%3*420
        y=i//3*455
        d.text((x+10,y+6),f'S{k:02}   x{x0}-{x1}   y{y0}-{y1}',fill='black')
        photo.paste(im.resize((im.width*5,im.height*5),Image.Resampling.NEAREST),(x+10,y+26))
    photo.save(H/'checks.png')
from statistics import median
from html import escape
if __name__=='__main__':
    from PIL import ImageFont
    panel=img.crop((cx-1260,cy-1260,cx+1260,cy+1260)).resize((1260,1260),Image.Resampling.LANCZOS)
    d=ImageDraw.Draw(panel)
    font=ImageFont.truetype("DejaVuSans-Bold.ttf",20)
    for k in range(1,13):
        x,y=yale(k,360,61)
        x,y=(x-cx)//2+630,(y-cy)//2+630
        d.ellipse((x-19,y-19,x+19,y+19),fill='#263932')
        d.text((x,y),f'{k}',fill='white',font=font,anchor='mm')
    panel.save(H/'map.jpg',quality=91,subsampling=0)
    rows=[]; extracted=[]; inner=[]
    m=['''<!doctype html><meta charset="utf-8"><title>Right wheel · f67r</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>body{margin:auto;max-width:1060px;font:1rem/1.48 system-ui;color:#222;background:#f9f8f2}main{padding:1.5rem}section{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,385px),1fr));gap:18px}article{padding:.75rem;background:white;border-top:3px solid #38645b}article.continuation{border-color:#ad7043}img{width:100%;height:auto}h1,h2{font-family:Georgia,serif}h2{font-size:1.3rem}a{color:#2c5369}.meta{color:#555;font-size:.95rem}</style><main>
<h1>Right wheel on f67r</h1>
<p>Clockwise from just left of the top. Exterior above, centre below. Each picture includes the adjacent text and both sides of the face. The row being assessed is the lowest brown line <em>above</em> the face in these views. Rulers show local pixels. Open a picture to enlarge.</p>
<p><a href="README.md">Observations</a> · <a href="layout.tsv">Measurements</a> · <a href="positions.tsv">Ink positions</a> · <a href="../../../images/121_67r_1006194.tif">Yale TIFF</a> · <a href="https://collections.library.yale.edu/download/tiff/1006194">Original</a></p><a href="map.jpg"><img style="display:block;max-width:560px;margin:1rem auto" src="map.jpg" alt="Clockwise sector numbering"></a><section>''']
    for k,r in enumerate(a,1):
        segment=segs[k-1]
        earlier=list(map(int,r['earlier_low_rows'].split()))
        if k==9:earlier.append(477) # Omitted 3rd centre in first.tsv. The independent description counts all three.
        x0,x1,y,fx,fy,ft=[int(r[t]) for t in ['last_left','last_right','last_low_y','face_x','face_y','face_top']]
        cadence=median([j-i for i,j in zip(earlier,earlier[1:])])
        step=y-earlier[-1]
        body=lambda v: int(v['segment'])
        near=[v for v in loc if body(v)==segment]
        inside=[v for v in loc if body(v)==segment+1]
        outside=[v for v in loc if segment-len(earlier)<=body(v)<segment]
        groups=[v for v in words if body(v)==segment]
        assert len(set(v['segment'] for v in outside))==len(earlier)
        assert all(abs(project(v,k)[1]-y)<80 for v in near)
        assert all(v['code'] in {q['code'] for q in key} or v['ink'] in {q['ink'] for q in held} for v in near)
        for v in near:
            w=next(u for u in groups if u['word']==v['word'])
            extracted.append(dict(sector=k,**v,before=w['before'],after=w['after'],rotation=w['rotation']))
        for v in inside:inner.append(dict(sector=k,**v))
        xs,ys,us,vs=zip(*[list(map(int,u['box'].split())) for u in near])
        box=' '.join(map(str,(min(xs),min(ys),max(us),max(vs))))
        face_x,face_y=yale(k,fx,fy)
        dx=round((x0+x1)/2-fx)
        rows.append(dict(sector=k,clockwise_degrees=angles[k-1]%360,folio='f67r',scan=121,last_segment=segment,ink_start=near[0]['ink'],ink_end=near[-1]['ink'],box=box,inner_start=inside[0]['ink'],inner_end=inside[-1]['ink'],face_x=face_x,face_y=face_y,earlier_centres=' '.join(map(str,earlier)),last_centre=y,ordinary_step=cadence,last_step=step,ratio=round(step/cadence,2),to_near_face_edge=ft-y,to_face_centre=fy-y,width=x1-x0,midpoint_dx=dx,call=r['call'],strength=r['strength']))
        path=f's{k:02}.jpg'
        margins(rotated(img,k),k).save(H/path,quality=95,subsampling=0)
        call='Separate line likely' if r['call']=='separate' else 'Paragraph ending likely'
        m.append(f'''<article class="{r['call']}" id="s{k}"><h2>{k:02} · {call}</h2><a href="{path}"><img width="800" height="905" loading="lazy" src="{path}" alt="Sector {k} with neighbouring rows"></a>
<p class="meta">Ink <a href="../../parallel/index.html?lines#121/2/{near[0]['ink']}">{near[0]['ink']}</a> to {near[-1]['ink']} · TIFF box {box}</p>
<p>At y {y} the step from the previous row is about {step} px. The face centre lies {fy-y} px farther inward.</p><p>{escape(r['layout'])}</p></article>''')
    write('layout',rows);write('positions',extracted);write('inside',inner)
    (H/'index.html').write_text('\n'.join(m+['</section></main>\n']))
    print(len(extracted),len(inner))
