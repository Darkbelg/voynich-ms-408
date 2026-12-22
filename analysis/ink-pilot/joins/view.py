from PIL import Image,ImageDraw
import csv
rows={r['id']:r for r in csv.DictReader(open('../pilot.csv'))}
def overview():
    out=Image.new('RGB',(1400,4*355),'white')
    d=ImageDraw.Draw(out)
    for i,(id,r) in enumerate(rows.items()):
        p=Image.open('../'+r['overview'])
        w,h=p.size
        p.thumbnail((274,327))
        x=i//4*280
        y=i%4*355
        out.paste(p,(x,y+20))
        d.text((x,y),id,fill='black')
        d.rectangle([x+int(r['x0'])*p.width/int(r['panel_x1']),20+y+int(r['y0'])*p.height/int(r['panel_y1']),x+int(r['x1'])*p.width/int(r['panel_x1']),20+y+int(r['y1'])*p.height/int(r['panel_y1'])],outline='red')
    out.save('overview.jpg',quality=90)
if __name__=='__main__':overview()
