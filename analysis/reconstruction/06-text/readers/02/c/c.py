exec(open('../b/b.py').read().split('v=Image')[0])
b=a.crop((l,220,r,740));b.save(n+'d.png');d=ImageDraw.Draw(b)
for x in range(400,r,100):
 for j in range(300,740,100):d.text((x-l,j-220),str(x) if x!=700 else str(j),'blue')
b.save(n+'.png')
with open('notes.md','a') as f:print(f'\n## {n}\n\n../{n}c.png full (0,0,{w},{h}), {n}d.png native ({l},220,{r},740), {n}.png labelled. Outside this sample y0:220,740:{h}, x0:{l} and {r}:{w} and everything outside row windows within crop.\n',file=f)
