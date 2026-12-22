"""Reproduce the two inspection sheets from the full Yale images. No transcription."""
from pathlib import Path
from PIL import Image, ImageDraw
import csv
root = Path(__file__).resolve().parent
points = {
133: (1400, [(695,484,12),(806,538,32),(905,628,49),(980,754,70),(976,895,96),(920,1068,130),(808,1159,150),(650,1212,180),(499,1196,204),(406,1147,221),(313,1029,239),(267,895,263),(286,729,294),(339,631,316),(447,536,331),(544,484,349)]),
134: (1490, [(790,470,0),(909,491,18),(1028,523,40),(1110,596,45),(1174,696,61),(1200,815,83),(1183,948,109),(1108,1098,125),(961,1194,156),(787,1215,184),(632,1152,217),(528,1042,242),(484,919,258),(483,774,284),(536,617,310),(653,525,330)])}
with (root/'locations.csv').open('w',newline='') as f:
 out=csv.writer(f)
 out.writerow(['scan','outer_clockwise','center_x','center_y','crop_half_side_px','rotation_counterclockwise_degrees'])
 for n,(w,pts) in points.items():
    img=Image.open(next((root/'../../../../images').glob(str(n)+'_*')))
    sheet=Image.new('RGB',(800,8*200),'white')
    d=ImageDraw.Draw(sheet)
    for i,(x,y,a) in enumerate(pts):
        x,y = round(x*img.width/w),round(y*img.width/w)
        out.writerow([n,i+1,x,y,220,a])
        sub=img.crop((x-220,y-220,x+220,y+220)).rotate(a,resample=Image.Resampling.BICUBIC)
        u,v=(i//8)*400,(i%8)*200
        sheet.paste(sub.crop((60,132,380,308)),(u+46,v+10))
        d.text((u+10,v+95),str(i+1),fill='black')
    sheet.save(root/(str(n)+'-series.png'))
