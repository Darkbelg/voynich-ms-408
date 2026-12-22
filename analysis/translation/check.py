"""Cross-table, local link, source digest and prediction integrity checks."""
from corpus import *
import hashlib
from urllib.parse import unquote,urlsplit
from markdown_it import MarkdownIt
def check():
    def table(name):
        return list(rows(HERE/(name+'.tsv')))
    def digest(p):
        with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
    for path in HERE.glob('*.sha256'):
        for line in path.read_text().splitlines():
            sha,name=line.split(None,1)
            p=ROOT/name if name.startswith('analysis/') else HERE/name
            assert digest(p)==sha,p
    for path in [path for folder in ('reask','tally','mixture','count','venus','planets','nineteen','crowns','blades','outlets')
                 for path in (HERE/folder).glob('*.sha256')]:
        for line in path.read_text().splitlines():
            sha,name=line.split(None,1)
            assert digest(path.parent/name)==sha,name
    for r in table('reask/photos'):
        assert digest(HERE/'reask'/r['plate'])==r['crop_hash'],r['plate']
        assert digest(ROOT/r['file'])==r['sha256'],r['file']
    eyes=table('reask/eyes')
    assert len({r['start'] for r in eyes})==39 and len({r['drawing'] for r in eyes})==26
    assert Counter(r['agreed'] for r in eyes)=={'a':17,'b':17,'u':4,'?':1}
    assert {r['drawing'] for r in eyes if r['agreed']=='a' and r['poppy']=='1'}=={'H010','H089','H121'}
    assert len({r['drawing'] for r in eyes if r['agreed']=='a' and r['poppy']=='0'})==11
    frames=table('reask/frames')
    assert len(frames)==39*38//2
    assert [(r['first'],r['second']) for r in frames if r['tips']=='aa' and int(r['length'])>=10]==[('88012011','112015014')]
    assert Counter(r['n'] for r in table('reask/echoes'))=={'2':34,'3':5}
    assert [r['step'] for r in table('reask/unbroken')]==['22','12','12']
    assert not any(int(r['strong']) for r in table('reask/drinks') if r['bath']=='1')
    for mode,n in [('index',209),('trial',185)]:
        cases=[r for r in table('reask/neighbours') if r['mode']==mode and r['bath']=='0']
        assert len(cases)==n and not any(int(r['different_count']) or int(r['caption_pair']) for r in cases)
        assert max(int(r['n']) for r in table('reask/series') if r['mode']==mode)==4
        terms={r['term']:r for r in table('reask/lupin-terms') if r['mode']==mode}
        assert terms['G64 G13.2']['panels']=='119' and terms['G3 G2 G87 G64 G75']['lupin']=='0'
        assert min(int(r['panels']) for r in terms.values() if r['in_both']=='1')>10
    for r in table('mixture/photos'):
        assert digest(HERE/'mixture'/r['plate'])==r['crop_hash'],r['plate']
        assert digest(HERE/'mixture'/r['file'])==r['sha256'],r['file']
    for suffix,archive in (('','first-divisions'),('-second','second-divisions'),('-third','third-divisions'),
                           ('-fourth','fourth-divisions'),('-fifth','fifth-divisions'),('-sixth','sixth-divisions')):
        for r in table('revisions/changes'+suffix):
            assert digest(HERE/'revisions'/archive/r['file'])==r['initial'],r['file']
    for r in table('local-files'):
        assert digest(ROOT/r['file'])==r['sha256'],r['file']
    for line in (HERE/'revisions/inputs.sha256').read_text().splitlines():
        sha,name=line.split(None,1)
        assert digest(HERE/name)==sha,name
    for r in table('venus/dates'):
        assert not r['error'] and digest(ROOT/r['file'])==r['sha256'],r
    photo=table('venus/photos')
    assert len({r['name'] for r in photo})==308
    assert {r['scan'] for r in table('outlets/back-to-back')}=={'150'}
    assert {r['scan'] for r in table('outlets/framed')}=={'151'}
    assert {r['slots'] for r in table('outlets/aligned')}=={'3 7 8'}
    assert {r['scan'] for r in table('outlets/aligned')}=={'149'}
    assert {r['ink'].split()[0] for r in table('outlets/spout') if r['four']=='1' and r['side']=='end'}=={
        '149101001','149102001','151101001','151106001'}
    for case,sites in [('arches',{'150001013'}),('pair',{'139011015','150004025'})]:
        assert {r['ink'].split()[0] for r in table('outlets/unbroken') if r['tag']==case}==sites
    assert {(r['scan'],r['n']) for r in table('outlets/refrains')}=={('140','4'),('142','3'),('154','3')}
    assert {r['places'] for r in table('outlets/refrains') if r['scan']=='140'}=={'7 5 6 9'}
    assert {r['scan'] for r in table('outlets/columns') if r['number']=='4' and int(r['length'])>=5}=={'120'}
    assert all(int(r['at_least_two'])<4 for r in table('outlets/elements') if r['target']=='1')
    assert {r['scan'] for r in table('outlets/rim')}=={'140'}
    assert not any(r['local'] for r in table('outlets/neighbours') if r['block'])
    assert {r['vessel'] for r in table('outlets/shelves') if r['root']==r['total'] and int(r['ring'])}=={'V20','V25','V41'}
    assert {r['name'] for r in photo} >= {'Capsules','Crowned plants','Beside the small plant','Above the double'}
    assert {r['scan'] for r in table('blades/leek-all') if r['term']=='together'}=={'163','196'}
    assert len({r['id'] for r in table('blades/class')})==238
    assert {r['scan'] for r in table('blades/order') if r['mode']=='index' and
        r['slants']=='G13.1' and r['first_whole']==r['second_whole']=='1'}=={'160','178'}
    assert not any(int(r['after']) or int(r['dose']) for r in table('blades/starred') if r['entry']=='196-15')
    assert {r['scan'] for r in table('blades/bath-ink') if r['mode']=='index' and
        r['name']=='fifteen'}=={'140','150'}
    for scene,counts in [('pools',(8,7,8,0,0)),('individual',(10,10,9,3,1))]:
        sample=[r for r in table('blades/bath') if r['mode']=='index' and r['scene'].startswith(scene+'_')]
        assert (len(sample),*(sum(int(r[col])>0 for r in sample) for col in ['long','short','eleven','bare11']))==counts
    assert {r['scan'] for r in table('blades/stock-pairs') if r['term']=='flip'}=={'176'}
    assert not any(int(r['success']) for r in table('blades/drink') if r['mode']=='index'
                   and r['test'] in ['plaster','short','drink','ointment'])
    assert {r['style']:r['observed'] for r in table('blades/ownership') if not r['without']
           and r['mode']=='index' and r['test']=='local'}=={'tips':'5','strict':'3'}
    assert len({r['plate'] for r in photo})==len(photo)
    for r in table('crowns/totals'):
        if r['corpus'] in ('all','HF'):assert int(r['close'])==1 and not int(r['exact'])
    assert all(r['minimum3']=='2' for r in table('double-audit/sensitivity') if r['collection']=='all')
    assert {(r['ink_a'],r['ink_b']) for r in table('double-audit/two-edits') if r['collection']=='HF'}=={
        ('53012003','178011004'),('88012005','178017032')}
    assert {r['first'] for r in table('crowns/next') if r['mode']=='index' and
        r['middle'] in ['G2 G87 G3 G75 / G87 G3 G13.2','G1 G87 G3 G75 / G87 G13.2']}=={'88012005','178017032'}
    assert not any(int(r['passed']) for r in table('crowns/forecast'))
    assert not any(int(r[key]) for r in table('crowns/partners') for key in ['short_trio','H094_trio','F011_to_3','F067_to_3'])
    assert {r['scan'] for r in table('crowns/ends') if r['kind']=='line'}=={'72','88','186','196'}
    assert {r['place'] for r in table('crowns/contexts') if r['mode']=='index' and int(r['pair'])}=={'178/2','178/2a','H051'}
    assert not any(int(r['together']) or int(r['near']) for r in table('crowns/swaps') if r['first']=='G2 G87 G3 G75')
    for r in photo:
        assert digest(HERE/'venus'/r['plate'])==r['crop_hash']
        assert digest(ROOT/r['source'])==r['sha256']
    for r in table('dignities/sources'):
        assert digest(HERE/'dignities'/r['path'])==r['sha256']
    assert {r['name'] for r in table('nineteen/planet-herbs') if r['inside']=='1'}=={'F165'}
    assert {r['body']:r['n'] for r in table('nineteen/planet-counts') if r['minimum']=='6'
            and r['mode']=='index' and r['style']=='strict'}==dict(
                Mars='1',Sun='2',Venus='1',Mercury='0',Moon='1',Saturn='13',Jupiter='1')
    assert {r['planet']:r['given'] for r in table('nineteen/honor') if r['fall']=='1'
            and r['mode']=='index' and r['style']=='strict' and r['given']}==dict(
                Venus='0',Moon='0',Jupiter='1')
    assert not any(int(r['n']) for r in table('nineteen/planet-transfer')
                   if r['style']=='strict' and r['test']=='one')
    assert {r['folio'] for r in table('nineteen/arc-family') if r['mode']=='index'
            and r['style']=='strict' and r['name']=='two' and r['folio']}=={
                '70v2','71v','72r1','72r3','72v1'}
    shuffles=table('nineteen/ending-shuffle')
    assert len(shuffles)==2001 and shuffles[0]['house_before2']=='4'
    assert sum(int(r['house_before2'])>=4 for r in shuffles[1:])==11
    assert sum(int(r['best'])>=4 for r in shuffles[1:])==1959
    assert len(table('nineteen/changes'))==13
    assert [r['score'] for r in table('nineteen/assignments') if r['style']=='strict'
            and r['mode']=='index' and r['unit']=='caption' and r['orientation']=='either'
            and r['area']=='face' and r['scope']=='direct']==['1','0']
    assert {r['mode']:int(r['with_eight']) for r in table('nineteen/first-controls')
            if r['style']=='strict'}=={'index':1,'trial':1,'window':13}
    assert not any(int(r['total']) for r in table('nineteen/heal')
                   if r['query']=='G75 G3 G2 G87 G64 G54 G75')
    assert [r['ge'] for r in table('nineteen/powder') if r['target']=='1' and
            r['kind']=='names' and r['scope']=='row' and r['style']=='strict']==['279','289']
    assert not any(int(r['hits']) for r in table('nineteen/powder') if r['target']=='1'
                   and not r['kind'].startswith('names'))
    assert {r['edition']:r['unique'] for r in table('nineteen/new-reading')
            if r['letter']=='C' and r['mode']=='index' and r['style']=='strict'}=={
                'book':'1','extra':'1','one':'0','cup':'0'}
    assert {r['area']:(r['n'],r['hits']) for r in table('nineteen/operators')
            if r['mode']=='index' and r['style']=='strict' and r['middle']=='G87 G3a G13.2'}=={
                'elsewhere':('140','1'),'196':('7','2'),'star':('62','1')}
    assert [r['ink'].split()[0] for r in table('nineteen/middle') if r['mode']=='index'
            and r['style']=='strict' and r['middle']=='G87 G3a G13.2' and r['scan']!='196'
            and abs(int(r['delta']))==1]==['199009021']
    assert not any(int(r['any']) for r in table('nineteen/moon') if r['place'].endswith('Moon')
                   or (r['place']=='H126' and r['query']=='all'))
    for r in table('fern-source/sources'):
        assert digest(HERE/'fern-source'/r['path_from_here'])==r['sha256']
    assert {r['score'] for r in table('planets/summary') if r['source']=='labels'}=={'0'}
    assert {r['caption'] for r in table('planets/captions') if r['strict']=='1' and
            r['full_row']=='1' and r['expanded']==r['alternative']=='0'}=={'F001','F237'}
    assert max(int(r['hits']) for r in table('planets/direction'))==5
    assert all(float(r['adjusted'])>.05 for r in table('planets/reproduction'))
    assert [r['anchors'] for r in table('planets/glands') if r['query']=='G75 G3 G87' and
            r['mode']=='window']==['H040 F150']
    assert [r['total'] for r in table('planets/hook') if r['amended']=='1' and
            r['style']=='tips_pooled' and r['query']=='G75 G3 G87 G63 G64 G13.2']==['4']
    for r in photo:
        assert digest(HERE/'venus'/r['plate'])==r['crop_hash'],r['plate']
        assert digest(ROOT/r['source'])==r['sha256'],r['source']
    assert not any(int(r['plus_both_houses']) for r in table('venus/score'))
    assert not any(int(r['primary']) for r in table('venus/label-controls') if r['match']=='full' and r['scope']=='joint')
    assert not any(int(r['overlaps'] or 0) for r in table('venus/reserve') if r['focus']=='1')
    assert not any(int(r['match']) for r in table('venus/related-stars'))
    assert {r['name'] for r in table('venus/slants') if int(r['book'])}=={'Venus','Mars'}
    assert [r['as_high'] for r in table('venus/refit') if r['unit']=='index' and
            r['all_layouts']=='0' and r['scope']=='same']==['10','4']
    assert [r['occurring'] for r in table('venus/tips') if r['name']=='Mercury'
            and r['unit']=='index' and r['slants']=='2']==['12']
    equal=[r for r in table('venus/equal-ink') if r['pair']=='G57 G54' and (r['left']=='2' or r['right']=='2')]
    assert len([r for r in equal if r['source']=='other'])==12
    assert [r['ink'].split()[0] for r in equal if r['left']==r['right']]==['115028014']
    d=plants()
    assert len(d)==372 and len(table('drawings'))==len(d)
    ids=set(map(str,range(1,72)))
    assert {r['plant'] for r in table('history')}==ids
    assert {r['plant'] for r in table('names/summary')}==ids
    assert {r['id'] for r in table('labels/register')}=={k for k in d if k.startswith('F')}
    assert len(table('vessels/vessels'))==45
    assert len(table('outside-order'))==38
    assert all(r['hits']=='0' for r in table('companion-tests') if r['field']=='bounded')
    assert all(float(r['adjusted'])>.05 for r in table('property-transfer'))
    assert len(table('property-locations'))==len(table('associations'))*15
    assert len(table('shelf-tests'))==4
    assert len(table('carry-ink'))==151*4
    assert len(table('burnet'))==234*4
    assert not any(int(r['window']) for r in table('burnet') if r['drawing'] in {'H049','H029','H055'})
    for study,size in [('timing-tests',240),('poppy-near-tests',16)]:
        tests=table(study)
        assert len(tests)==size and all(float(r['adjusted'])>.05 for r in tests)
    assert all(set(r['plants'].split())<=ids for r in table('combinations')+table('mixture/sources'))
    head_hits=table('mixture/heads-ink')
    for div in ('unit','trial'):
        hits=[r for r in head_hits if r['kind']=='line' and r['tag']=='F024' and r[div]=='1']
        assert len(hits)==4 and all(r['edge']=='1' for r in hits)
    assert not table('mixture/clauses')
    assert not any(r['name']=='strawberry' and r['unit']=='1' and r['kind']=='line' for r in table('mixture/ink'))
    turns=table('mixture/turn-hits')
    assert len(turns)==4
    for r in turns:
        assert r['triangle']=='1' and r['left'].startswith('88012008 ')
        assert r['ink'].startswith('202016029 ') and '202039026' in r['other']
    assert all(float(r['adjusted'])>.05 for r in table('mixture/transfers'))
    for test in ('series-tests','seeds-tests'):
        assert all(float(r['adjusted'])>.05 for r in table('mixture/'+test))
    for mode in ('index','trial'):
        names=[r for r in table('mixture/centre-tests') if r['mode']==mode and r['strict']=='1'
               and r['area']=='selected' and r['query']=='house lily poppy']
        assert len(names)==1 and names[0]['near']=='0' and names[0]['contexts']=='H099'
        assert {r['scan'] for r in table('mixture/series-ink') if r['mode']==mode and
                r['strict']=='1' and r['name']=='three'}=={'4','88'}
        assert not any(r['specific']=='1' and r['shared']=='1' for r in table('mixture/series-order'))
        assert {r['context'] for r in table('mixture/seeds-joins') if r['mode']==mode
                and '-' in r['context'] and r['order']=='forward'}=={'195-36'}
        series=[r for r in table('mixture/cups-ink') if r['frame']=='G3 G64 G75' and r['mode']==mode]
        assert [r['cups'] for r in series if r['scan']=='195' and r['line']=='37']==list('3211')
        assert [r['cups'] for r in series if r['context']=='198-6']==list('321')
        assert [r['ink'].split()[0] for r in series if int(r['cups'])>=4]==['96001026']
        assert not [r for r in series if r['context'] in ('H004','H040','H047')]
        assert {r['unit']:int(r['321']) for r in table('mixture/cups-tests') if r['mode']==mode and
                r['frame']=='G3 G64 G75' and r['rule']=='window' and r['area']=='stars'}==dict(row=1,passage=2,late_start=1)
    assert {r['codes'] for r in table('count/predictions')}=={'G87 G3 G296'}
    anchored=[r for r in table('count/transfer') if r['side']=='agreed']
    assert len(anchored)==4 and all(r['both']=='0' and r['actual']=='6' for r in anchored)
    assert len(table('count/heart'))==192 and not table('count/heart-signs')
    assert {r['ray'] for r in table('count/heart-pairs') if r['steps']=='5'}=={'12','17'}
    for r in table('count/complaint-photos'):
        assert digest(HERE/'count'/r['plate'])==r['crop_hash']
        assert digest(HERE/'count'/r['source'])==r['sha256']
    assert not any(int(r['any']) for r in table('count/tubers') if
                   r['context'] in ('H128','H078') and r['name'] in ('plantain','left','right'))
    assert all(float(r['adjusted'])>.05 for r in table('count/complaint'))
    tiers=[r for r in table('count/complaint-tiers') if r['mode']=='index']
    assert len(tiers)==45 and sum(int(r['right'])>0 for r in tiers)==15
    assert {r['ink'].split()[0] for r in table('count/complaint-sites') if r['scan']=='182'
            and r['mode']=='index' and r['name']=='right' and r['from_end']=='1'}=={'182005034','182011036'}
    assert not any(int(r['both']) for r in table('count/space-contexts'))
    repeats=[r for r in table('count/space-repeats') if r['eligible']=='1' and r['earlier']=='0']
    assert Counter(r['n'] for r in repeats)=={'1':968,'2':13,'3':1}
    assert {r['scan'] for r in repeats if r['match']=='1'}=={'74','78','95','162'}
    assert len(table('count/leaves'))==238
    assert not any(int(r['under']) for r in table('count/compound-tests'))
    assert len(table('count/circle'))==len(table('count/spokes'))==28
    for r in table('count/spokes'):
        assert digest(HERE/'count'/r['recreated'])==r['current_sha256']
    for r in table('stations-b/sources'):
        assert digest(HERE/'stations-b'/r['local'])==r['sha256']
    assert not any(int(r['opposite']) for r in table('count/checks'))
    placements=table('count/combined')
    assert len(placements)==56 and not any(int(r['birth']) and int(r['bath']) for r in placements)
    assert Counter(r['source'] for r in table('count/divided'))=={'Kankaf':2,'Pliny':5}
    pools=[r for r in table('count/wash') if r['group'].startswith('pools_') and r['codes']=='G75 G3 G87']
    assert len(pools)==8 and not any(int(r['whole']) for r in pools)
    for suffix in ('','-single'):
        for stem in ('delivery','vehicles'):
            checks=table('count/'+stem+suffix)
            assert checks and all(float(r['adjusted'])>.05 for r in checks if r['adjusted'])
    assert len(table('search-counts'))==sum(len(r['forms'].split('|')) for r in table('dictionary'))
    for r in table('dictionary'):
        assert (HERE/r['study']/'README.md').exists(),r['study']
        assert set(r['plants'].split())<=ids
    for r in table('plates'):
        assert (HERE/r['plate']).is_file()
        assert digest(ROOT/r['file'])==r['sha256']
    md=MarkdownIt('commonmark').enable('table')
    bad=[];n=0
    for p in sorted(HERE.rglob('*.md')):
        for token in md.parse(p.read_text()):
            for node in token.children or []:
                if node.type not in ('link_open','image'):continue
                href=node.attrGet('href') or node.attrGet('src')
                link=urlsplit(href)
                if link.scheme or link.netloc or not link.path: continue
                n+=1
                t=p.parent/unquote(link.path)
                if not t.exists():bad.append((str(p.relative_to(HERE)),href))
    for k in d:
        for folder in ('thumbs','views'):assert (INDEX/folder/(k+'.jpg')).is_file(),k
    for r in table('contexts'):
        assert (ROOT/r['source']).exists()
    for f in ('atlas.js','inkRows.js','index.html','register.js','search.js','register.css','../font/MS408Forms.ttf',
              '../parallel/index.html','../reading-book/index.html','../font/notes/index.html'):
        assert (HERE/f).exists(),f
    for t in bad:print(t)
    print(n,'relative Markdown links checked,',len(bad),'missing')
    assert not bad
if __name__=='__main__':check()
