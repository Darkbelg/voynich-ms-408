from PIL import Image
im=Image.open("originals/28v.jpg")
for i,(y1,y2) in enumerate([(330,1100),(1090,1570),(1590,2460),(2450,3230),(3220,4110),(4045,4800)],1):
    im.crop((738,y1,3920,y2)).resize((1910,round((y2-y1)*0.6))).save(f"derived/block{i}.png")
