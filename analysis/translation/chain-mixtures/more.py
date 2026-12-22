from pathlib import Path
import subprocess
here=Path(__file__).parent.resolve()
orig=here.parents[1]
for base,path,pages,size in [('Lylye',orig/'recipe-parallels/english/originals/ingredients.pdf',(20,21,83,84,97),1060),('',orig/'reproductive-tests/05-recipes/second/originals/leechdomswortcun02cock.pdf',(120,121,364,365),1250)]:
 for page in pages:
  subprocess.run(['pdftoppm','-singlefile','-scale-to',str(size),'-png','-f',str(page),'-l',str(page),path,here/(base+str(page))],check=True)
