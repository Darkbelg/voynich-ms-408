from io import BytesIO
from pathlib import Path
import json
import tempfile
import unittest
from types import SimpleNamespace
from urllib.parse import urljoin

from PIL import Image, ImageChops

from sequences import matches
from editor import Editor, Conflict, Handler, FONT, HERE, ROOT, REVIEW, digest, signature, rows
from indexing import ledger, read_passage, link_rings, REGISTERS


class ReviewTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.folder = tempfile.TemporaryDirectory()
        cls.e = Editor(Path(cls.folder.name)/'test.json')

    @classmethod
    def tearDownClass(cls):
        cls.folder.cleanup()

    def setUp(self):
        self.e.path.unlink(missing_ok=True)

    def test_dictionary_display_keys(self):
        atlas = self.e.data['atlas']
        signs = atlas['signs']
        for group, card in atlas['readerGuide'].items():
            self.assertEqual(signs[group], dict(code=card['code'], symbol=card['symbol']))
        for group, _, mark, _ in json.loads((HERE/'visual/symbols/map.json').read_text()):
            self.assertEqual(signs[group]['symbol'], mark)
        key = 'ink-131111'
        saved = self.e.save(dict(revision=0, changes={key:dict(label='Group 3', variant='G3b', note='')}))
        record = saved['decisions'][key]
        self.assertEqual((record['label'],record['variant']), ('Group 3','G3b'))
        self.assertNotIn('signs',record['evidence'][0])

    def test_book_is_a_read_only_desktop_layer(self):
        data = self.e.desktop_catalog()
        by_ink = {}
        for m in data['book']:
            for n in [m['id'], *m['aliases']]:
                by_ink.setdefault(n, []).append(m)
            if m['status']=='form':
                self.assertEqual(m['code'], data['atlas']['signs'][m['group']]['code'])
                self.assertTrue(m['symbol'])
        indexed = {f[0] for line in data['pages'] if line['visual'] for f in line['forms']}
        self.assertFalse(by_ink.keys() & set(data['outside']))
        self.assertEqual(indexed, by_ink.keys() | set(data['outside']))
        self.assertEqual([m['code'] for m in by_ink[195038015]], ['G296','G2'])
        self.assertEqual([m['part'] for m in by_ink[195038015]], [1,2])
        self.assertEqual(by_ink[201024023], by_ink[201024025])
        self.assertEqual(by_ink[201024025][0]['code'], 'G6')
        self.assertEqual(by_ink[114017005][0]['code'], 'G26')
        self.assertEqual(by_ink[131046][0]['variant'], 'G3b')
        self.assertEqual(by_ink[131149][0]['variant'], 'G3a')
        self.assertEqual(by_ink[5016005][0]['slants'], 0)
        self.assertEqual(by_ink[5016005][0]['symbol'], '?')
        self.assertIn('G63a', {m.get('variant') for m in data['book']})
        self.assertIn('G9b', {m.get('returnVariant') for m in data['book']})
        self.assertNotIn('book', self.e.data)
        key = 'ink-114017005'
        saved = self.e.save(dict(revision=0, changes={key:dict(label='Group 7', note='test')}))
        self.assertEqual(saved['decisions'][key]['evidence'][0]['proposal'], 'Held aside')
        self.assertIs(data['book'], self.e.desktop_catalog()['book'])
        self.assertEqual(by_ink[114017005][0]['code'], 'G26')

    def test_local_font_routes(self):
        # Exercise the authenticated routes without opening a socket.
        host = '127.0.0.1:1234'
        request = SimpleNamespace(command='GET', server=SimpleNamespace(
            host=host, cookie='test', key='abc', editor=self.e),
            headers={'Host':host}, respond=lambda data, mime=None, status=200, **kw: (status,mime,data))
        request.path = '/font/MS408Forms.ttf'
        self.assertEqual(Handler.serve(request)[0],403)
        request.headers['Cookie']='test=abc'
        for name,mime in [('forms.css','text/css; charset=utf-8'), ('MS408Forms.ttf','font/ttf')]:
            request.path = '/font/'+name
            self.assertEqual(Handler.serve(request),(200,mime,(FONT/name).read_bytes()))
        request.path = '/font/../editor.py'
        self.assertEqual(Handler.serve(request)[0],404)
        for page in ('index.html','visual/g7/index.html','visual/reader-guide/index.html'):
            source = HERE/page
            href = ('../../' if page=='index.html' else '../../../../')+'font/forms.css'
            self.assertIn(f'href="{href}"',source.read_text())
            self.assertEqual((source.parent/href).resolve(), FONT/'forms.css')
            self.assertEqual(urljoin('http://'+host+'/'+page,href),'http://'+host+'/font/forms.css')

    def test_rim_wraps_across_interleaved_sectors(self):
        first = [101001,1,1,'start','clear']
        last = [101002,2,2,'clear','end']
        next_sector = [101101,3,3,'start','end']
        other = [101301,4,4,'start','end']
        spans = [first,last,other,next_sector]
        links = {}
        link_rings(spans,[[10,11,'pc'],[13,13,'c']],links)
        self.assertEqual(last[4], 'possible')
        self.assertEqual(next_sector[3:5], ['possible','clear'])
        self.assertEqual(first[3], 'clear')
        self.assertEqual(links['101001']['previous'],101101)
        self.assertEqual(links['101301'],dict(previous=101301,next=101301))
        with self.assertRaises(ValueError):
            link_rings(spans,[[10,11,'cc']],links)
        with self.assertRaises(ValueError):
            link_rings(spans,[[10,11,'c']],links)

    def test_insert_preserves_existing_ids(self):
        atlas = {'scans':{'1':dict(width=400,height=400)}}
        path = Path(self.folder.name)/'001.txt'
        sample = ('@ 10 0 0 400 400 | short trace\n'
                  'possible - 3#999:20,40,50,80 87:50,60,75,80\n'
                  'end - 64:110,30,145,80\n')
        path.write_text(sample)
        lines,words = read_passage(path,atlas)
        self.assertEqual(lines[0]['memberOrder'],{'101001':[1010999,1010001]})
        self.assertEqual(words[1][1:3],[1010002,1010002])
        path.write_text(sample.replace('#999','#1'))
        with self.assertRaises(ValueError):
            read_passage(path,atlas)

    def test_trace_without_a_plausible_comparison(self):
        atlas = {'scans':{'1':dict(width=400,height=400)}}
        path = Path(self.folder.name)/'001.txt'
        sample = '@ 951 0 0 400 400\nend ? ?:20,40,50,80'
        path.write_text(sample)
        with self.assertRaises(ValueError):
            read_passage(path,atlas)
        path.write_text(sample+' | speck on exposed fibre')
        lines,words = read_passage(path,atlas)
        self.assertEqual(lines[0]['forms'][0][3],'Held aside')
        self.assertEqual(words[0][-1],'Held aside')
        self.assertEqual(atlas['noComparison'],{'1951001':'speck on exposed fibre'})

    def test_other_view_is_not_an_extra_word(self):
        key='phrase-15196401'
        view = self.e.entry(key)['otherView']
        self.assertEqual(view['scan'],'153')
        self.assertEqual(self.e.entry(key)['scan'],'151')
        png,rect=self.e.image(key,False,other_view=True)
        self.assertEqual(list(rect),[2167,2966,2367,3158])
        with Image.open(BytesIO(png)) as im:
            self.assertEqual(im.size,(200,192))
        self.assertEqual(self.e.entry('ink-151951001')['wordKey'],'phrase-15195101')
        self.assertEqual(self.e.entry('phrase-15195101')['members'],[151951999,151951001])

    def test_manual_rotation_does_not_change_boundaries(self):
        atlas = {'scans':{'1':dict(width=400,height=400)}}
        path = Path(self.folder.name)/'001.txt'
        sample = ('@ 10 0 0 400 400 | clockwise around outer ring\n'
                  'possible^~75 - 87:330,104,351,133\n'
                  'end~-90 - 64:310,210,379,250\n')
        path.write_text(sample)
        lines,words = read_passage(path,atlas)
        angles = lines[0].pop('rotations')
        self.assertEqual(angles,{str(words[0][0]):75,str(words[1][0]):-90})
        path.write_text(sample.replace('~75','').replace('~-90',''))
        self.assertEqual(read_passage(path,atlas),(lines,words))
        path.write_text(sample.replace('~75','~750'))
        with self.assertRaises(ValueError):
            read_passage(path,atlas)

    def test_examples_are_original_pixels(self):
        count=0
        for key,entry in self.e.data['entries'].items():
            if key not in self.e.crops:
                continue
            original=REVIEW/'site/dist'/(key+'.png')
            self.assertEqual(self.e.crops[key]['sha256'],digest(original,signature(original)))
            png,rect=self.e.image(key,False)
            self.assertEqual(list(rect),entry['crop'])
            with Image.open(original) as previous, Image.open(BytesIO(png)) as current:
                self.assertEqual(current.size,previous.size)
                self.assertIsNone(ImageChops.difference(previous,current).getbbox())
            count+=1
        self.assertEqual(count,38)

    def test_more_pairs(self):
        cases=json.loads((HERE/'comparisons.json').read_text())
        self.assertEqual(len(self.e.data['pairs']),3+len(cases))
        for case in cases:
            pair=self.e.data['pairs'][case['id']]
            with Image.open(ROOT/self.e.index[case['scan']]['file']) as im:
                sizes=set()
                for key,side in zip(pair['images'],case['sides']):
                    png,rect=self.e.image(key,False)
                    self.assertEqual(list(rect),side['crop'])
                    l,t,r,b=rect
                    x,y,a,d=side['area']
                    self.assertTrue(l<x<a<r and t<y<d<b)
                    with Image.open(BytesIO(png)) as current:
                        sizes.add(current.size)
                        self.assertIsNone(ImageChops.difference(im.crop(rect),current).getbbox())
                self.assertEqual(len(sizes),1)
        old={'label':'Unsure','note':'Earlier choice'}
        new={'label':'Together','note':'New choice'}
        first=self.e.save(dict(revision=0,changes={'f75r-bends':old}))
        k=cases[0]['id']
        self.e.save(dict(revision=1,changes={k:new}))
        saved=Editor(self.e.path).snapshot()['decisions']
        self.assertEqual(saved['f75r-bends'],first['decisions']['f75r-bends'])
        self.assertEqual([v['area'] for v in saved[k]['evidence']],
                         [s['area'] for s in cases[0]['sides']])

    def test_openings_are_references(self):
        data=self.e.data
        topic=next(t for t in data['doubts'] if t['id']=='wide-span')
        self.assertIn(69, topic['references'])
        self.assertTrue({70,71}.isdisjoint(topic['references']))
        for i,ref in enumerate(data['openings']):
            with Image.open(BytesIO(self.e.opening(i,True))) as im:
                l,t,r,b=ref['area']
                self.assertTrue(ref['x']<=l<r<=ref['x']+im.width)
                self.assertTrue(ref['y']<=t<b<=ref['y']+im.height)
            with Image.open(BytesIO(self.e.opening(i))) as thumb:
                thumb.verify()

    def test_page_index(self):
        data = self.e.data
        for line in data['pages']:
            l,t,r,d = line['strip']
            for n,region,area,group,note in line['forms']:
                a,b,x,y = area
                self.assertTrue(l<=a<x<=r and t<=b<y<=d)
                k=data['board'][str(n)]
                self.assertEqual(self.e.evidence(k)['area'],area)
                self.assertEqual(self.e.evidence(k)['proposal'],group)
            if 'question' in line:
                q=line['question']
                self.assertTrue(set(q['targets'])<=set(q['compare']))
                self.assertTrue(set(q['targets'])<={row[0] for row in line['forms']})
                for _,groups,*variants in q['choices']:
                    self.assertEqual(len(groups),len(q['targets']))
                    for names in variants:
                        self.assertEqual(len(names),len(q['targets']))
        self.assertFalse(self.e.snapshot()['decisions'])

    def test_board(self):
        board=self.e.data['board']
        topics=self.e.data['doubts']
        self.assertEqual(len({t['id'] for t in topics}),len(topics))
        items=[i for t in topics for i in t['items']]
        parts=json.loads((HERE/'visual/part-references.json').read_text())
        self.assertEqual(len(board),52+len(items)+len(parts)+sum(len(line["forms"]) for line in self.e.data["pages"]))
        self.assertEqual(len(set(board.values())),len(board))
        for number,address,area in items:
            entry=self.e.data['entries'][board[str(number)]]
            self.assertEqual(entry['dictionary'],address)
            l,t,r,b=entry['originalArea']
            x,y,a,d=area
            self.assertTrue(x<r and a>l and y<b and d>t)
        old=self.e.save(dict(revision=0,changes={'f87r-top':dict(label='Together',note='')}))
        changes={board[k]:dict(label='Test group',note='') for k in ['5','11','25']}
        new=self.e.save(dict(revision=1,changes=changes))
        self.assertEqual(new['decisions']['f87r-top'],old['decisions']['f87r-top'])
        for key in changes:
            self.assertEqual(new['decisions'][key]['label'],'Test group')
        undone=self.e.save(dict(revision=2,source='undo'))
        self.assertEqual(undone['decisions'],old['decisions'])

    # Rendering all 150,000+ detail PNGs in a single test can take several
    # minutes. Allow separate runs while still testing every board entry.
    def check_board_details(self, first, last):
        board = self.e.data['board']
        for key in board.values():
            entry=self.e.data['entries'][key]
            if not first <= int(entry['scan']) <= last:
                continue
            png,(l,t,r,b)=self.e.image(key,False,detail=True)
            x,y,a,d=entry['area']
            # A clipped neighbour at x=0 has no photograph left of its centre.
            source=self.e.data['atlas']['scans'][entry['scan']]
            w,h=(211,145) if entry.get("wide") else (96,68)
            cx,cy=(x+a)//2,(y+d)//2
            w,h=max(w,a-cx+6),max(h,d-cy+6)
            self.assertEqual((l,t,r,b),(max(0,cx-w),max(0,cy-h),
                                         min(source['width'],cx+w),min(source['height'],cy+h)))
            self.assertTrue(l<=x<a<=r and t<=y<d<=b)

    def test_board_details_001_075(self):
        self.check_board_details(1,75)

    def test_board_details_076_136(self):
        self.check_board_details(76,136)

    def test_board_details_137_180(self):
        self.check_board_details(137,180)

    def test_board_details_181_213(self):
        self.check_board_details(181,213)

    def test_f1r_lines(self):
        regions = {r['box']: [int(r[k]) for k in ('x0','y0','x1','y1')]
                   for r in rows(HERE.parent/'09-structures/boxes.csv') if r['scan']=='3'}
        lines = [line for line in self.e.data['pages'] if line['scan']=='3' and line['line']<=24]
        self.assertEqual([line['line'] for line in lines],list(range(1,25)))
        for line in lines:
            l,t,r,b = line['strip']
            for n,region,area,group,note in line['forms']:
                entry=self.e.data['entries'][f'ink-{n}']
                x,y,a,d = area
                self.assertTrue(l<=x<a<=r and t<=y<d<=b,n)
                u,v,w,h = regions[entry['dictionary']]
                self.assertTrue(x<w and a>u and y<h and d>v,n)
                for u,v,w,h in line.get('parts',{}).get(str(n),[]):
                    self.assertTrue(x<=u<w<=a and y<=v<h<=d,n)
            q=line.get('question')
            if q:
                for n in q['compare']:
                    self.assertIn(str(n),self.e.data['board'])
                for n,guide in q.get('guides',{}).items():
                    x,y,a,d=self.e.data['entries']['ink-'+n]['area']
                    u,v,w,h=guide
                    self.assertTrue(x<=u<w<=a and y<=v<h<=d,n)

    def test_saved_ink_and_questions(self):
        pages = self.e.data['pages']
        for path in sorted((HERE/'pages').glob('*.json')):
            old = json.loads(path.read_text())
            current, = [l for l in pages if (l['scan'],l['line'])==(old['scan'],old['line'])]
            for key in ('forms','question','comparison','mapRow','strip'):
                self.assertEqual(current.get(key),old.get(key))
            if current.get('saved'):
                self.assertEqual(current['saved'],path.name)
                for n,*_ in current['forms']:
                    entry = self.e.entry('ink-'+str(n))
                    self.assertIn(n,self.e.entry(entry['wordKey'])['members'])

    def test_sequences_stop_at_line_breaks(self):
        def form(n, label):
            return [n, 1, [1, 2, 3, 4], label, '']
        lines = [dict(forms=[form(1, 'Bare')]),
                 dict(forms=[form(2, 'Marked'), form(3, 'Held aside'), form(4, 'Marked')])]
        pattern = ['Bare', 'Marked']
        self.assertEqual(list(matches(lines, {}, pattern)), [])
        hits = list(matches(lines, {'ink-3': {'label': 'Bare'}}, pattern))
        self.assertEqual(hits, [(lines[1], lines[1]['forms'][1:])])

    def test_question_coverage(self):
        questions=self.e.data['questions']
        keys=[key for q in questions for key in q['pairs']]
        self.assertCountEqual(keys, self.e.data['pairs'].keys())
        self.assertEqual(len(set(q['distinction'] for q in questions)),len(questions))
        for key in ['f104v-next','f8v-arches']:
            q=next(q for q in questions if key in q['pairs'])
            self.assertTrue(q['reference'])

    def test_reopen_and_undo(self):
        change={'label':'Separate','note':'Test only'}
        snapshot=self.e.save(dict(revision=0,changes={'f87r-top':change}))
        self.assertEqual(Editor(self.e.path).snapshot(),snapshot)
        self.assertEqual(len(snapshot['decisions']['f87r-top']['evidence']),2)
        with self.assertRaises(Conflict):
            self.e.save(dict(revision=0,changes={'f87r-top':change}))
        with self.assertRaises(Conflict):
            self.e.save(dict(revision=1,source='import',changes={'f87r-top':change}))
        self.assertEqual(self.e.save(dict(revision=1,source='undo'))['decisions'],{})

    def test_ambiguous_window(self):
        first,second=self.e.data['entries']['w1349']['examples']
        a={'label':'Example A','note':'Example observation'}
        b={'label':'Example B','note':''}
        with self.assertRaises(ValueError):
            self.e.save(dict(revision=0,changes={first:a,'w1349':b}))
        self.assertFalse(self.e.path.exists())
        self.e.save(dict(revision=0,changes={first:a,second:b}))
        self.e.save(dict(revision=1,changes={first:b}))
        state=self.e.save(dict(source='undo',revision=2))
        self.assertEqual(state['decisions'][first]['label'],'Example A')
        self.assertEqual(state['decisions'][second]['label'],'Example B')

    def test_f1v_locations(self):
        lines=[l for l in self.e.data['pages'] if l['scan']=='4' and l['line']<=20]
        self.assertEqual([l['line'] for l in lines],list(range(1,21)))
        self.assertEqual([f[0] for l in lines for f in l['forms']],list(range(754,1068)))
        regions={r['box']:[int(r[k]) for k in ('x0','y0','x1','y1')]
                 for r in rows(HERE.parent/'09-structures/boxes.csv') if r['scan']=='4'}
        for line in lines:
            for n,region,(x,y,a,b),group,obs in line['forms']:
                l,t,r,d=regions[region]
                self.assertTrue(x<r and y<d and a>l and b>t,n)
        self.assertEqual(set(regions)-{f[1] for l in lines for f in l['forms']},{'G2.1'})

    def test_visual_dictionary(self):
        a=self.e.data['atlas']
        self.assertEqual(set(a['scans']),set(map(str,range(1,214))))
        self.assertFalse({'rows','sets','links','reviewed'} & a.keys())
        self.assertNotIn('ink-24421',self.e.data['entries'])
        pages=[line for line in self.e.data['pages'] if line['visual']]
        self.assertEqual([(l['scan'],l['line']) for l in pages[:4]],[('203',1),('203',2),('203',3),('194',1)])
        forms={f[0]:f for l in pages for f in l['forms']}
        refs=set(map(int,a['manualRefs']))
        unmatched=set(map(int,a.get('noComparison',{})))
        self.assertFalse(refs & unmatched)
        self.assertEqual(refs | unmatched,{n for n,f in forms.items() if f[3]=='Held aside'})
        for n in unmatched:
            self.assertTrue(a['noComparison'][str(n)])
            self.assertIn(a['noComparison'][str(n)],forms[n][4])
        for n,refs in a['manualRefs'].items():
            self.assertTrue(set(refs)<=forms.keys() and int(n) not in refs and 1<=len(set(refs))==len(refs)<=2)
        for group,n in a['covers'].items():
            self.assertEqual(forms[n][3],group)
        for case in a['cases']:
            self.assertIn(case['number'],case['compare'])
            self.assertTrue(set(case['compare'])<=forms.keys())
        for case in a['sequences']:
            for ids,prefix,title in case['examples']:
                self.assertTrue(0<prefix<=len(ids))
                self.assertTrue(any(ids==[f[0] for f in l['forms'][i:i+len(ids)]]
                           for l in pages for i in range(len(l['forms']))))
        for n in a['structures']:
            line=next(l for l in pages if str(n) in l.get('parts',{}))
            self.assertGreater(len(line['parts'][str(n)]),1)
            x,y,r,b=forms[n][2]
            for u,v,w,h in line['parts'][str(n)]:
                self.assertTrue(x<=u<w<=r and y<=v<h<=b)

    def test_earlier_part_number(self):
        data=self.e.data
        part=data['entries'][data['board']['126066004']]
        main=data['entries']['ink-126066003']
        self.assertEqual(part['within'],126066003)
        self.assertEqual(part['wordKey'],main['wordKey'])
        self.assertEqual(part['area'],[1926,2237,1967,2268])
        self.assertEqual(main['earlierParts'],[126066004])
        self.assertEqual(data['entries'][main['wordKey']]['members'],
                         [126066001,126066002,126066003,126066005])

    def test_two_dictionaries(self):
        atlas=self.e.data['atlas']
        entries=self.e.data['entries']
        self.assertEqual(len(set(atlas['words'])),len(atlas['words']))
        used=[]
        for key in atlas['words']:
            word=entries[key]
            self.assertEqual(word['kind'],'Word')
            left,top,right,bottom=word['area']
            self.assertEqual(len(word['gaps']),2)
            for n in word['members']:
                sign=entries[f'ink-{n}']
                self.assertEqual(sign['wordKey'],key)
                self.assertEqual(sign['scan'],word['scan'])
                x,y,a,b=sign['area']
                self.assertTrue(left<=x<a<=right and top<=y<b<=bottom)
                used.append(n)
        self.assertCountEqual(used,[f[0] for l in self.e.data['pages'] if l['visual'] for f in l['forms']])
        changes={'phrase-12':dict(label='Test family',note='Trial',variant='Short')}
        saved=self.e.save(dict(revision=0,changes=changes))
        self.assertEqual(list(saved['decisions']),['phrase-12'])
        entry=saved['decisions']['phrase-12']
        self.assertEqual(entry['kind'],'word')
        self.assertEqual(entry['evidence'][0]['members'],list(range(131111,131117)))
        self.assertEqual(entries['ink-131111']['proposal'],'Group 1')
        self.assertEqual(self.e.save(dict(revision=1,source='undo'))['decisions'],{})

    def test_upper_links_and_nonletters(self):
        a = self.e.data['atlas']
        entries = self.e.data['entries']
        self.assertEqual(len(a['spans']),11)
        self.assertEqual(len(a['features']),38)
        self.assertTrue(set(map(int,a['features'])).isdisjoint(a['structures']))
        for g,ids in a['reviewedForms'].items():
            for n in ids:
                self.assertEqual(entries[f'ink-{n}']['proposal'],g,n)
                self.assertNotIn(n,a['structures'])
        self.assertTrue({160001001,160007007,141032001} <= set(a['reviewedForms']['Group 7']))
        self.assertEqual(a['spans']['176033001']['feet'],[176033002,176033008])
        self.assertEqual(entries['ink-176033002']['proposal'],'Group 87')
        self.assertEqual(entries['ink-176033008']['proposal'],'Marked')
        for n,span in a['spans'].items():
            self.assertEqual(a['features'][n],'High link')
            for foot in span['feet']:
                if foot:
                    self.assertIn(entries[f'ink-{foot}']['wordKey'],[f'phrase-{w}' for w in span['words']])
            self.assertTrue(set(span['marked']) <= set(span['feet']))
        for k,role in a['features'].items():
            if role!='High link':
                self.assertEqual(entries[entries['ink-'+k]['wordKey']]['proposal'],'Held aside')

    def test_release_ledger(self):
        atlas=self.e.data['atlas']
        pages,total=ledger(self.e)
        self.assertEqual(len(pages),213)
        self.assertEqual(total['locations'],total['signs']+total['combinations']+total['held']+total['features'])
        self.assertEqual(len(atlas['words']),total['words']+total['uncertain_runs'])
        for rec in [total, *(total[k] for k in REGISTERS)]:
            for unit in ('word','sign'):
                once=rec[unit+'_groups_seen_once']
                distinct=rec[unit+'_groups']
                self.assertLessEqual(once,distinct)
                self.assertGreaterEqual(rec[unit+'s'],once+2*(distinct-once))
        self.assertEqual(total['pending_drafts'],len(atlas['drafts']))
        self.assertEqual(total['full_lines'],sum(p['full_lines'] for p in pages))
        self.assertEqual(total['no_visible_writing'],sum(p['unwritten'] for p in pages if p['status']=='indexed'))
        for field in ('linked_segments','locations','signs','combinations','held','features','words','uncertain_runs','doubtful_breaks'):
            self.assertEqual(total[field],sum(total[section][field] for section in REGISTERS))
        for p in pages:
            if p['status']=='indexed':
                info=atlas['progress'][p['scan']]
                self.assertTrue(info['verified'])
                if p['unwritten']:
                    self.assertFalse(p['locations'] or p['linked_segments'] or p['words'])
                self.assertFalse(p['draft'] or p['earlier_unlinked'])
                self.assertEqual(len(info['rows']),p['linked_segments'])
                self.assertEqual(len(set(info['rows'])-{None}),p['full_lines'])
                self.assertTrue((HERE/'visual'/info['review']).is_file())
            else:
                self.assertEqual(p['full_lines'],0)
                self.assertEqual(p['status']=='partial',bool(p['draft'] or p['linked_segments'] or p['earlier_unlinked']))

    def test_diagram_inscriptions(self):
        entries=self.e.data['entries']
        for wid in (12802401,12902701):
            word=entries[f'phrase-{wid}']
            self.assertEqual(word['register'],'inscriptions')
            self.assertEqual(word['proposal'],'Word 12802401')
            self.assertEqual(len(word['members']),6)
            self.assertEqual(entries[f"ink-{word['members'][1]}"]['proposal'],'Group 128024002')
        self.assertNotIn('register',entries['phrase-12902301'])

    def test_retained_examples(self):
        atlas=self.e.data['atlas']
        for n,page in atlas['coverage'].items():
            self.assertIn(n,atlas['scans'])
            self.assertTrue(page['notes'])
            for k in page['words']:
                e=self.e.evidence(k)
                self.assertEqual(e['kind'],'Word')
                self.assertEqual(e['path'],self.e.index[n]['file'])
                self.assertTrue(e['members'])
                for sign in e['members']:
                    child=self.e.evidence(sign)
                    self.assertEqual(child['parent'],k)
                    self.assertEqual(child['scan'],n)
                    self.assertEqual(child['kind'],'Sign')
                    self.assertEqual(child['sha256'],self.e.index[n]['sha256'])
                    if 'compare' in child:
                        self.assertIn(str(child['compare']),self.e.data['board'])
            for r in page['rows']:
                self.assertIn(r['kind'],('R','A'))
        k='manual-036-W1'
        for key in (k,k+'-S1'):
            data,box=self.e.image(key,False)
            with Image.open(ROOT/self.e.evidence(key)['path']) as src, Image.open(BytesIO(data)) as crop:
                self.assertIsNone(ImageChops.difference(src.crop(box),crop).getbbox())

    def test_offline_overviews(self):
        for k in self.e.data['atlas']['scans']:
            with Image.open(HERE/'corpus'/'overview'/f'{int(k):03}.jpg') as im:
                im.verify()

    def test_atlas_save(self):
        key='ink-131111'
        record=self.e.save(dict(revision=0,changes={key:dict(label='Test group',note='Test note')}))
        evidence=record['decisions'][key]['evidence'][0]
        self.assertEqual(evidence['scan'],'203')
        self.assertEqual(evidence['area'],[613,313,642,375])
        png,rect=self.e.image(key,True)
        with Image.open(ROOT/evidence['path']) as im, Image.open(BytesIO(png)) as cropped:
            self.assertIsNone(ImageChops.difference(im.crop(rect),cropped).getbbox())
        undo=self.e.save(dict(revision=1,source='undo'))
        self.assertEqual(undo['decisions'],{})

    def test_no_reserved_scans(self):
        excluded={start+i for start in [37,83,127,145,178,195] for i in range(6)}
        self.assertFalse(excluded.intersection(int(r['scan']) for r in self.e.observations))
        self.assertFalse(excluded.intersection(map(int,self.e.data['scans'])))


if __name__=='__main__':
    unittest.main()
