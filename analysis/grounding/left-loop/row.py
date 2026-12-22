from prepare import *
with tempfile.TemporaryDirectory() as work:
 p=Path(work)/'row.v'
 v('crop',base/sources['191']['file'],p,1555,2134,407,112)
 v('resize',p,here/'f107r.png',2)
