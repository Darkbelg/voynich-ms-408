"""Load hand-drawn sign and word boundaries. Never consult the picture pixels."""
import csv
import json
from pathlib import Path
from collections import Counter

HERE = Path(__file__).resolve().parent
VISUAL = HERE/'visual'
HELD = 'Held aside'
NUMBERING = {f'Group {n}' for n in range(9000,9010)}
REGISTERS = ('leaf','inscriptions','numbering','later','edges')


def group_name(code):
    if code.isdecimal():
        return 'Group '+code
    return {'Bare':'Bare','Marked':'Marked','Crossed':'Crossed return'}[code]


def bounds(rect, frame):
    x,y,a,b = rect
    l,t,r,d = frame
    if not (l <= x < a <= r and t <= y < b <= d):
        raise ValueError(f'{rect} outside {frame}')
    return rect


def rectangle(value, frame):
    return bounds(list(map(int, value.split(','))),frame)


def word_id(scan, row, pos):
    if not 0 < row < 1000 or not 0 < pos < 100:
        raise ValueError('word number outside reserved range')
    return (int(scan)*1000 + row)*100 + pos


def read_passage(path, atlas):
    scan = str(int(path.stem))
    src = atlas['scans'][scan]
    frame = [0,0,src['width'],src['height']]
    lines, words, seen = [], [], set()
    left = 'end'
    for i,raw in enumerate(path.read_text().splitlines(),1):
        try:
            if not raw.strip() or raw.lstrip().startswith('#'):
                continue
            data,_,note = raw.partition('|')
            note = note.strip()
            first,*rest = data.split()
            if first == '@':
                row = int(rest[0])
                if left != 'end' or row in seen:
                    raise ValueError('unfinished or duplicated row')
                seen.add(row)
                region = f'visual {row}'
                previous = rest[1:] == ['saved']
                if previous:
                    old = HERE/'pages'/f'{int(scan):03}-{row:02}.json'
                    line = json.loads(old.read_text())
                    if (line['scan'],line['line']) != (scan,row):
                        raise ValueError('wrong saved line')
                    line.update(visual=True,saved=old.name,observation=note)
                    line.setdefault('other',[])
                    strip = bounds(line['strip'],frame)
                    original = {f[0]:f for f in line['forms']}
                    for n,_,area,group,description in line['forms']:
                        bounds(area,strip)
                        if group in ('Group 4','Group 13','Crossed return'):
                            atlas['structures'].append(n)
                        if group == HELD:
                            atlas.setdefault('noComparison',{})[str(n)] = description
                else:
                    strip = bounds(list(map(int,rest[1:])),frame)
                    line = dict(scan=scan,line=row,mapRow=region,strip=strip,
                                forms=[],parts={},other=[],visual=True,observation=note)
                lines.append(line)
                pos,left = 0,'start'
                ordinal,used = 0,set()
                continue
            if first == '!':
                line['other'].append([rectangle(rest[0],frame),note])
                continue
            if first in ('near','parts') and previous:
                num,*values = rest
                _,_,area,label,_ = original[int(num)]
                if first=='parts':
                    if num in line['parts'] or len(values)<2:
                        raise ValueError('check additional guides')
                    line['parts'][num] = [rectangle(v,area) for v in values]
                else:
                    if label!=HELD or len(set(values))!=len(values) or not 1<=len(values)<=2:
                        raise ValueError('check comparison for existing ink')
                    atlas['noComparison'].pop(num)
                    atlas['manualRefs'][num] = [atlas['covers'][group_name(v)] for v in values]
                continue
            first,sep,degrees = first.partition('~')
            rotation = int(degrees) if sep else 0
            if not -360 <= rotation <= 360:
                raise ValueError('rotation must be in degrees, within one full turn')
            if first.rstrip('^') not in ('clear','possible','end') or left == 'end':
                raise ValueError('invalid boundary or missing row')
            pos += 1
            wid = word_id(scan,row,pos)
            if rotation:
                line.setdefault('rotations',{})[str(wid)] = rotation
            family,*forms = rest
            if family == '-':
                family = wid
            elif family == '?':
                family = None
            elif family.startswith('='):
                family = word_id(scan,*map(int,family[1:].split('.')))
            elif family.isdecimal():
                family = int(family)
            else:
                raise ValueError(f'invalid word reference {family}')
            if not forms:
                raise ValueError('missing ink')
            if previous:
                start,n = map(int,forms[0].split('-'))
                members = list(range(start,n+1))
                if len(forms)!=1 or not members or list(original)[ordinal:ordinal+len(members)]!=members:
                    raise ValueError('expected consecutive saved locations in the original order')
                ordinal += len(members)
                if first=='end' and ordinal!=len(original):
                    raise ValueError('unlinked saved locations')
                words.append([wid,start,n,left,first,note,'Word '+str(family) if family else HELD])
                left = first
                continue
            members = []
            for j,token in enumerate(forms):
                code,boxes = token.split(':')
                code,extra,slot = code.partition('#')
                if not extra:
                    ordinal += 1
                suffix = int(slot) if extra else ordinal
                if not 0 < suffix < 1000 or suffix in used:
                    raise ValueError('invalid or duplicate location number')
                used.add(suffix)
                n = (int(scan)*1000+row)*1000+suffix
                members.append(n)
                if j == 0:
                    start = n
                main,*parts = boxes.split('/')
                area = rectangle(main,strip)
                if parts:
                    line['parts'][str(n)] = [rectangle(p,area) for p in parts]
                if code.startswith('?'):
                    group = HELD
                    near = [group_name(c) for c in code[1:].split('/') if c]
                    if code == '?' and not note:
                        raise ValueError('describe the trace without a comparison')
                    if code != '?' and (not 1 <= len(near) <= 2 or len(set(near)) != len(near)):
                        raise ValueError('choose one or two visual references for held ink')
                    if near:
                        atlas['manualRefs'][str(n)] = [atlas['covers'][g] for g in near]
                    else:
                        atlas.setdefault('noComparison',{})[str(n)] = note
                else:
                    group = group_name(code.removeprefix('+'))
                    if code.startswith('+'):
                        if len(parts)<2:
                            raise ValueError('combination needs internal guides')
                        atlas['structures'].append(n)
                    elif code in ('4','13','Crossed'):
                        raise ValueError('record internal guides for combinations')
                desc = f'Run {row}.{pos}, location {j+1}. '+note
                line['forms'].append([n,region,area,group,desc.strip()])
            if members != list(range(start,n+1)):
                line.setdefault('memberOrder',{})[str(wid)] = members
            words.append([wid,start,n,left,first,note,'Word '+str(family) if family else HELD])
            left = first
        except (ValueError,KeyError,IndexError) as err:
            raise ValueError(f'{path.name}:{i} {err}') from err
    if not lines or left != 'end':
        raise ValueError(f'{path.name} missing last boundary')
    return lines,words


def link_rings(spans, rings, links):
    """Apply the editor's gap readings across the ends of display sectors."""
    sectors = {}
    for word in spans:
        sectors.setdefault(word[0]//100 % 1000, []).append(word)
    for first,last,gaps in rings:
        if last < first or len(gaps) != last-first+1:
            raise ValueError('each sector needs one following gap')
        for i,code in enumerate(gaps,first):
            left = sectors[i][-1]
            right = sectors[i+1 if i < last else first][0]
            if left[4] != 'end' or right[3] != 'start' or code not in 'cp':
                raise ValueError('check sector endpoints and gap reading')
            left[4] = right[3] = 'clear' if code == 'c' else 'possible'
            links.setdefault(str(left[0]),{})['next'] = right[0]
            links.setdefault(str(right[0]),{})['previous'] = left[0]


def additions(atlas):
    """Only explicitly released files enter the viewer. Readers can save drafts."""
    manifest = json.loads((VISUAL/'batches.json').read_text())
    lines, words = [], []
    atlas['progress'] = manifest
    atlas['rimLinks'] = {}
    atlas['drafts'] = [str(int(p.stem)) for p in sorted((VISUAL/'readings').glob('[0-9][0-9][0-9].txt'))
                       if str(int(p.stem)) not in manifest]
    for scan,record in manifest.items():
        name = f'{int(scan):03d}.txt'
        if record.get('unwritten'):
            if (record['segments'] or record['rows'] or not record.get('note')
                    or (VISUAL/'readings'/name).exists()):
                raise ValueError(f'{name} check apparent absence of writing')
            continue
        batch,spans = read_passage(VISUAL/'readings'/name,atlas)
        if [r['line'] for r in batch] != record['segments']:
            raise ValueError(f'{name} check released row list')
        separate = record.get('inscriptions',[])
        if separate and (record.get('surface') or not set(separate) <= set(record['segments'])):
            raise ValueError(f'{name} check separate inscriptions')
        for r in batch:
            if r['line'] in separate:
                r['register']='inscriptions'
        link_rings(spans, record.get('rings',[]), atlas['rimLinks'])
        atlas['lines'].extend(f'readings/{name}#{r["line"]}' for r in batch)
        lines.extend(batch)
        words.extend(spans)
    return lines,words


def ledger(editor):
    data = editor.data
    atlas = data['atlas']
    state = editor.load()['decisions']
    entries = data['entries']
    def group(key):
        return state.get(key,{}).get('label') or entries[key]['proposal']
    rows_by_scan = {}
    words_by_scan = {}
    for r in data['pages']:
        rows_by_scan.setdefault(r['scan'],[]).append(r)
    for k in atlas['words']:
        words_by_scan.setdefault(entries[k]['scan'],[]).append(k)
        if any(entries[f'ink-{j}'].get('wordKey') != k for j in entries[k]['members']):
            raise ValueError(f'missing reverse link for {k}')
        label = entries[k]['proposal']
        if label != HELD:
            cover = 'phrase-'+label.removeprefix('Word ')
            if cover not in entries or entries[cover]['proposal'] != label:
                raise ValueError(f'{k} needs a direct reference to the cover of {label}')
    features = set(map(int,atlas.get('features',{})))
    structures = {n for n in atlas['structures'] if group(f'ink-{n}') != HELD}
    def records(scan=None,subset=None):
        rows = data['pages'] if scan is None else rows_by_scan.get(scan,[])
        if subset:
            rows = [r for r in rows if r.get('register','leaf')==subset]
        lines = [r for r in rows if r['visual']]
        words = atlas['words'] if scan is None else words_by_scan.get(scan,[])
        if subset:
            words = [k for k in words if entries[k].get('register','leaf')==subset]
        ids = [f[0] for r in lines for f in r['forms']]
        if Counter(ids) != Counter(n for k in words for n in entries[k]['members']):
            raise ValueError(f'not a partition of numbered locations on {scan}')
        signs = Counter(group(f'ink-{n}') for n in ids if n not in structures and n not in features)
        held = signs.pop(HELD,0)
        fragments = sum(group(k)==HELD for k in words)
        families = Counter(group(k) for k in words)
        families.pop(HELD,None)
        # Count only links already made by readers. A local count of one on a
        # scan says nothing about repetitions elsewhere in the dictionary.
        frequency = {} if scan is not None else {
            'word_groups_seen_once':sum(v==1 for v in families.values()),
            'sign_groups_seen_once':sum(v==1 for v in signs.values())}
        return dict(linked_segments=len(lines),earlier_unlinked=len(rows)-len(lines),
                    locations=len(ids),signs=sum(signs.values()),sign_groups=len(signs),
                    combinations=len(structures.intersection(ids)),held=held,features=len(features.intersection(ids)),
                    words=len(words)-fragments,word_groups=len(families),uncertain_runs=fragments,
                    doubtful_breaks=sum(entries[k]['gaps'][1].startswith('possible') for k in words),
                    **frequency)
    pages = []
    for scan in sorted(atlas['scans'],key=int):
        source = atlas['scans'][scan]
        rec = atlas['progress'].get(scan,{})
        counts = records(scan)
        draft = scan in atlas['drafts']
        status = 'partial' if counts['linked_segments'] or counts['earlier_unlinked'] or draft else 'surveyed'
        if rec.get('verified'):
            if not rec.get('review') or not (VISUAL/rec['review']).is_file():
                raise ValueError('missing independent page review')
            if counts['earlier_unlinked'] or counts['linked_segments'] != len(rec['rows']):
                raise ValueError('unaccounted lines or missing physical row map')
            physical = {n for n in rec['rows'] if n is not None}
            if physical != set(range(1,len(physical)+1)):
                raise ValueError(f'incomplete physical line map on scan {scan}')
            status = 'indexed'
        pages.append(dict(scan=scan,folio=source['folio'],status=status,
                          surface=rec.get('surface',''),unwritten=bool(rec.get('unwritten')),
                          full_lines=len(set(rec.get('rows',[])) - {None}) if status=='indexed' else 0,
                          **counts,draft=f'readings/{int(scan):03d}.txt' if draft else '',
                          review=rec.get('review',''),path=source['path'],url=source['url']))
    statuses = Counter(p['status'] for p in pages)
    totals = {k:statuses[k] for k in ('indexed','partial','surveyed')}
    totals.update(full_lines=sum(p['full_lines'] for p in pages),
                  no_visible_writing=sum(p['unwritten'] and p['status']=='indexed' for p in pages),
                  pending_drafts=sum(bool(p['draft']) for p in pages),
                  **records(),decisions=len(state))
    for surface in REGISTERS:
        totals[surface] = records(subset=surface)
    return pages,totals


if __name__ == '__main__':
    from editor import Editor
    e = Editor(HERE/'decisions.json')
    pages,totals = ledger(e)
    with (VISUAL/'progress.csv').open('w',newline='') as f:
        writer = csv.DictWriter(f,fieldnames=pages[0].keys(),lineterminator='\n')
        writer.writeheader()
        writer.writerows(pages)
    (VISUAL/'totals.json').write_text(json.dumps(totals,indent=2)+'\n')
    print(totals)
