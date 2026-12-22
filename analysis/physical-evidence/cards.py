from windows import *
with open('probes.psv') as f: probes=list(csv.DictReader(f,delimiter='|'))
def targets(letter):return [r for r in probes if r['id']==letter]
def draw(letter,im,out):
    card=Image.new('RGB',(1200,600),'#252525')
    for j,r in enumerate(targets(letter)):
        x=int(r['x']);y=int(r['y']);s=im.width/W
        a=j%4*300;b=j//4*300
        tile=im.crop(tuple(round(k*s) for k in (x-55,y-55,x+55,y+55)))
        card.paste(tile.resize((274,274)),(a+13,b+13))
        d=ImageDraw.Draw(card)
        d.text((a+1,b+1),str(j+1),'white')
        for k in (1,288):
            d.line((a+150,b+k,a+150,b+k+11),'yellow',2)
            d.line((a+k,b+150,a+k+11,b+150),'yellow',2)
    card.save(out)
if __name__=='__main__':
    rows=[]
    for r in windows:
        l=r['id']
        draw(l,Image.open('Y/'+l+'.png'),'Y/'+l+'-cards.png')
        for j,t in enumerate(targets(l)):
            rows.append(dict(probe=l+str(j+1),folio=r['folio'],order=r['yale'],X=int(r['x'])+int(t['x']),Y=int(r['y'])+int(t['y']),kind=t['kind'],question=t['question']))
    write('locations.csv',rows)
