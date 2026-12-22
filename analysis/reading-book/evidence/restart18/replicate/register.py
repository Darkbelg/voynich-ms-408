"""Verify sources specific to the study examples."""
from verify import *
import csv,hashlib
def main():
    examples={157040001,198011001,183045001,139029001,144004001,18017001,21011001,140024001,22004001,145030001,185030001}
    with (BOOK.parent/'dictionary/10-review/corpus/sources.csv').open() as f:
        refs={int(t['order']):t for t in csv.DictReader(f)}
    sources=[]
    for w in table(OUT/'extracted.tsv'):
        if w['mode']!='book' or int(w['first']) not in examples:continue
        ref=refs[int(w['scan'])]
        local=BOOK.parents[1]/ref['file']
        with local.open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==ref['sha256']
        sources.append(dict(first=w['first'],last=w['last'],box=w['box'],local=str(local),**ref))
    assert len(sources)==len(examples)
    write(OUT/'sources.tsv',sources)
    for r in sources:
        print(f"| [f{r['yale_label']}]({r['local']}) · [Yale]({r['yale_original_url']}) | {r['first']}–{r['last']} | {r['box']} |")
if __name__=='__main__':main()
