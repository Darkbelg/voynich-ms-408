from PIL import Image
from pathlib import Path
src=Image.open('../../../images/082_41v_1006155.tif')
src.crop((1100,310,2300,1700)).save('upper.png')
for path,box,out in [('originals/m652.005r.jpg',(184,60,449,396),'morgan-crop.png'),('../../../images/082_41v_1006155.tif',(320,300,2750,3580),'voynich-crop.png')]:
 im=Image.open(path).crop(box)
 im.thumbnail((680,850))
 im.save(out)
Image.open('../../reproductive-tests/visual-interpretation/originals/monkshood.avif').save('photo.png')
