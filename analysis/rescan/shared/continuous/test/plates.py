"""Coordinates on the original Yale colour images, preserving the original files."""
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
here=Path(__file__).resolve().parent
s=spec_from_file_location('reference',here/'../../plates.py')
mod=module_from_spec(s)
s.loader.exec_module(mod)
for scan,name,box in [
    (191,'107r',(255,360,2115,650)),
    (191,'107r-left',(1110,407,1480,587)),
    (191,'107r-right',(1654,405,2024,585)),
    (187,'105r',(294,990,1374,1690)),
    (187,'105r-top',(500,1064,980,1274)),
    (187,'105r-bottom',(410,1420,890,1630)),
    (24,'11v',(1100,2212,1780,2540)),
    (122,'67v',(3280,2040,3680,2730)),
    (88,'44v',(1205,595,2650,930)),
    (199,'113r',(380,360,1790,660))
]:
    mod.detail(scan,str(here/name),box)
for scan,name,box in [(151,'83r',(290,1050,1000,1300)),(185,'104r',(840,2795,1850,3085)),(187,'105r-row9',(812,942,1412,1202)),(193,'108r',(643,365,1179,625))]:
    mod.detail(scan,str(here/name),box)
