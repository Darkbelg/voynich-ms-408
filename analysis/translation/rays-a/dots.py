"""Coordinates are manual estimates placed on a 2x nearest-neighbour detail grid."""
from PIL import Image
from evidence import D,arches,tips,math,write,coords
im=Image.open(D/'centre.png')
centres={}
for parity,name in [(0,'trace-review.png'),(1,'blanks.png')]:
    out=Image.new("RGB",(1220,1020),"white")
    for i,r in enumerate(arches):
        if r[0]%2!=parity:continue
        k=i//2; theta=.5*(r[4]+r[5]); rad=269 if 4<=k<12 else 280
        ox,oy=coords(theta,rad);x,y=ox-3557,oy-1213
        centres[r[0]]=(ox,oy)
        out.paste(im.crop((x-48,y-48,x+48,y+48)).resize((192,192),Image.Resampling.NEAREST),((k%6)*203, (k//6)*203))
    out.save(D/name)
# Read left-to-right, top-to-bottom. Each pair is a point in the full 1220 x 1020 montage.
picked=[
[(106,75),(99,105)],[(306,99),(292,133)],[(504,109),(481,138)],
[(706,116),(668,134)],[(916,98),(879,125)],[(1113,99),(1075,111)],
[(110,307),(87,302),(58,303)],[(313,309),(283,301),(256,299)],
[(514,316),(489,298),(461,282)],[(690,289),(665,274)],[(902,291),(876,278)],
[(1111,309),(1096,275)],[(91,498),(77,471)],[(301,505),(295,473)],[(515,515),(515,482)],
[(690,541),(710,513),(719,478)],[(877,540),(893,516),(916,485)],[(1098,524),(1116,502)],
[(58,723),(85,704)],[(262,722),(295,707)],[(452,704),(495,690)],[(674,693),(700,695),(730,714)],
[(899,688),(926,711)],[(1103,694),(1124,722)],[(81,887),(101,909),(118,931)],
[(290,887),(308,919),(325,945)],[(497,896),(517,929)],[(710,909),(715,934)],[(912,893),(909,931)]]
marks=[];sectors=([0]*6)
for k,cell in enumerate(picked):
    n=2*(k+1)
    assert len(cell)==int(arches[n-1][-1][0]),(n,cell)
    cx,cy=centres[n]
    for j,(u,v) in enumerate(cell,1):
        tx,ty=u-(k%6)*203,v-(k//6)*203
        assert 0<=tx<192 and 0<=ty<192
        x,y=cx-48+tx//2,cy-48+ty//2
        a=math.degrees(math.atan2(x-4067,1723-y))%360
        r=math.hypot(x-4067,y-1723)
        tips_deg=[math.degrees(math.atan2(x0-4067,1723-y0))%360 for x0,y0 in tips]
        sector=sum(a>t for t in tips_deg)%6+1
        sectors[sector-1]+=1
        marks.append([n,j,x,y,u,v,round(a,2),round(r),sector,round(min(abs((a-t+180)%360-180) for t in tips_deg),2)])
        if not (arches[n-1][4]-2<=a<=arches[n-1][5]+2 or n==58 and a<3):
            print('recheck',n,tx,ty,round(a,2))
print('sectors',sectors)
write('traces.tsv','arch dash x y grid_x grid_y deg radius sector nearest_tip_degrees',marks)
# Change both bounding directions independently. The ranges cannot be combined arbitrarily.
tests=[]
for delta in [0,1,2,3]:
    for j in range(6):
        a,b=tips_deg[j-1],tips_deg[j]
        if b<a:b+=360
        pos=[r[6]+d for r in marks for d in (-360,0,360)]
        tests.append([j+1,delta,sum(a+delta<p<b-delta for p in pos),sum(a-delta<p<b+delta for p in pos)])
write('sensitivity.tsv','sector deviation_degrees minimum maximum',tests)
