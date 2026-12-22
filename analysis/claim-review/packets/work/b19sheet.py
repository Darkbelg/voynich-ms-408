"""b-19: contact sheet of the lower half of the large herbal drawings, to look for other drawn collars with small ovals"""
import csv
from pathlib import Path
from PIL import Image,ImageDraw
Image.MAX_IMAGE_PIXELS=None
R=Path(__file__).resolve().parents[4]
F={int(r['order']):(R/r['file'],r['yale_label']) for r in csv.DictReader(open(R/'index.csv'))}
S=list(range(4,112));n=0
for k in range(0,len(S),18):
    C=Image.new('RGB',(6*420,3*420),'white')
    for j,i in enumerate(S[k:k+18]):
        im=Image.open(F[i][0]).convert('RGB');w,h=im.size;im=im.crop((200,int(h*.5),w-200,int(h*.5)+w-400)).resize((415,415),Image.LANCZOS);ImageDraw.Draw(im).text((5,5),F[i][1],fill='red');C.paste(im,((j%6)*420,(j//6)*420))
    C.save(Path(__file__).parent/f'b-19-sheet{n}.jpg',quality=88);n+=1
