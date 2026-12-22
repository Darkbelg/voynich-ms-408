"""Re-use the first shelf study's screening algorithm without changing its inputs or output."""
from pathlib import Path
import sys
D = Path(__file__).resolve().parent
sys.path.insert(0,str(D.parents[1]/'shelf-study/matrix'))
import screen
screen.OUT=D
books=[x for x in screen.rows(D.parent/'inputs/catalogue.tsv') if x['added']=='2026-12-22']
screen.BOOKS=[x['id'] for x in books]
screen.P=[x for x in screen.rows(D.parent/'inputs/views.tsv') if x['id'] in screen.BOOKS]
assert len(screen.P)==2517 and len(books)==13
# Give the illustrated herbal the same multi-picture search as Sloane.
original=screen.prepare
def prepare(q):
    if q>=len(screen.Y):
        row=screen.P[q-len(screen.Y)]
        if row['id']=='mejce2xx':
            row['id']='sloane4016'
            try: return original(q)
            finally: row['id']='mejce2xx'
    return original(q)
screen.prepare=prepare
if __name__=='__main__':screen.report(*screen.evaluate())
