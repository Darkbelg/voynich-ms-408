"""Reproduce the details linked in the notes and the first pass, without contrast changes."""
from PIL import Image
from pathlib import Path

Path("derived").mkdir(exist_ok=True)
for page, name, box, zoom in (
    ("f2v", "text", (600, 375, 1730, 1500), 1),
    ("f1v", "last-s", (700, 1278, 1000, 1520), 1),
    ("f20v-3200", "f20v-line5", (2190, 1185, 2430, 1325), 2),
    ("f20v-3200", "f20v-line12", (1915, 2190, 2535, 2370), 2),
):
    with Image.open(f"originals/{page}.jpg") as scan:
        detail = scan.crop(box)
        if zoom > 1:
            detail = detail.resize((detail.width * zoom, detail.height * zoom))
        detail.save(f"derived/{name}.png")
