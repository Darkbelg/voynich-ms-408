"""Re-create the numbered contact sheets for the entire Florence sequence."""
from PIL import Image, ImageDraw
from labels import ORIGINALS, PREVIEWS


def sheets():
    PREVIEWS.mkdir(exist_ok=True)
    for start in range(1, 290, 48):
        scans = range(start, min(290, start + 48))
        out = Image.new("RGB", (8 * 182, ((len(scans) + 7) // 8) * 260), "white")
        draw = ImageDraw.Draw(out)
        for j, n in enumerate(scans):
            x, y = j % 8 * 182, j // 8 * 260
            with Image.open(ORIGINALS / f"{n:04}.jpg") as im:
                im.draft("RGB", (180, 240))
                out.paste(im.resize((180, 240)), (x, y))
            draw.text((x + 65, y + 241), str(n), "black")
        out.save(PREVIEWS / f"scans-{start:04}.jpg", quality=90)


if __name__ == "__main__":
    sheets()
