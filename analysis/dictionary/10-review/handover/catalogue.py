"""Reproduce the reference sheets for the independent page checks."""
import json
import tempfile
from pathlib import Path
from PIL import Image
from packet import original, references
from show_ink import sheet
from indexing import VISUAL, read_passage

# These are specific cover images chosen by the editor by eye. Use the same
# selection for every page, irrespective of the content of its draft.
EXAMPLES = [
    3600505,3600605,3600606,3600607,3600704,3600708,3000204,3000305,
    3000603,3001005,3001102,2400601,2400602,2400201,2600105,2600403,
    8000103,8000603,8000804,8001604,10200104,10200106,10200203,10200206,
    10201302,10600205,10600402,10600801,3500905,4500508,
    19200308,19200605,19200907,19201306,19202703,19400508,19400707,
    19400709,19401603,19401605,19402204,18600703,18600805,18601308,
    18601611,18601709,18602703,18603708,18700804,18701906,18703403,
    20001307,20003303,20300601,20300607,20300906,20301003,20301007,
    20301608,20301701,20302305,20302610,20302908,20303806,
    15100307,15100508,15100604,15200201,15202203,15203203,15401808,
    15402305,15700607,15701402,15701407,15702105,15707002,13501103,
    13501401,13501802,13502701,13503707,13504403,13507210,13507409,
    13507508,13700409,13701010,13702507,13703107,13703504,
    500901,502802,503307,503504,600704,600802,601102,700406,700703,
    901301,1001805,1500802,1501403,1501602,2100604,2300107,2500508,
    2700104,2701205,4600301,4602002,8300202,8300203,8301001,8301203,
    8302301,8302403,8500404,8500414,8800108,8900405,8901005,8901103,
    13803311,13804004,13901709,13902003,13902103,13903302,13904101,
    13905101,13905108,14001607,14500308,14501504,14501708,14504208,
    12500206,12502804,12502901,12503503,12503802,12700102,12702802,
    12800103,12800501,12800605,15901303,15901506,16600506,16801702,
]

def extra(folder):
    refs = {}
    data = json.loads((VISUAL/'index.json').read_text())
    for scan in dict.fromkeys(k//100000 for k in EXAMPLES):
        w,h = original(scan).size
        data['scans'] = {str(scan):dict(width=w,height=h)}
        lines, runs = read_passage(VISUAL/'readings'/f'{scan:03d}.txt',data)
        boxes = {f[0]:f[2] for line in lines for f in line['forms']}
        orders = {int(k):v for line in lines for k,v in line.get('memberOrder',{}).items()}
        angles = {int(k):v for line in lines for k,v in line.get('rotations',{}).items()}
        for k,a,b,*_,name in runs:
            if k in EXAMPLES:
                if name != f'Word {k}':
                    raise ValueError(f'Update reference {k}, now {name}')
                x,y,r,d = zip(*(boxes[j] for j in orders.get(k,range(a,b+1))))
                refs[k] = (name,scan,[min(x),min(y),max(r),max(d)],angles.get(k))
    for i in range(0,len(EXAMPLES),32):
        sheet([refs[k] for k in EXAMPLES[i:i+32]],4,285,123).save(folder/f'words{5+i//32}.png')

if __name__ == '__main__':
    folder = Path(tempfile.mkdtemp(prefix='ms408-covers-'))
    print(folder,flush=True)
    extra(folder)
    references(folder)
    for j in range(1,5):
        (folder/f'ink-words{j}.png').rename(folder/f'words{j}.png')
    with Image.open(folder/'ink-ref.png') as im:
        im.crop((0,0,880,1155)).save(folder/'signs.png')
