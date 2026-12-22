from inventory import *
from concurrent.futures import ThreadPoolExecutor
def convert(src):
    dest=src.with_suffix('.png')
    subprocess.run(['vips','resize',src,dest,'1.8','--kernel','linear'],env=dict(os.environ,VIPS_CONCURRENCY='1'),check=True)
    assert dest.stat().st_size>10000
    src.unlink()
with ThreadPoolExecutor(5) as pool:list(pool.map(convert,sorted(Path('plates').glob('*.ppm'))))
print(len(list(Path('plates').glob('*.png'))),'finished',flush=True)
