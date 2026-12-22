exec(open('view.py').read().split("if not sys.argv")[0])
for s in sys.argv[1:]:
 a,b,c,e,t,m=map(int,s.split(','))
 grid=(over if m else im).crop((a,b,c,e)).convert('RGBA')
 lay=Image.new('RGBA',grid.size)
 g=ImageDraw.Draw(lay)
 for x in range(0,c-a,50):
  g.line((x,0,x,e-b),fill=(160,0,180,90))
  g.text((x+1,0),str(a+x),fill='purple')
 for y in range(0,e-b,50):
  g.line((0,y,c-a,y),fill=(155,0,175,90))
  g.text((1,y+1),str(b+y),fill='purple')
 Image.alpha_composite(grid,lay).convert('RGB').resize(((c-a)*t,(e-b)*t)).save(s+'.jpg',quality=97)
