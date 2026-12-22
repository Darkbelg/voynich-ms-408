from archive import *
import re
def download(pair):
 name,identifier,page=pair
 src=f'{name}/{page:03d}.html'
 metadata=save(src,f'https://ica.themorgan.org/manuscript/page/{page}/{identifier}',morg)
 if not metadata:return
 html=metadata.read_text(errors='replace')
 image_url='https://'+re.search(r'ZOOMIMAGE" content="https?://([^"]+)',html)[1]
 save(f'{name}/{image_url.split("/")[-1]}',image_url,morg,src)
if __name__=='__main__':
 pairs=[(name,identifier,i) for name,identifier,n in [('m355','112380',15),('m873','159345',187)] for i in range(1,n+1)]
 with concurrent.futures.ThreadPoolExecutor(3) as ex: list(ex.map(download,pairs))
