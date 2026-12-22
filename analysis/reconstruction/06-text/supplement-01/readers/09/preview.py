import sys
from PIL import Image
for i in sys.argv[2:]:
 im=Image.open('../../plates/'+sys.argv[1]+'-'+(i+'.png' if i!='0' else 'overview.jpg'))
 im.thumbnail((1200,740))
 im.save(i+'.png')
