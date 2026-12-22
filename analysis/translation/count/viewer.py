from diagram import *
def write():
    source={r['file']:r for r in rows(ROOT/'analysis/sky/scan-126/crops/coordinates.csv')}
    angles={int(r['segment']):int(r['ccw']) for r in rows(ROOT/'analysis/grounding/frequency/sky-register.tsv') if r['scan']=='126' and r['site']=='' and r['ccw']}
    from PIL import Image
    image=Image.open(ROOT/'images/126_69v_and_70r_1006199.tif')
    data=[];details=[]
    (D/'plates').mkdir(exist_ok=True)
    for r in rows(D/'circle.tsv'):
        pic=source[r['crop']]
        path=D/'plates'/r['crop']
        p=image.crop(tuple(int(pic[k]) for k in ('x0','y0','x1_exclusive','y1_exclusive'))).convert('RGB')
        p.save(path)
        assert Image.open(path).tobytes()==p.tobytes()
        details.append(dict(pic,source='../../../images/'+Path(pic['source']).name,recreated='plates/'+r['crop'],current_sha256=hashlib.sha256(path.read_bytes()).hexdigest()))
        x,y,X,Y=map(int,r['box'].split())
        cx=(x+X)/2-int(pic['x0']);cy=(y+Y)/2-int(pic['y0'])
        data.append(dict(r,x=cx,y=cy,angle=angles[int(r['seg'])]))
    # Historical texts are ledgers separate from the labels. Never emit a translation of the latter.
    out('spokes',details)
    models={}
    for title,f in [('Kankaf','stations-d/stations'),('Pliny','stations-a/pliny'),('India','stations-a/stations'),
                    ('Stars','stations-c/stations'),('Agrippa','stations-b/readings')]:
        models[title]=list(rows(HERE/(f+'.tsv')))
    models['KankafWindows']=list(rows(HERE/'stations-d/evidence.tsv'))
    (D/'data.js').write_text('const spokes='+json.dumps(data,ensure_ascii=False)+'\nconst ledgers='+json.dumps(models,ensure_ascii=False)+'\n')
if __name__=='__main__':write()
