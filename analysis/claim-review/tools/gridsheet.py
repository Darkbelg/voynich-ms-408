"""Contact sheet with 10 % grid lines, for placing caption masks. gridsheet.py OUT id=path ..."""
import sys
from PIL import Image, ImageDraw
out, items = sys.argv[1], [a.split('=', 1) for a in sys.argv[2:]]
W, H, n = 560, 760, 4; rows = -(-len(items) // n)
S = Image.new('RGB', (W * n, H * rows), 'white')
for i, (k, p) in enumerate(items):
    im = Image.open(p).convert('RGB'); s = min((W - 10) / im.width, (H - 30) / im.height); t = im.resize((int(im.width * s), int(im.height * s)))
    d = ImageDraw.Draw(t)
    for j in range(1, 10):
        x, y = t.width * j // 10, t.height * j // 10; c = (230, 0, 160) if j == 5 else (0, 120, 255)
        d.line((x, 0, x, t.height), fill=c); d.line((0, y, t.width, y), fill=c); d.text((x + 1, 0), str(j * 10), fill='red'); d.text((0, y + 1), str(j * 10), fill='red')
    x0, y0 = W * (i % n), H * (i // n); S.paste(t, (x0, y0 + 20)); ImageDraw.Draw(S).text((x0 + 4, y0 + 4), k, fill='black')
S.save(out, quality=86)
