"""Audit offline evidence and explicit links. Never infer writing from a scan."""
import argparse
import csv
import json
from pathlib import Path
import re
from editor import Editor,HERE,ROOT,verified
from indexing import ledger, VISUAL, REGISTERS

def check_release(e):
    """Require the reviewed edition and its saved ledger to agree exactly."""
    pages,totals=ledger(e)
    atlas=e.data['atlas']
    assert len(e.index)==213 and set(e.index)==set(atlas['scans'])==set(atlas['progress'])
    assert not (atlas['drafts'] or totals['earlier_unlinked'])
    for row in pages:
        scan=row['scan']
        assert row['status']=='indexed' and not row['draft'],scan
        note=VISUAL/'readings'/f'{int(scan):03d}.md'
        assert note.read_text().strip() and (VISUAL/row['review']).read_text().strip(),scan
        if row['unwritten']:
            assert not (row['locations'] or row['linked_segments']),scan
        else:
            assert row['locations'] and row['linked_segments'] and (row['words'] or row['uncertain_runs']),scan
    with (VISUAL/'progress.csv').open(newline='') as f:
        assert list(csv.DictReader(f))==[{k:str(v) for k,v in p.items()} for p in pages], 'Refresh progress.csv'
    assert json.loads((VISUAL/'totals.json').read_text())==totals, 'Refresh totals.json'
    assert totals['locations']==totals['signs']+totals['combinations']+totals['held']+totals['features']
    for field in ('linked_segments','locations','signs','combinations','held','features','words','uncertain_runs','doubtful_breaks'):
        assert totals[field]==sum(totals[k][field] for k in REGISTERS),field
    for key in e.load()['decisions']:
        assert key in e.data['entries'] or key in e.data['pairs'],key
    print('Reviewed scans:',totals['indexed'],'Without visible writing:',totals['no_visible_writing'])
    print('Body lines:',totals['full_lines'],'Saved decisions:',totals['decisions'])
    print('Ledger, audit notes and registers agree.')

def audit(complete=False):
    e=Editor(HERE/'decisions.json')
    atlas=e.data['atlas']
    for n,source in e.index.items():
        assert verified(ROOT/source['file'],source), n
        assert atlas['scans'][n]['sha256']==source['sha256']
        assert (HERE/'corpus'/'overview'/f'{int(n):03d}.jpg').is_file(),n
    print('Original scans verified:',len(e.index))
    for p in VISUAL.rglob('*.md'):
        for href in re.findall(r'\]\(([^ )]+)',p.read_text()):
            if href.startswith('https://'):
                continue
            assert (p.parent/href.split('#')[0]).exists(),(p,href)
    for k,r in e.data['entries'].items():
        if not k.startswith(('manual-','phrase-','ink-')):
            continue
        src=atlas['scans'][r['scan']]
        x,y,a,b=r['area']
        assert 0<=x<a<=src['width'] and 0<=y<b<=src['height'],k
        assert e.evidence(k)['url']==src['url']
        if 'alternative' in r:
            xx,yy,aa,bb=r['alternative']
            assert xx<=x<a<=aa and yy<=y<b<=bb,k
    numbered=set()
    for line in e.data['pages']:
        if not line['visual']:
            continue
        l,t,r,d=line['strip']
        source=atlas['scans'][line['scan']]
        assert 0<=l<r<=source['width'] and 0<=t<d<=source['height'],line['strip']
        assert line['forms'],(line['scan'],line['line'])
        for n,_,(x,y,a,b),_,_ in line['forms']:
            assert l<=x<a<=r and t<=y<b<=d,n
            for px,py,pa,pb in line.get('parts',{}).get(str(n),[]):
                assert x<=px<pa<=a and y<=py<pb<=b,n
            assert n not in numbered,n
            numbered.add(n)
    assert numbered=={n for k in atlas['words'] for n in e.entry(k)['members']}
    assert set(atlas['structures']) <= numbered
    assert set(atlas['covers'].values()) <= numbered
    for member,refs in atlas['manualRefs'].items():
        assert int(member) in numbered and set(refs) <= numbered,member
    for k in atlas['words']:
        word=e.entry(k)
        assert word['members'],k
        for n in word['members']:
            sign=e.entry(f'ink-{n}')
            assert sign['wordKey']==k and sign['scan']==word['scan'],n
    coverage=atlas['coverage']
    for scan,page in coverage.items():
        for key in page['words']:
            word=e.entry(key)
            assert word['scan']==scan and word['members'],key
            for child in word['members']:
                sign=e.entry(child)
                assert sign['parent']==key and sign['scan']==scan,child
                if 'compare' in sign:
                    assert sign['compare'] in numbered,child
    pending=sorted(set(e.index)-coverage.keys(),key=int)
    print('Coverage files:',len(coverage),'Pending:',len(pending))
    print('Individually indexed segments:',len(atlas['lines']))
    print('Numbered locations linked to words:',len(numbered))
    print('Word spans:',len(atlas['words']))
    print('Selections:',sum(len(p['words']) for p in coverage.values()))
    if pending:
        raise SystemExit('Coverage is still in progress.')
    if complete:
        check_release(e)

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--complete',action='store_true',help='Require every page review, link and saved total')
    if not __debug__:
        parser.error('Run with assertions enabled.')
    audit(parser.parse_args().complete)
