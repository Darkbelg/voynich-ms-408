"""Reproduce the local reading aids only. Run inside cases/paired."""
from PIL import Image, ImageEnhance
regions={
'read':[(180,1218,980,1418),(220,30,1250,252),(220,223,1250,453),(220,434,1250,686)],
'detail':[(236,1296,840,1418),(295,30,1080,87),(778,226,1168,305),(280,384,688,505),(592,532,1125,671)],
'check':[(245,134,686,259),(643,137,1120,237),(264,297,854,397),(281,447,788,559),(784,357,1230,475)],
'z':[(273,76,1082,143),(263,236,851,301),(288,593,954,679),(620,387,828,454)]}
for group,rects in regions.items():
    for index,box in enumerate(rects):
        folio='114v' if box[1]>1000 else '115r'
        factor=2 if group=='read' else 3
        im=Image.open('originals/'+folio+'.jpg').crop(box)
        im=im.resize((im.width*factor,im.height*factor))
        if factor==3:
            im=ImageEnhance.Contrast(im).enhance(1.45)
        im.save(f'derived/{group}{index}.png')
