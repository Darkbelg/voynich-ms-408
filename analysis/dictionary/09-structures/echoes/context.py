import sys
from pathlib import Path
E=Path(__file__).resolve().parent
sys.path.insert(0,str(E.parent/'recuts'))
from context import context
context([(203,970,823,2280,1450),(186,365,2080,1720,2720),(151,700,1560,2090,2300),(194,357,102,1710,702),(194,805,1010,2160,1640)],E)
p=E/'context.csv'
p.write_bytes(p.read_bytes().replace(b'../../../../../images/',b'../../../../images/'))
