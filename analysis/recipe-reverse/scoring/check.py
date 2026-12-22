"""Cross-check scoring by growing every partial assignment, without permutations."""
from pathlib import Path
from score import HERE, SOURCES, CROSSWALK, read, verify, pairings


def check():
    verify(HERE/'inputs.sha256')
    codes='KLMNP'
    assert pairings(codes,[set()]*5)==(0,['-----'])
    assert len(pairings(codes,[set(codes)]*5)[1])==120
    assert pairings(codes,[set(c) for c in codes])==(5,[codes])
    assert pairings(codes,[set(c) for c in 'KKMNP'])==(4,['-KMNP','K-MNP'])
    key=read(CROSSWALK)
    original={reader:{r['drawing']:r for r in read(path)} for reader,path in SOURCES.items()}
    for path in (HERE/'../panels/README.md',HERE/'README.md'):
        import re
        for link in re.findall(r'\]\(([^)]+)\)',path.read_text()):
            if not link.startswith('https:'):
                assert (path.parent/link).exists(),link
    summary=read(HERE/'summary.tsv')
    assert len(summary)==42
    assignments=read(HERE/'assignments.tsv')
    for s in summary:
        possible={''}
        for target in sorted([row for row in key if row['sheet']==s['sheet']],key=lambda g:g['slot']):
            outcomes=['-']
            for code in codes:
                if all(original[r][target['code']][code] in s['accept'] for r in s['readers']):
                    outcomes.append(code)
            possible={prefix+v for prefix in possible for v in outcomes if v=='-' or v not in prefix}
        maximum=max(len(v.replace('-','')) for v in possible)
        assert maximum==int(s['maximum'])
        assert sum('-' not in v for v in possible)==int(s['full_permutations'])
        matches={r['by_slot'] for r in assignments if all(r[x]==s[x] for x in ('sheet','accept','readers'))}
        assert len(matches)==int(s['tied_maxima'])
        assert matches=={v for v in possible if v.count('-')==5-maximum}
    print('All 42 matching problems and local links verified.')


if __name__ == '__main__':
    check()
