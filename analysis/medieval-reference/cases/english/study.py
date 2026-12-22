from PIL import Image
im=Image.open('derived/4r.png')
blocks=[(1560,1830,3450,2250),(3400,2100,4800,2460),(3550,2500,4690,2900),(1860,3320,3650,3680),(2630,3930,4520,4290),(3110,4300,4770,4650)]
for j,box in enumerate(blocks):
 im.crop(box).save(f'derived/spot{j}.png')
im.crop((665,5190,2750,5890)).save('derived/gr.png')
for i,box in [(8,(630,635,1190,847)),(10,(510,1010,1180,1208))]:
 a=Image.open(f'originals/p{i:02}.jpg')
 a.crop(box).resize((2*(box[2]-box[0]),2*(box[3]-box[1]))).save(f'derived/parallel{i}.png')
