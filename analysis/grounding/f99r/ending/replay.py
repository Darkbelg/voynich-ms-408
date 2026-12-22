"""Reproduce the original locked test on its original display files in isolation."""
import gzip
from pathlib import Path
import shutil
import subprocess
import tempfile

here = Path(__file__).resolve().parent
study = here.parents[1]
with tempfile.TemporaryDirectory(dir=study.parents[1]) as tmp:
    root = Path(tmp)
    (root/'index.csv').symlink_to(study.parents[1]/'index.csv')
    work = root/'analysis/grounding'
    shutil.copytree(study, work, ignore=shutil.ignore_patterns('f99r', '__pycache__'))
    (work.parent/'dictionary').symlink_to(study.parent/'dictionary')
    book = work.parent/'parallel'
    book.mkdir()
    for name in ['data', 'parts.js']:
        (book/name).symlink_to(study.parent/'parallel'/name)
    for name in ['book.js', 'viewer.js']:
        (book/name).write_bytes(gzip.decompress((here/'previous'/(name+'.gz')).read_bytes()))
    subprocess.run(['sha256sum','-c','--quiet','evidence.sha256'], cwd=work, check=True)
    subprocess.run(['python3','evaluate.py'], cwd=work, check=True)
    subprocess.run(['sha256sum','-c','--quiet','evidence.sha256'], cwd=work, check=True)
    print('Original locked evaluation reproduced.')
