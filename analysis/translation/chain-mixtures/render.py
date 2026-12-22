from pathlib import Path
import subprocess
here=Path(__file__).parent.resolve()
orig=here.parents[1]/'reproductive-tests/05-recipes/second/originals/leechdomswortcun02cock.pdf'
for page in (130,131,132,133,158,159,186,187,434,438,446,455,462):
 subprocess.run(['pdftoppm','-singlefile','-scale-to','1540','-png','-f',str(page),'-l',str(page),orig,here/str(page)],check=True)
