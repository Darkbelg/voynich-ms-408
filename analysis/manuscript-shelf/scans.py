"""Public image endpoints, always indexed by manifest order starting at 1."""
from acquire import D,ORIG,run,get,PENN
import json,sys
def canvases(book):
    b=json.load((ORIG/book/'manifest.json').open())
    if 'items' in b:
        for i,c in enumerate(b['items'],1):
            yield i,c['label']['en'][0],c['items'][0]['items'][0]['body']['id']
    else:
        for i,c in enumerate(b['sequences'][0]['canvases'],1):
            yield i,c['label'],c['images'][0]['resource']['service']['@id']
def pages(book,width=None,limit=None):
    rows=[]
    for i,_,url in canvases(book):
        if width:url+=f'/full/{width},/0/default.jpg'
        rows.append((f'{book}/{i:04d}.jpg',url,30,1))
        if i==limit:break
    return rows
def archive(book):
    names=[f for f in json.load((ORIG/book/'ia.json').open())['files'] if f.get('format')=='Image Container PDF' and f['name']==book+'.pdf']
    if len(names)!=1:raise ValueError(book)
    name=names[0]['name']
    return (book+'/'+name,'https://archive.org/download/'+book+'/'+name,240,1)
if __name__=='__main__':
    arg=sys.argv[1]
    if arg=='oxford':run(pages('canon408','1200')+pages('bodl130','1200'),3);sys.exit()
    if arg=='test':
        run([archive('ljs419')]+pages('sloane4016',limit=3)+pages('bodl130','1200',2)+pages('canon408','1200',2),4)
    elif arg=='pdf':run([archive(b) for b in sys.argv[2:]],2)
    else:run(pages(arg,*sys.argv[2:]),3)
