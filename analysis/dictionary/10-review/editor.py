"""Local MS 408 review service. Run launch.sh to open the desktop editor."""
import csv
import hashlib
import io
import json
import os
import re
import secrets
import tempfile
import threading
from datetime import datetime, timezone
from functools import lru_cache
from http.cookies import SimpleCookie
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit

from PIL import Image
from visual_records import read_page
from indexing import additions, bounds, NUMBERING

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PARALLEL = ROOT / 'analysis/parallel'
GROUPS = PARALLEL / 'groups.tsv'
FONT = ROOT / 'analysis/font'
REVIEW = ROOT / 'analysis/opening-forms/loop-review'
OBS = HERE.parent / '09-structures/crests/observations.csv'
PAIRS = [
    ('f87r-top', 'The upper left loop', 'five', 'thirteen',
     (615, 728, 702, 828), (647, 1527, 741, 1646), 'Line 5', 'Line 13'),
    ('f104r-stems', 'The right upright', 'turn-left', 'two-legs',
     (911, 181, 1000, 285), (1805, 144, 1873, 230), 'First line, left', 'First line, right'),
    ('f75r-bends', 'The low bends', 'two-bends', 'one-bend',
     (523, 2686, 579, 2728), (1032, 2710, 1064, 2752), 'First repeat', 'Third repeat')
]


def rows(path):
    with path.open(newline='') as f:
        yield from csv.DictReader(f, delimiter='\t' if path.suffix == '.tsv' else ',')


def box(value):
    return [int(n) for n in value.split(',')]


def same_location(a, b):
    # A close recrop of the same ink. A single crossing inside a larger form is insufficient.
    l,t,r,d = a
    x,y,u,v = b
    overlap = max(0,min(r,u)-max(l,x))*max(0,min(d,v)-max(t,y))
    return overlap >= 0.75 * max((r-l)*(d-t),(u-x)*(v-y))


def signature(path):
    s = path.stat()
    return s.st_dev, s.st_ino, s.st_size, s.st_mtime_ns, s.st_ctime_ns


def release_stamp():
    return (signature(GROUPS), *(signature(HERE/'visual'/name) for name in
            ('batches.json','overlaps.json','index.json','reader-guide/definitions.tsv',
             'g3/forms.json','g3/catalogue.tsv','g7/forms.json','g7/catalogue.tsv')))


def book_stamp():
    files = [PARALLEL/name for name in ('inventory.cjs','viewer.js','book.js','parts.js','lines/map.js','lines/layout.js','outside.csv')]
    return tuple(signature(path) for path in [*files, *sorted((PARALLEL/'data').glob('*.js'))])


@lru_cache(maxsize=1)
def desktop_marks(stamp):
    # Keep the projection downstream of Editor.scan(). The book builder needs
    # that original index as input, as do saved decisions and their evidence.
    import subprocess
    from current_inventory import load_marks
    marks = []
    try:
        source = load_marks()
    except subprocess.CalledProcessError as e:
        raise ValueError('Could not read the visual book. Check analysis/parallel/inventory.cjs.') from e
    for row in source:
        mark = {k: row[k] for k in ('id','aliases','part','box','status','group','code','variant',
                                    'variantDescription','slants','tentative','returnVariant','contact',
                                    'note','review','separate','faint')
                if row.get(k) is not None}
        mark['symbol'] = row.get('formToken') or row['token']
        marks.append(mark)
    if book_stamp() != stamp:
        raise ValueError('Visual book changed during loading. Reload the dictionary.')
    return marks


@lru_cache(maxsize=256)
def digest(path, stamp):
    with path.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def verified(path, source):
    stamp = signature(path)
    return (stamp[2] == int(source['bytes']) and
            digest(path, stamp) == source['sha256'] and stamp == signature(path))


def atomic(path, content):
    with tempfile.NamedTemporaryFile(dir=path.parent, mode='w', delete=False) as tmp:
        try:
            tmp.write(content)
            tmp.flush()
            os.fsync(tmp.fileno())
            os.replace(tmp.name, path)
        finally:
            Path(tmp.name).unlink(missing_ok=True)


@lru_cache(maxsize=2)
def full_scan(path, stamp):
    with Image.open(path) as im:
        return im.copy()


class Conflict(Exception):
    pass


class Editor:
    def __init__(self, path):
        self.path = path
        self.lock = threading.RLock()
        self.image_lock = threading.Lock()
        self.index = {r['order']: r for r in rows(ROOT / 'index.csv')}
        self.observations = list(rows(OBS))
        self.flagged = {r['id'] for r in rows(REVIEW / 'queue.csv')}
        self.crops = {r['file'][:-4]: r for r in rows(REVIEW / 'crops.csv')
                      if r['original'].startswith('images/')}
        # References survive when the project has the original details but a TIFF is still uploading.
        sources = {Path(r['crop']).stem:r for r in rows(REVIEW.parent / 'sources.csv')}
        self.openings = []
        for detail, area, caption in json.loads((HERE / 'openings.json').read_text()):
            r = sources[detail]
            self.openings.append(dict(detail=detail, area=area, caption=caption, scan=r['scan'],
                folio='f'+r['folio'], x=int(r['x']), y=int(r['y']), url=r['original_url'],
                sha256=r['crop_sha256']))
        self.scan()

    def scan(self):
        extra = json.loads((HERE / 'comparisons.json').read_text())
        scans = {r['scan'] for r in self.observations} | {r['scan'] for r in extra}
        available, pending = {}, []
        for n in sorted(scans, key=int):
            r = self.index[n]
            path = ROOT / r['file']
            try:
                if verified(path, r):
                    available[n] = dict(width=int(r['width']),height=int(r['height']),folio='f' + r['yale_label'], url=r['yale_original_url'],
                                        path=r['file'], sha256=r['sha256'])
                else:
                    pending.append(n)
            except FileNotFoundError:
                continue
            except OSError:
                pending.append(n)
        entries = {}
        for r in self.observations:
            n, wid, code = r['scan'], r['id'], r['first']
            if n not in available:
                continue
            kind = ('Raised' if wid in self.flagged else
                    'Unclear' if '?' in code or 'X' in code else
                    'Crossed' if len(code) == 4 and code[1] in 'TP' else
                    'Bare' if code[1:] == 'NB-' else 'Other')
            entries['w'+wid] = dict(scan=n, window=wid, area=box(r['original']),
                kind=kind, first=code, second=r['second'], turn=r['turn'], guide=r['box'])
        linked = {}
        for r in rows(REVIEW / 'spots.tsv'):
            if r['scan'] not in available:
                continue
            key = '-'.join([r['scan'], r['x'], r['y']])
            x, y = int(r['x']), int(r['y'])
            entries[key] = dict(scan=r['scan'], window=r['window'], row=r['row'],
                                area=[x-42,y-71,x+41,y+30], crop=box(self.crops[key]['xyxy_exclusive']),
                                kind='Example', shape=r['shape'], contact=r['contact'])
            if r['window']:
                linked.setdefault('w'+r['window'], []).append(key)
        for k, ids in linked.items():
            entries[k]['examples'] = ids
        pairs = {}
        by_path = {r['path']: n for n,r in available.items()}
        for key, title, a, b, rect_a, rect_b, left, right in PAIRS:
            if any(self.crops[i]['original'] not in by_path for i in [a,b]):
                continue
            for name, rect, caption in [(a,rect_a,left),(b,rect_b,right)]:
                crop = self.crops[name]
                entries[name] = dict(scan=by_path[crop['original']], area=list(rect),
                    crop=box(crop['xyxy_exclusive']), kind='Pair', caption=caption)
            pairs[key] = dict(title=title, images=[a,b])
        for case in extra:
            key, n = case['id'], case['scan']
            if n not in available:
                continue
            ids = [key+'-a', key+'-b']
            if key in pairs or any(i in entries for i in ids) or len(case['sides']) != 2:
                raise ValueError(f'Invalid comparison {key}')
            for name, side in zip(ids, case['sides']):
                entries[name] = dict(scan=n, kind='Pair', **side)
            pairs[key] = dict(title=case['title'], images=ids, prompt=case['prompt'],
                              reading=case['reading'])
        questions = json.loads((HERE / 'questions.json').read_text())
        board = json.loads((HERE / 'board.json').read_text())
        doubts = json.loads((HERE / 'doubts.json').read_text())
        source = {r['link'].split('#entry/')[-1]:r for r in rows(HERE.parent/'09-structures/occurrences.csv')}
        for topic in doubts:
            for number, address, area in topic['items']:
                r = source[address]
                n = r['scan']
                if n not in available:
                    continue
                if any(ref['scan']==n and same_location(area,ref['area']) for ref in self.openings):
                    refs = topic.setdefault('references',[])
                    if number not in refs:
                        refs.append(number)
                key = board[str(number)]
                if key in entries:
                    raise ValueError(f'Duplicate board location {number}')
                x,y,a,b = area
                cx,cy = (x+a)//2,(y+b)//2
                w,h = (310,190) if topic.get('wide') else (195,106)
                entries[key] = dict(scan=n, kind='Detail', area=area, wide=bool(topic.get('wide')),
                    crop=[cx-w,cy-h,cx+w,cy+h], caption='Board '+str(number),
                    dictionary=address, distinction=topic['id'],
                    originalArea=[int(r[k]) for k in ('x0','y0','x1','y1')])
        # Only the hand-entered lines and hand-picked comparisons drive the viewer.
        # The old image-search output remains archived and has no active IDs.
        visual=HERE/'visual'
        batch_stamp=release_stamp()
        atlas=json.loads((visual/'index.json').read_text())
        # These are display keys only. Keep original labels and ink IDs in decisions.
        atlas['signs']={r['group']:dict(code=r['code'], symbol=r['symbol']) for r in rows(GROUPS)}
        with (visual/'reader-guide/definitions.tsv').open() as f:
            atlas['readerGuide']={r['group']:r for r in csv.DictReader(f, delimiter='\t')}
        # A separate, reversible reading. Never write into personal decisions.
        atlas['g3Forms']=json.loads((visual/'g3/forms.json').read_text())
        with (visual/'g3/catalogue.tsv').open() as f:
            atlas['g3']={r['ink']:r['code'] for r in csv.DictReader(f, delimiter='\t')}
        atlas['g7Forms']=json.loads((visual/'g7/forms.json').read_text())
        with (visual/'g7/catalogue.tsv').open() as f:
            atlas['g7']={r['ink']:r['code'] for r in csv.DictReader(f, delimiter='\t')}
        atlas['scans']={}
        for layout in rows(HERE/'corpus'/'readings'/'ov-a.tsv'):
            n=layout['scan']
            r=self.index[n]
            atlas['scans'][n]=dict(kind=layout['layout'].capitalize(),note=layout['note'],
                width=int(r['width']),height=int(r['height']),folio=('f' if r['yale_label'][0].isdigit() else '')+r['yale_label'],
                url=r['yale_original_url'],path=r['file'],sha256=r['sha256'])
        pages = []
        visual_paths=[visual/name for name in atlas['lines']]
        extra_lines, extra_words = additions(atlas)
        def lines():
            linked = {line['saved'] for line in extra_lines if 'saved' in line}
            for path in visual_paths + sorted((HERE/'pages').glob('*.json')):
                if path.parent == HERE/'pages' and path.name in linked:
                    continue
                line = json.loads(path.read_text())
                line['visual'] = path.parent == visual
                yield line
            yield from extra_lines
        for line in lines():
            n = line['scan']
            surface=atlas['progress'].get(n,{}).get('surface')
            if surface:
                line['register']=surface
            elif any(f[3] in NUMBERING for f in line['forms']):
                line['register']='numbering'
            if n not in available and not line['visual']:
                continue
            line.setdefault('other',[])
            pages.append(line)
            map_row = line.get('mapRow', f"A{line['line']}")
            for number,region,area,group,note in line['forms']:
                key = 'ink-'+str(number)
                if str(number) in board or key in entries:
                    raise ValueError(f'Duplicate page number {number}')
                board[str(number)] = key
                x,y,a,b = area
                entries[key] = dict(scan=n, area=area, kind='Page', proposal=group, observation=note,
                    caption=f"Line {line['line']} · {number}", dictionary=region if isinstance(region,str) else f"{map_row}.{region}",
                    crop=[x-65,y-65,a+65,b+65], wide=a-x>175 or b-y>125)
        # Both endpoints were chosen on the page. Display their entire interval.
        atlas['words'] = []
        by_form = {f[0]: line for line in pages if line['visual'] for f in line['forms']}
        for num,start,end,left,right,note,*family in json.loads((visual/'words.json').read_text()) + extra_words:
            line = by_form.get(start)
            if line is None:
                continue
            ids = line.get('memberOrder',{}).get(str(num),list(range(start,end+1)))
            if not ids or any(by_form.get(i) is not line for i in ids):
                raise ValueError(f'Check endpoints of word {num}')
            xs,ys,rs,bs = zip(*(entries[board[str(i)]]['area'] for i in ids))
            x,y,r,b = min(xs),min(ys),max(rs),max(bs)
            key = f'phrase-{num}'
            if key in entries:
                raise ValueError(f'Duplicate word {num}')
            entries[key] = dict(scan=line['scan'],line=line['line'],word=num,
                kind='Word',members=ids,gaps=[left,right],observation=note,
                proposal=family[0] if family else f'Word {num}',caption=f'Word candidate {num}',
                area=[x,y,r,b],crop=[x-55,y-60,r+55,b+60],wide=True)
            atlas['words'].append(key)
            if 'register' in line:
                entries[key]['register']=line['register']
            angle = line.get('rotations',{}).get(str(num),0)
            if angle:
                entries[key]['rotation'] = angle
            for i in ids:
                entries[board[str(i)]]['wordKey'] = key
                if angle:
                    entries[board[str(i)]]['rotation'] = angle
        # Older location numbers can refer to an internal detail after two
        # neighbouring boxes prove to be parts of a single written form.
        for old,(parent,part,note) in json.loads((visual/'part-references.json').read_text()).items():
            key = 'ink-'+old
            if old in board or key in entries or part < 1:
                raise ValueError(f'Invalid part reference {old}')
            main = entries[board[str(parent)]]
            area = by_form[parent]['parts'][str(parent)][part-1]
            board[old] = key
            entries[key] = dict(scan=main['scan'],area=area,kind='Detail',within=parent,
                                wordKey=main['wordKey'],rotation=main.get('rotation',0),
                                caption=f'Part {part} of {parent}',observation=note)
            main.setdefault('earlierParts',[]).append(int(old))
        for wid,(other,area,description) in json.loads((visual/'overlaps.json').read_text()).items():
            key = 'phrase-'+wid
            source = atlas['scans'][str(other)]
            bounds(area,[0,0,source['width'],source['height']])
            entries[key]['otherView'] = dict(scan=str(other),area=area,description=description)
        atlas['coverage']={}
        for path in sorted((visual/'coverage').glob('[0-9][0-9][0-9].txt')):
            n=str(int(path.stem))
            page,manual=read_page(path,atlas['scans'][n])
            atlas['coverage'][n]=page
            entries.update(manual)
        for path in sorted(visual.glob('proposals-*.json')):
            for k,(family,comparison,note) in json.loads(path.read_text()).items():
                e=entries[k]
                if e['kind']!='Sign' or 'compare' in e or comparison not in by_form:
                    raise ValueError(f'Check visual comparison {k} in {path.name}')
                e.update(proposal=family,compare=comparison,reason=note)
        for k,(area,comparison,note) in json.loads((visual/'alternatives.json').read_text()).items():
            e=entries[k]
            if comparison not in by_form or e['kind']!='Sign':
                raise ValueError(f'Check alternative for {k}')
            e.update(alternative=area,compare=comparison,reason=note)
        for k,(family,note) in json.loads((visual/'whole-comparisons.json').read_text()).items():
            if entries[k]['kind']!='Word':
                raise ValueError(f'Check word proposal {k}')
            entries[k].update(proposal=family,reason=note)
        with self.lock:
            self.batch_stamp = batch_stamp
            self.data = dict(atlas=atlas, pages=pages, openings=self.openings, board={i:k for i,k in board.items() if k in entries},
                             questions=questions, doubts=doubts, entries=entries, scans=available, pending=pending, pairs=pairs,
                             flagged=len(self.flagged), total=len(self.observations))

    def load(self):
        if not self.path.exists():
            return dict(version=1, revision=0, decisions={}, history=[])
        state = json.loads(self.path.read_text())
        if state['version'] != 1 or not isinstance(state['decisions'],dict):
            raise ValueError('Unrecognized review file. No changes written.')
        return state

    def desktop_catalog(self):
        if self.batch_stamp != release_stamp():
            self.scan()
        return dict(self.data, book=desktop_marks(book_stamp()),
                    outside=[int(r['ink']) for r in rows(PARALLEL/'outside.csv')])

    def snapshot(self):
        s = self.load()
        return dict(revision=s['revision'], decisions=s['decisions'],
                    undo=bool(s['history']) and s['history'][-1]['source'] != 'undo')

    def entry(self, key):
        return self.data['entries'][key]

    def evidence(self, key):
        e = self.entry(key)
        source = self.data['atlas']['scans'][e['scan']]
        return dict(id=key, **e, **{k:source[k] for k in ('width','height','folio','url','path','sha256')})

    def record(self, key, change, now, source):
        label, note = change['label'], change['note']
        if not isinstance(note,str) or len(note)>1500 or not isinstance(label,str) or len(label)>60:
            raise ValueError('Invalid label or note.')
        label, note = label.strip(), note.strip()
        if any(ord(c)<32 for c in label):
            raise ValueError('Invalid group name.')
        if key in self.data['pairs']:
            if label not in ('Together','Separate','Unsure',''):
                raise ValueError('Unknown comparison choice.')
            ids = self.data['pairs'][key]['images']
            kind = 'comparison'
        else:
            e = self.entry(key)
            if e.get('examples') or (e['kind']=='Pair' and key not in self.data['board'].values()):
                raise ValueError('Use the linked examples for this location.')
            ids = [key]
            kind = 'word' if e['kind']=='Word' else 'assignment'
        variant = change.get('variant', '')
        if not isinstance(variant,str) or len(variant)>60 or any(ord(c)<32 for c in variant):
            raise ValueError('Invalid form name.')
        if variant.strip() and (kind not in ('word','assignment') or not label):
            raise ValueError('A named form needs a group.')
        if not label and not note:
            return None
        entry = dict(kind=kind, label=label, note=note, updated=now, source=source,
                     evidence=[self.evidence(i) for i in ids])
        if variant.strip():
            entry['variant']=variant.strip()
        return entry

    def save(self, body):
        with self.lock:
            state = self.load()
            if body['revision'] != state['revision']:
                raise Conflict('Another tab saved changes. Reload before editing again.')
            now = datetime.now(timezone.utc).isoformat(timespec='seconds')
            source = body.get('source','editor')
            decisions = state['decisions']
            if source == 'undo':
                if not state['history'] or state['history'][-1]['source']=='undo':
                    raise ValueError('No recent edit to undo.')
                changes = state['history'][-1]['before']
            else:
                if source not in ('editor','import','proposal') or not isinstance(body['changes'],dict):
                    raise ValueError('Invalid change set.')
                if source in ('import','proposal') and decisions.keys() & body['changes'].keys():
                    raise Conflict('This would replace a saved decision. Reload first.')
                changes = {key:self.record(key,v,now,source) for key,v in body['changes'].items()}
            if not changes:
                raise ValueError('No changes to save.')
            before = {k: decisions.get(k) for k in changes}
            for k, v in changes.items():
                if v is None:
                    decisions.pop(k,None)
                else:
                    decisions[k] = v
            state['revision'] += 1
            state['history'].append(dict(at=now, source=source, before=before))
            atomic(self.path,json.dumps(state,ensure_ascii=False,indent=2)+'\n')
            return self.snapshot()

    def opening(self, index, context=False):
        ref = self.openings[index]
        path = REVIEW.parent / 'details' / (ref['detail']+'.png')
        if digest(path, signature(path)) != ref['sha256']:
            raise ValueError('Opening detail changed')
        if context:
            return path.read_bytes()
        x,y,a,b = ref['area']
        cx,cy = (x+a)//2-ref['x'], (y+b)//2-ref['y']
        half = max((a-x)//2+20, (b-y)*3//4+18)
        h = round(half*0.71)
        with Image.open(path) as im:
            l,t = max(0,min(cx-half,im.width-2*half)), max(0,min(cy-h,im.height-2*h))
            buf = io.BytesIO()
            im.crop((l,t,min(im.width,l+2*half),min(im.height,t+2*h))).save(buf,'PNG')
            return buf.getvalue()

    def image(self, key, wide, detail=False, span=False, other_view=False):
        entry = self.entry(key)
        if other_view:
            entry = entry['otherView']
        src = self.index[entry['scan']]
        path = ROOT / src['file']
        if not verified(path,src):
            raise ValueError('This scan changed. Rescan the folder.')
        x1,y1,x2,y2 = entry['area']
        if other_view:
            extent = entry['area']
        elif detail:
            # Use a common scale across each row, including its saved reference.
            cx,cy = (x1+x2)//2, (y1+y2)//2
            w,h = (211,145) if span or entry.get('wide') else (96,68)
            # A long opening can extend through several neighbouring runs.
            w,h = max(w,x2-cx+6),max(h,y2-cy+6)
            extent = (cx-w,cy-h,cx+w,cy+h)
        elif wide:
            extent = (x1-500,y1-185,x2+650,y2+200)
        elif 'crop' in entry:
            extent = entry['crop']
        else:
            extent = (x1-65,y1-105,x2+65,y2+65)
        with self.image_lock:
            im = full_scan(path, signature(path))
            rect = (max(0,extent[0]),max(0,extent[1]),min(im.width,extent[2]),min(im.height,extent[3]))
            piece = im.crop(rect)
        buf = io.BytesIO()
        piece.save(buf,'PNG',compress_level=2)
        return buf.getvalue(), rect


class Handler(BaseHTTPRequestHandler):
    def log_message(self,*args):
        pass

    def respond(self, data, mime='application/json', status=200, **headers):
        if mime=='application/json':
            data=json.dumps(data,ensure_ascii=False).encode()
        self.send_response(status)
        self.send_header('Content-Type',mime)
        self.send_header('Content-Length',str(len(data)))
        self.send_header('Cache-Control','no-store')
        self.send_header('Referrer-Policy','no-referrer')
        self.send_header('X-Content-Type-Options','nosniff')
        self.send_header('Content-Security-Policy',"default-src 'self'; style-src 'self' 'unsafe-inline'; font-src 'self'; img-src 'self' blob:; frame-ancestors 'none'; base-uri 'none'")
        for k,v in headers.items():
            self.send_header(k.replace('_','-'),v)
        self.end_headers()
        self.wfile.write(data)

    def serve(self):
        s=self.server
        if self.headers.get('Host') != s.host:
            return self.respond('Invalid host',status=403)
        path=urlsplit(self.path).path
        if path=='/open/'+s.key:
            return self.respond(b'', 'text/plain',303,Location='/',
                Set_Cookie=f'{s.cookie}={s.key}; Path=/; HttpOnly; SameSite=Lax')
        cookie=SimpleCookie(self.headers.get('Cookie',''))
        if s.cookie not in cookie or not secrets.compare_digest(cookie[s.cookie].value,s.key):
            return self.respond(b'Open Voynich Dictionary from the desktop to reconnect.', 'text/plain',403)
        editor=s.editor
        if self.command=='POST':
            if (self.headers.get('Origin')!='http://'+s.host or
                self.headers.get_content_type()!='application/json'):
                return self.respond('Invalid origin',status=403)
            length=int(self.headers.get('Content-Length','0'))
            if not 0 < length < 1000000:
                return self.respond('Invalid request length',status=400)
            body=json.loads(self.rfile.read(length))
            if path=='/save':
                return self.respond(editor.save(body))
            if path=='/rescan':
                editor.scan()
                return self.respond(editor.desktop_catalog())
        elif path=='/favicon.ico':
            return self.respond(b'', 'image/x-icon',204)
        elif path in ('/font/forms.css','/font/MS408Forms.ttf'):
            mime = 'font/ttf' if path.endswith('.ttf') else 'text/css; charset=utf-8'
            return self.respond((FONT/Path(path).name).read_bytes(), mime)
        elif re.fullmatch(r'/visual/g7/plate/[0-9]{3}\.jpg',path):
            image=ROOT/'analysis/parallel/plates'/Path(path).name
            return self.respond(image.read_bytes(),'image/jpeg')
        elif re.fullmatch(r'/visual/g7/(?:index\.html|catalogue\.js|forms\.(?:css|js)|(?:catalogue|runs|sources)\.tsv|packets/(?:arm576|(?:0[1-9]|10)-(?:0[1-9]|1[0-6]))\.png)',path):
            media={'.html':'text/html', '.js':'text/javascript', '.css':'text/css', '.tsv':'text/tab-separated-values', '.png':'image/png'}
            return self.respond((HERE/path[1:]).read_bytes(),media[Path(path).suffix])
        elif path in ('/visual/reader-guide/index.html', '/visual/reader-guide/key.png', '/visual/reader-guide/g3.png',
                      '/visual/reader-guide/variants.png', '/visual/reader-guide/examples.tsv'):
            media = {'.png':'image/png', '.tsv':'text/tab-separated-values', '.html':'text/html'}
            return self.respond((HERE/path[1:]).read_bytes(), media[Path(path).suffix])
        elif path in ('/atlas.js','/atlas.css'):
            return self.respond((HERE/path[1:]).read_bytes(),'text/javascript' if path.endswith('.js') else 'text/css')
        elif path.startswith('/original/'):
            n=path.split('/')[-1]
            if n not in editor.index:
                return self.respond('Unknown scan',status=404)
            src=editor.index[n]
            original=ROOT/src['file']
            if not verified(original,src):
                raise ValueError('Rescan the folder.')
            return self.respond(original.read_bytes(),'image/tiff',
                                Content_Disposition=f'attachment; filename="{original.name}"')
        elif path.startswith('/overview/'):
            n=path.split('/')[-1]
            if n not in editor.index:
                return self.respond('Unknown scan',status=404)
            return self.respond((HERE/'corpus'/'overview'/f'{int(n):03}.jpg').read_bytes(),'image/jpeg')
        elif path in ('/','/app.js','/style.css'):
            name,mime={'/':('index.html','text/html'),'/app.js':('app.js','text/javascript'),
                       '/style.css':('style.css','text/css')}[path]
            return self.respond((HERE/name).read_bytes(),mime+'; charset=utf-8')
        elif path=='/catalog':
            return self.respond(editor.desktop_catalog())
        elif path=='/state':
            return self.respond(editor.snapshot())
        elif path.startswith('/coverage/'):
            _,_,n,i=path.split('/')
            row=editor.data['atlas']['coverage'][n]['rows'][int(i)]
            src=editor.index[n]
            original=ROOT/src['file']
            if not verified(original,src):
                raise ValueError('Rescan the folder.')
            x,y,a,b=row['area']
            with editor.image_lock:
                im=full_scan(original,signature(original))
                rect=(max(0,x-125),max(0,y-90),min(im.width,a+125),min(im.height,b+90))
                strip=im.crop(rect)
                if strip.width>3200 or strip.height>1600:
                    strip.thumbnail((3200,1600))
            buf=io.BytesIO()
            strip.save(buf,'PNG',compress_level=2)
            return self.respond(buf.getvalue(),'image/png')
        elif path.startswith('/line/'):
            line = editor.data['pages'][int(path.split('/')[-1])]
            src = editor.index[line['scan']]
            path = ROOT / src['file']
            if not verified(path,src):
                raise ValueError('Rescan the folder.')
            with editor.image_lock:
                strip = full_scan(path, signature(path)).crop(line['strip'])
            buf = io.BytesIO()
            strip.save(buf,'PNG',compress_level=2)
            return self.respond(buf.getvalue(),'image/png')
        elif path.startswith(('/opening/', '/passage/')):
            i = path.split('/')[-1]
            if i.isdecimal() and int(i) < len(editor.openings):
                return self.respond(editor.opening(int(i),path.startswith('/passage/')), 'image/png')
        elif path.startswith('/other-view/'):
            key=path.split('/')[-1]
            if not editor.data['entries'].get(key,{}).get('otherView'):
                return self.respond('Unknown comparison',status=404)
            png,_=editor.image(key,False,other_view=True)
            return self.respond(png,'image/png')
        elif path.startswith(('/image/','/context/','/detail/','/span/')):
            png, rect=editor.image(path.split('/')[2],path.startswith('/context/'),
                                     path.startswith(('/detail/','/span/')),path.startswith('/span/'))
            return self.respond(png,'image/png',X_Box=','.join(map(str,rect)))
        return self.respond('Unknown resource',status=404)

    def do_GET(self):
        try:
            self.serve()
        except (BrokenPipeError,ConnectionResetError):
            pass
        except Conflict as err:
            self.respond(str(err),status=409)
        except (ValueError,TypeError,KeyError,IndexError,OSError) as err:
            self.respond(str(err),status=400)

    do_POST=do_GET


def server(path):
    service=ThreadingHTTPServer(('127.0.0.1',0),Handler)
    service.host='127.0.0.1:'+str(service.server_port)
    service.key=secrets.token_urlsafe(32)
    service.cookie='ms408_'+str(service.server_port)
    service.editor=Editor(path)
    return service


if __name__=='__main__':
    os.umask(0o077)
    private=Path(os.environ['XDG_RUNTIME_DIR'])/'ms408-inventory-editor.html'
    with server(HERE/'decisions.json') as app:
        url='http://'+app.host+'/open/'+app.key
        atomic(private,f'<meta http-equiv="refresh" content="0;url={url}">')
        try:
            app.serve_forever()
        finally:
            private.unlink(missing_ok=True)
