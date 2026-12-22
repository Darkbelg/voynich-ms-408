"""Grey copies of the page views of the small drawings."""
from multiprocessing import Pool
from pathlib import Path
from PIL import Image
P = Path(__file__).resolve().parents[1] / 'packets'
def g(p): Image.open(p).convert('L').save(P / 'greycontext' / p.name, quality=86)
if __name__ == '__main__':
    L = sorted((P / 'context').glob('F*.jpg')); 
    with Pool(8) as q: q.map(g, L)
    print(len(L), len(list((P / 'greycontext').glob('*.jpg'))), len(list((P / 'drawings').glob('*.jpg'))), len(list((P / 'grey').glob('F*.jpg'))))
