"""Possible routes on actual paths, hand-placed vertices in original pixels.
Straight segments interpolate uncertain curves. No time labels were observed."""
from nib import draw,Image,ImageDraw,page,np,write,product
routes={
 '80r':((237,476,410,602),[
 [(282,595),(284,561),(287,534),(286,515),(289,503),(278,508),(265,514),(273,516),(286,517),(320,518),(345,516),(363,513),(381,509),(393,500),(397,493),(395,485),(391,482),(386,483),(383,490),(382,503),(381,509),(380,521),(378,530),(366,535),(352,538),(324,536),(287,534),(266,536),(253,538),(249,540),(248,548),(250,552),(256,557),(263,557)]],[2,4,12,20,26]),
 '26r':((1164,488,1258,567),[
 [(1198,560),(1202,548),(1203,540),(1204,532),(1205,518),(1206,502),(1195,507),(1183,515),(1193,517),(1205,518),(1219,519),(1233,514),(1245,507),(1240,502),(1234,498),(1228,497),(1223,499),(1220,504),(1219,519),(1216,540),(1215,552),(1223,550)],
 [(1181,555),(1173,556),(1170,552),(1171,547),(1179,542),(1185,540),(1203,540),(1216,540),(1234,541),(1246,541),(1237,545),(1233,551),(1233,556),(1243,555)]],[2,5,10,18,19]),
 '106r':((196,208,334,412),[
 [(260,292),(267,304),(274,326),(277,333),(280,328),(284,308),(280,289),(294,291),(309,285),(322,279),(291,274),(281,271)],
 [(277,333),(277,340),(272,351),(265,359),(256,368),(249,377),(244,388),(240,402)],
 [(246,267),(252,237),(257,224),(266,216),(263,242),(260,264)],
 [(244,268),(228,260),(215,245),(250,258)],
 [(244,278),(222,291),(210,306),(225,304),(247,295)],
 [(245,294),(241,317),(238,339),(243,334),(260,294)],
 [(262,263),(301,239),(293,255),(277,272)]],[3,6,9])}
def reverse_split(paths,cuts):
 p=paths[0];b=[0,*cuts,len(p)-1]
 return [q[::-1] for q in paths[1:]][::-1]+[p[l:r+1][::-1] for l,r in reversed(list(zip(b,b[1:])))]
def main():
 table=[]; out=Image.new('RGB',(1410,1500),'white'); d=ImageDraw.Draw(out)
 def label(x,y,t,k=19): d.text((x,y),t,'#20313a',font_size=k)
 label(20,14,'Several routes through the same ink',30)
 for i,t in enumerate(['Yale detail','Proposed paths','Split and reversed','One simulated impression']):label(22+347*i,72,t,20)
 for j,(f,(box,paths,cuts)) in enumerate(routes.items()):
  x,y,u,v=box;sz=(u-x,v-y);h=118+[0,332,703][j];k=min(323/sz[0],(550 if j==2 else 298)/sz[1])
  w=int(sz[0]*k);ht=int(sz[1]*k)
  im=page(f).crop(box).resize((w,ht))
  label(22,h,f'{f}   ({x},{y}) to ({u},{v})',17)
  label(369,h,f'{len(paths)} possible continuous paths' if len(paths)>1 else '1 possible continuous path',17)
  variants=[paths,reverse_split(paths,cuts)]
  label(716,h,f'{len(variants[1])} pieces',17);label(1063,h,'Identical in the static model',17)
  h+=31;out.paste(im,(20,h));masks=[]
  for i,q in enumerate(variants):
   pp=[[(a-x,b-y) for a,b in p] for p in q]
   tile=Image.blend(im,Image.new('RGB',im.size,'white'),.5)
   pen=ImageDraw.Draw(tile)
   for n,p in enumerate(pp):
    c=['#145f85','#9c253e','#125b3b','#7a3d8d','#bb5113'][n%5]
    pen.line([(int(a*k),int(b*k)) for a,b in p],fill=c,width=3)
    a,b=p[0];pen.ellipse((a*k-4,b*k-4,a*k+4,b*k+4),fill=c)
   out.paste(tile,(367+i*347,h))
   masks.append([draw(pp,ang,s,sz) for ang,s in product([0,45,90,135],[0,1])])
  for (ang,s),a,b in zip(product([0,45,90,135],[0,1]),*masks):
   table.append(dict(folio=f,angle=ang,spread=s,paths=len(paths),pieces=len(variants[1]),different_pixels=int(np.sum(a!=b))))
  out.paste(Image.fromarray(np.uint8(250-masks[0][6]*190)).resize((w,ht)),(1061,h))
 label(20,1415,'Dots are hypothetical starts. Lines bridge weak or missing stretches. Colours distinguish adjacent pieces, not materials.',18)
 label(20,1450,'The last column shows only the modelled paths at 135 degrees. The red centre and neighbouring strokes are omitted.',18)
 out.save('routes.png');write('routes',table)
if __name__=='__main__':main()
