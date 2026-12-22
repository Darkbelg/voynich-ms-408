"""Read-only check of the public f8v workbooks. Python 3.10+ and openpyxl."""
import csv
import json
from collections import Counter, defaultdict
from datetime import date, timedelta
from itertools import permutations
from math import acos, asin, atan2, cos, degrees, radians, sin
from pathlib import Path
from random import Random

from openpyxl import load_workbook
from openpyxl.utils import get_column_letter

HERE = Path(__file__).resolve().parent
SRC = HERE / 'originals'
RED = 'E06666'
MONTHS = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()


def read_date(s):
    d, m, y = s.split()
    # Julian and Gregorian calendars have identical month lengths for these years.
    return date(int(y), MONTHS.index(m) + 1, int(d))


def angle(x):
    return int(round(x * 100))  # input longitudes have at most two decimals


def rising(longitude, altitude=0, latitude=43.77, tilt=23.51):
    """Local sidereal angle in degrees on the rising branch, near the March equinox."""
    phi, eps, lam, h = map(radians, (latitude, tilt, longitude, altitude))
    ra = atan2(cos(eps) * sin(lam), cos(lam))
    dec = asin(sin(eps) * sin(lam))
    return degrees(ra - acos((sin(h) - sin(phi)*sin(dec))/(cos(phi)*cos(dec))))


def aries(lon, altitude):
    # Does the preceding hour through sunrise overlap the rise of [0,30) degrees?
    t = rising(lon / 100, altitude)
    return t >= rising(0) and t - 15.041 < rising(30)


def mask(indices):
    return sum(1 << i for i in indices)


def audit():
    mapping = load_workbook(SRC / 'f8v-mapping.xlsx', read_only=True)
    by_day = list(mapping.worksheets[1].iter_rows(min_row=5, max_row=12,
                                                  max_col=95, values_only=True))
    assert int(by_day[0][-1]) == 86
    assert sum(bool(x) for r in by_day[1:] for x in r) == 191
    mapping.close()
    # Retain the distinct day numbers even where more than one column shares a day.
    columns = {get_column_letter(j+3): (int(day), by_day[4][j])
               for j, day in enumerate(by_day[0]) if by_day[4][j]}
    assert len(columns) == 47
    original = valid = offset = n_windows = 0
    excluded = defaultdict(int)
    by_year = defaultdict(list)
    for path in sorted(SRC.glob('run-*.xlsx')):
        _, first, last = path.stem.split('-')
        start, stop = date(int(first), 1, 1), date(int(last)+1, 1, 1)
        n = (stop - start).days
        book = load_workbook(path, read_only=True)
        report = []
        for y, a, b, count, unresolved in book['Window Report'].iter_rows(min_row=7, values_only=True):
            a, b = read_date(a), read_date(b)
            assert a.year == b.year == y and (b-a).days+1 == count and unresolved == 0
            report.extend(a + timedelta(days=k) for k in range(count))
            n_windows += 1
        windows = {}
        for j, row in enumerate(book['Window Dates'].iter_rows(min_row=7, max_col=8, values_only=True),7):
            if isinstance(row[5], (float, int)):
                windows[read_date(row[0])] = (j, row[5:8])
        assert report == list(windows)
        results = book['Results']
        grid = list(results.iter_rows(min_row=4, max_row=11, min_col=3, max_col=97, values_only=True))
        assert grid == by_day
        rows = results.iter_rows(min_row=13, max_col=97)
        eph = book['Eph'].iter_rows(min_row=3, max_col=8, values_only=True)
        kept = []
        for i, (cells, sky) in enumerate(zip(rows, eph, strict=True)):
            d = start + timedelta(days=i)
            assert read_date(cells[0].value) == read_date(sky[0]) == d
            for j, planet in enumerate(by_day[4]):
                if planet and cells[j+2].fill.fgColor.value[-6:] == RED:
                    excluded[get_column_letter(j+3)] |= 1 << (offset+i)
            if i >= n:  # spillover available for late starts, never a new candidate
                continue
            row = None
            if d in windows:
                row, values = windows[d]
                assert values == sky[5:8]
                kept.append(i)
            by_year[d.year].append((offset+i, angle(sky[5]), sky[6], sky[7], row, sky[0], path.name))
        assert i+1 == n+86 and len(kept) == len(windows)
        original |= mask(kept) << offset
        valid |= ((1 << n)-1) << offset
        offset += i+1
        book.close()
        print(path.name, n, 'candidates,', len(windows), 'viable', flush=True)

    def starts(day_map):
        result = valid
        for col, red in excluded.items():
            day = columns[col][0]
            result &= ~(red >> (day_map.get(day,day)-1))
        return result

    assert starts({}) == original and len(by_year) == 19
    active = sorted({columns[col][0] for col in excluded})
    assert len(active) == len(excluded) == 8 and min(active)>12
    print('Only these columns can reject dates:', [(c,*columns[c]) for c in sorted(excluded,key=lambda c: columns[c][0])])
    print(n_windows, 'runs,', original.bit_count(), 'viable of', valid.bit_count())
    assert all(columns[c][0] > 3 for c in excluded)
    print('Dropping the day 1 and/or day 3 filter leaves the exact same dates.')
    series = list(by_year.values())
    def match(test):
        return [mask(i for i, lon, sign, pair, *_ in year if test(lon, sign, pair)) for year in series]

    def count(test):
        hits = [m & original for m in test]
        return sum(bool(m) for m in hits), sum(m.bit_count() for m in hits)

    main = match(lambda x,s,p: x<=4000)
    print('Solar bands, (years, dates)')
    for a,b in [(0,4000),(1900,3800),(1907,3829),(1900,3899),(27000,31000)]:
        print(a/100,b/100,count(match(lambda x,s,p: a<=x<=b)))
    print('Sun sign agrees with first sign in H:',sum(m.bit_count() for m in match(lambda x,s,p:p.split()[0]==s)))
    print('Aries / Libra at sunrise in forecast:',count(match(lambda x,s,p:x<=4000 and p.startswith('Aries ') and '/ Libra ' in p)))
    for alt in (0,-0.833):
        print('Horizon check, altitude',alt,count(match(lambda x,s,p:x<=4000 and aries(x,alt))))
    print('Minutes from rising of 30 deg until 16 Apr 1405 sunrise:',
          [(rising(34.1,h)-rising(30))*60/15.041 for h in (0,-0.833)])
    longitudes = [[lon for _,lon,_,_,row,*_ in year if row] for year in series]
    for width in (20,40):
        good = [a for a in range(360) if all(any((x-100*a)%36000<=100*width for x in yr) for yr in longitudes)]
        print(width, 'degree width, successful starting degrees:', good)
    # Exact shortest arc. A shortest covering arc can start on an observed day.
    def span(a):
        return max(min((x-a)%36000 for x in yr) for yr in longitudes)
    length, lower = min((span(a),a) for yr in longitudes for a in yr)
    print('Shortest covering arc:', lower/100, (lower+length)%36000/100)
    # Keep every day's cells together. Only eight day masks can affect the dates.
    # This sensitivity test reuses the supplied red fills. It does not rerun an app.
    def scores(arrangements):
        freq = Counter()
        for order in arrangements:
            dates = starts(dict(zip(active,order)))
            freq[sum(bool(dates & year) for year in main)] += 1
        return dict(sorted(freq.items()))
    print('Reorder eight days:',scores(permutations(active)))
    rng = Random(408)
    print('Keep days 1–12, shuffle days 13–86:',scores(rng.sample(range(13,87),8) for _ in range(10000)))
    with (HERE/'years.csv').open('w',newline='') as f:
        out = csv.writer(f)
        out.writerow(['year','candidates','viable','sun_0_40','sun_19_38','sun_270_310','aries_libra_sunrise_0_40','first_0_40','deg','Window Dates row','file'])
        for year, records in by_year.items():
            rows = [r for r in records if r[4]]
            forecast = [r for r in rows if r[1]<=4000]
            _,lon,_,_,row,day,file = forecast[0]
            out.writerow([year,len(records),len(rows),len(forecast),sum(1900<=r[1]<=3800 for r in rows),
                          sum(27000<=r[1]<=31000 for r in rows),sum(r[3].startswith('Aries ') for r in forecast),
                          day,f'{lon/100:.2f}',row,file])
    data = {year:[rows[0][-1],[[lon,row,day] for _,lon,_,_,row,day,file in rows if row]]
            for year,rows in by_year.items()}
    (HERE/'dates.js').write_text('const runs = '+json.dumps(data,separators=(',',':'))+';\n')


if __name__ == '__main__':
    audit()
