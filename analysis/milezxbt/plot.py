"""Measure the chart at 24 seconds, independently of the changing score counters."""
from math import exp, sin
from pathlib import Path
from statistics import mean
import subprocess

VIDEO = Path(__file__).resolve().parent / 'originals/video.mp4'


def red(u):
    return 21 + 3.5 * sin(23*u) + 2 * sin(57*u + .7) - 2*u


def green(u):
    return 96.4 - 6 * exp(-6*u) + 1.2 * sin(31*u) + .6 * sin(73*u)


def centres(rgb, channel, band):
    # The chart runs from x=128 to 1822. Omit the cursor and marker at x=975.
    for x in range(128, 1823):
        if abs(x - 975) <= 10:
            continue
        weights = [max(0, rgb[3*(1920*y + x) + channel] - 120) for y in band]
        assert sum(weights), x
        yield x, sum((y + .5)*w for y, w in zip(band, weights)) / sum(weights)


def main():
    rgb = subprocess.check_output([
        'ffmpeg', '-loglevel', 'error', '-ss', '24', '-i', str(VIDEO), '-frames:v', '1',
        '-pix_fmt', 'rgb24', '-f', 'rawvideo', '-'
    ])
    assert len(rgb) == 1920 * 1080 * 3
    for model, channel, band in [(red, 0, range(555, 623)), (green, 1, range(251, 295))]:
        points = list(centres(rgb, channel, band))
        # The grid lines labelled 100% and 0% are at y=246 and y=676.
        errors = [(x, abs(y - (676 - 4.3*model((x-128)/1694)))) for x, y in points]
        print(model.__name__, 'mean height on the percentage scale',
              round(mean((676-y)/4.3 for x, y in points), 2))
        for lo, hi in [(128, 1255), (1256, 1822)]:
            err = [e for x, e in errors if lo <= x <= hi]
            print(lo, hi, 'columns', len(err), 'mean absolute pixels', round(mean(err), 3),
                  'max', round(max(err), 3), 'within 1 px', sum(e <= 1 for e in err))


if __name__ == '__main__':
    main()
