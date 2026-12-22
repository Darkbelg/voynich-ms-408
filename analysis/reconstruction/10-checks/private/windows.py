from plates import *
from datetime import datetime
# left edge and approximate row centre from the orientation sheet
starts = {7:(380,600),8:(620,530),21:(370,530),22:(950,540),33:(350,550),34:(820,730),59:(380,570),60:(750,530),69:(480,620),70:(870,640),79:(320,890),80:(500,540),87:(360,460),88:(910,520),109:(300,480),110:(870,480),111:(350,540),112:(850,520),139:(470,600),140:(770,940),147:(440,830),148:(820,440),173:(320,410),174:(560,470),187:(300,450),188:(420,240),189:(350,260),190:(480,300)}
root=Path('../../../..')
index=list(csv.DictReader(open(root/'index.csv')))
assert list(starts)==[int(r['scan']) for r in csv.DictReader(open('../split.csv')) if r['split']=='test']
with open('sources.csv','w') as f,open('packet/fields.tsv','w') as g:
    w=csv.writer(f)
    w.writerow(['id','scan','folio','local_from_private','url','institution','image_id','local_mtime_date','sha256','left','top','right','bottom','target_left','target_right','approx_y'])
    t=csv.writer(g,delimiter='\t')
    t.writerow(['id','from_x','to_x','near_y'])
    for s,(x,y) in starts.items():
        row=index[s-1]
        src=root/row['file']
        im=Image.open(src).convert('RGB')
        fields=[(f'{s:03}',x-70,x+410,y)]
        if s==139: fields.append(('139b',260,620,240))
        if s==140: fields.append(('140b',730,1200,220))
        for name,a,b,c in fields:
            box=(a-150,max(c-200,0),b+240,c+270)
            plate(im,'packet/'+name,box,2)
            w.writerow([name,s,row['yale_label'],src,row['yale_original_url'],'Yale University Library, Beinecke MS 408',row['image_id'],datetime.fromtimestamp(src.stat().st_mtime).date(),row['sha256'],*box,a,b,c])
            t.writerow([name,a,b,c])
