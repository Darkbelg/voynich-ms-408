"""Follow optional image slots in the Morgan's records, stopping at first vacant slot."""
from archive import *
import re
def download(src):
 h=src.read_text(errors='replace')
 slots=re.findall(r"img src='(icaimages/[^']+\.jpg)' onerror",h)
 for slot in slots:
  name=f'{src.parent.stem}/{slot.split("/")[-1]}'
  if not save(name,'https://ica.themorgan.org/'+slot,morg,str(src),1):
   break
if __name__=='__main__':
 pairs=sorted(Path('originals').glob('m*/[0-9][0-9][0-9].html'))
 with concurrent.futures.ThreadPoolExecutor(4) as ex: list(ex.map(download,pairs))
