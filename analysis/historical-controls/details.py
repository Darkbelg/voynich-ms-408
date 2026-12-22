"""Small unmarked details for the report. Source origins in prepare.py."""
from PIL import Image
for label, plate, box, scale in [
    ('run1','B',(126,36,218,78),4),
    ('run2','B',(630,36,722,78),4),
    ('vowels','B',(510,33,627,77),4),
    ('crossing','C',(1043-550,496-315,1195-550,597-315),3),
    ('plain','C',(1174-550,375-315,1326-550,476-315),3),
    ('compact','A',(435-120,267-120,523-120,329-120),4)
]:
    crop=Image.open('blind/'+plate+'.png').crop(box)
    crop.resize((crop.width*scale,crop.height*scale),Image.Resampling.NEAREST).save(label+'.png')
