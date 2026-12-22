"""Artificial raster controls only. Boxes exclude the right and bottom edges.

Coordinates in the notes are local to each box. The construction history is
for auditing. Two pairs deliberately admit different histories for the same
pixels, so the history cannot serve as a target for visual identification.
"""

from PIL import Image, ImageDraw


PAPER = (236, 222, 194)
INK = (69, 50, 36)
FAINT = (225, 211, 183)


def build():
    image = Image.new("RGB", (400, 216), PAPER)
    draw = ImageDraw.Draw(image)
    cases = []

    def case(name, feature, expected, details):
        nonlocal x, y
        row, col = divmod(len(cases), 5)
        x, y = 8 + 80 * col, 8 + 72 * row
        if name == "edge":
            x = 0
        cases.append(dict(id=name, box=[x, y, x + 64, y + 56],
                          feature=feature, expected=expected, details=details))
        # Extra strokes between the probes remain visible in a wider view.
        draw.line([(x + 68, y + 17), (x + 67, y + 40), (x + 74, y + 35)],
                  fill=INK, width=3)

    def line(*points, color=INK, width=3):
        draw.line([(x + u, y + v) for u, v in points], fill=color, width=width)

    def base():
        line((18, 30), (44, 30), (44, 43))

    x = y = 0
    case("absent", "faint mark", "absent", "Paper above the base.")
    base()
    case("faint", "faint mark", "present", "Nine pixels at y=17, x=28..36.")
    base()
    line((28, 17), (36, 17), color=FAINT, width=1)

    for name, color, expected in [
        ("raised-gap", PAPER, "one blank row"),
        ("raised-touch", INK, "one dark contact"),
        ("raised-weak", FAINT, "faint link, contact uncertain"),
    ]:
        case(name, "raised contact", expected, "Only (32,28) changes.")
        base()
        line((22, 18), (32, 18))
        line((32, 18), (32, 27), width=1)
        draw.point((x + 32, y + 28), fill=color)

    case("edge", "clipping", "continuation unknown", "Stroke exits at x=0.")
    line((-8, 29), (20, 29), (27, 40))
    for name, count in [("slants-two", 2), ("slants-three", 3)]:
        case(name, "short slants", str(count), "Compare the middle at (32,31).")
        for u in ([21, 49] if count == 2 else [21, 35, 49]):
            line((u, 21), (u - 6, 41))

    for name, end in [("return-short", 31), ("return-long", 19)]:
        case(name, "return", f"ends at x={end}", "Lower arm at y=44.")
        line((12, 22), (39, 22))
        draw.arc((x + 27, y + 21, x + 51, y + 45), -90, 90, fill=INK, width=3)
        line((39, 44), (end, 44))

    left, right, top, bottom, center = (14, 29), (50, 29), (32, 11), (32, 47), (32, 29)
    case("cross", "junction", "pairing unknown", "Two straight paths.")
    line(left, right, width=1)
    line(top, bottom, width=1)
    case("bends", "junction", "pairing unknown", "Left to top, bottom to right.")
    line(left, center, top, width=1)
    line(bottom, center, right, width=1)

    case("lost", "break", "cause unknown", "One column erased at x=31.")
    line(left, right)
    line((31, 26), (31, 32), width=1, color=PAPER)
    case("gap", "break", "cause unknown", "Two paths omit x=31.")
    line(left, (30, 29))
    line((32, 29), right)
    case("neighbor", "context", "continues beyond box", "Raised line meets outside stroke.")
    base()
    line((32, 17), (68, 17))
    return image, cases
