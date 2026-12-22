"""One image per cited PDF page at 122.4 dpi, matching extract.py."""
import csv
import subprocess
from extract import HERE,PDF
from PIL import Image

def render(pages):
    output=HERE/"pages"
    output.mkdir(exist_ok=True)
    for n in sorted(pages):
        folder=output/f"p{int(n):03}"
        if not folder.with_suffix(".jpg").exists():
            subprocess.run(["pdftoppm","-f",str(n),"-l",str(n),"-r","122.4","-jpeg",
                            "-jpegopt","quality=94","-singlefile",PDF,folder],check=True)
        with Image.open(folder.with_suffix(".jpg")) as image:
            assert image.size==(1012,1432),image.size

if __name__=="__main__":
    with (HERE/"figures.tsv").open() as stream:
        render({int(row["pdf_page"]) for row in csv.DictReader(stream,delimiter="\t")
                if row["source"]!="diagram" and row["figure"]!="3.137"})
