"""Rebuild provenance from existing local registers, and verify offline paths."""
from pathlib import Path
import hashlib,csv,os,re
here=Path.cwd()
assert here.name=='06-challenge'
stamp='2026-12-17'
b='../../bouchard-overlap/originals/'
zl='../../../handoff/sources/ZL3b-n.txt'
it='../../../handoff/sources/IT2a-n.txt'
s128='../../plant-precedents/jon/record/tools/s128_p72_label_partner.py'
latin=b+'research/2026-11-18-noms-dans-les-notices/historique/source.wiki.gz'
star=b+'voynich_phase40/ANCHORS.json'
key=b+'voynich_phase38/KEY.json'
rank=b+'research/2026-11-18-legendes-repetitions/planches/LECTURES.md'
ratings=b+'research/2026-12-15-feuilles-et-ombelles/resultats/yale_lectures.csv'
index={}
def path(p):return os.path.relpath(Path(p).resolve(),here)
def digest(p):
    d=hashlib.sha256()
    with open(p,'rb') as f:
        for chunk in iter(lambda:f.read(1048576),b''):d.update(chunk)
    return d.hexdigest()
with open('../../../index.csv') as f:
    for r in csv.DictReader(f):
        i=int(r['order'])
        if i not in (70,123,130,161,162,176): continue
        p='../../../'+r['file']
        index[i]=p
        index[p]=[r['yale_original_url'],'Yale University Library, Beinecke MS 408','unknown',r['image_id'],r['sha256'],'Original retrieval date missing.']
for reg in ['../../bouchard-overlap/sources.csv','../01-attempts/sources.csv','../05-strategies/sources.csv','../04-historical/sources.csv']:
    with open(reg) as f:
        for r in csv.DictReader(f):
            p=path(Path(reg).parent / (r.get('local_path') or r.get('source') or r.get('path')))
            if p.startswith('../../../images/') or not (r.get('url') or r.get('original_url')): continue
            index[p]=[r.get('url') or r.get('original_url'),r.get('author') or r.get('publisher'),r.get('retrieved') or r.get('retrieval_date'),r.get('version') or r.get('commit'),r['sha256'],r.get('gap') or r.get('notes') or r.get('gaps','')]
ledger=[]
def add(code,claim,test,outcome,rival,decision,p,where):
    if type(p)==int:p=index[p]
    ledger.append([code,claim,test,outcome,rival,decision,p,where,index[p][0]])
add('C01','Two bull bands share a bounded sequence','Two fresh readings with adjacent ink','Same order and wide exterior gaps. Weaker return on first arc','Distinct final or ink loss','retain resemblance',130,'f71v 873,2142 and f72r1 3910,810. arc_one and arc_two notes')
add('C02','Eight places identify the bull','Compare all six same-scan pairs including two other adjacent pairs','Sole complete group of eight. Adjacent unlike subjects share nine joined even without wrapping','Shared calendar context, copying or formula','referent tied',zl,'3593,3622,3661,3702. IT 2250,2269,2293,2321. ring-pairs.csv and seams.txt')
add('C03','Consistent Latin sign names fit both repeated subjects','All circular starts and compatible insertions','No Taurus pattern among 11 and 15 shared strings. Artificial pair recovered','Nonliteral spelling or different units','reject fixed substitution',it,'2213,2231,2250,2269. ZL 3519,3552,3593,3622. ring-results.txt')
add('C04','A distinct V can repair Taurus','Require only shared A R S positions','No fit among 242 ZL or 360 IT combinations','Other target or coding rule','reject this repair',zl,'3519,3552,3593,3622. pattern.txt')
add('C05','f99v repeats only a terminal flourish','Compare three lines above and below','Full run recurs below. Shorter resemblance above','Right margin or conventional ending','keep as control',176,'x2490–2665 y1650–1760 and x2405–2580 y2355–2445. endings/notes.md')
add('C06','A caption finds a line end below','All 288 trials, 17 synthetic copies per edition','Five comparison rows give no wins or losses. Extra cut defeats strict control','Internal mention, omitted or altered form','drop transfer rule',it,'4131,4134 and transfer/trials.csv rows 2–289 with both edition line numbers')
add('C07','Exchanging captions can identify an object','Permute captions within rows and compare row sets','Within-row score invariant. Only ZL os gives a comparison-only reassignment hit joined','One common endpoint set per row','require distinct predicted sites',zl,'6613 and 5853. transfer/results.txt')
add('C08','18 complete labels recover their proposed pages','Original tuples and two editorial readings across 128 faces','0/18 under both rules and editions','Attachment error, change of referent or form','drop literal recovery',s128,'108–125. plants/pairs.csv and plants/pages.csv')
add('C09','Changing destination suffices','Maximum matching with all 17 destinations','At most one, otoldy at f48v.9 from f89r1.4 or f99v.2','Two origins indistinguishable','ceiling confirmed',zl,'2087,5786,6311. IT 1280,3757,4102. plants/hits.csv')
add('C10','At least one label recurs internally','Inspect the whole inscription and both neighbouring groups','f89r2.5 resembles .22 with a different end immediately following','Echo within an unrelated block','best local positive',162,'x8170–8380 y570–680 and x6770–7205 y2380–2480. f89-top.jpg and f89-prose.jpg')
add('C11','Uniqueness predicts a home','Hide label origin outside f99 and rotate panels','One right, seven wrong exact. Two right, seven wrong joined','Panel length and chance overlap','reject as locator',zl,'5828,5851. IT 3786,3803. local/pairs.tsv and controls.tsv')
add('C12','Exact eligibility totals agree','Re-admit composite ID comments','172 becomes 174 of 194 ZL. Neither reinstated label hits home','Different treatment of metadata','difference reconciled',zl,'6396,6398. IT 4161,4163. eligibility.txt')
add('C13','Four initial characters imply a surviving name','Recompute 36 historical rows, inspect Latin hits','12 later Latin hits vs 1.59 rotated. cent occurs only in recentes for Centaurea','Accidental embedded string','keep diagnostic only',latin,'Decompressed 1928,1930,1936. history/totals.csv')
add('C14','Truncated labels discriminate assigned faces','All rotations and 64 subsets without duplicate keys or destinations','Five ZL and four IT vs five rotated for whole faces, none unique','Small excess in later-line ZL subsets','do not promote',s128,'108–125. history/distinct.csv and assignments.csv')
add('C15','Two classes allow a shared pair followed by a variable field','Count across 17 faces on 15 leaves and two pre-existing picture traits','Zero fitting contrasts. Each whole pair spans at most two leaves','Formula in another position or different units','defer',ratings,'Rows listed in slots/faces.csv. 215 lines per edition in slots/lines.csv')
add('C16','Ignoring all gaps supplies a contrasting continuation','Allow favourable picks after daiinc','t on f23r.3 and f87r.5, h on f23r.2 and p on f87v.1','Hand and variety confound picture classes','reject selected example',it,'582–583,3661,3674. ZL 964–965,5647,5668. slots/joined-cases.csv')
add('C17','Two distinct captions recur together on three leaves','All unspaced clean label pairs in six numbered leaves','Only otoky and otaly recur together, on two leaves in reversed order','No third literal contrast','keep development example',zl,'5699–5700,6315–6318. IT 3695–3696,4106–4109. paired.txt')
add('C18','The two labels pick the right pictures','Review ranks among eight instead of two','Neither expected target ranked first. Attachment change drops one to 8th and 7th','Crossing strands and axis shape favour other pictures','reject unique attachment',rank,'3–13,24. paired-notes.md')
add('C19','Several successful omissions establish the Italian reading','Enumerate variants, 120 assignments each and grouped omissions','One witness fits all. First two labels alone recover none of final three','Mutually supplied missing values','retain consistency only',star,'5–456, esp. 201–288. italian/results.json')
add('C20','The disputed last form has an unequivocal return','Independent comparison of nearby contours','Faint arc below loop with interrupted connection','Worn return or unrelated shading','unresolved',123,'f68r3 x5479–5500 y1409–1442. cluster/notes.md')
add('C21','Broader table allows TOARE on doaro','Enumerate literal parses','TOARO or TONO. 32 five-string combinations per input','Image-specific distinction or contextual reading','reject on that input',key,'2–97. Caspari and Faccini fig. 1 and Table 1. italian/notes.md')
add('C22','A preceding shape predicts a reading on selected herbal lines','578 identical-letter P0 lines, compare majority choice','127 vs 135 ZL and 152 vs 161 IT. One shared target changes at f35v.12','Differences in base rates and eligibility','require local control',zl,'1494. IT 909. plants/pages.csv and eligibility.txt')
add('C23','One repeated frame supports two following answers on three pharmaceutical leaves','Allow any two different immediate continuations per leaf','Only ZL split s aiin qualifies, with disjoint outcomes by leaf','Doubtful cuts create a shared frame','no stable two-subject result',zl,'5703,5718,5750,5854,5881–82,6288,6297,6335. paired.txt')
with open('challenges.csv','w') as f:
    out=csv.writer(f)
    out.writerow('id claim check outcome alternative verdict source location url'.split())
    out.writerows(ledger)
wanted={r[6] for r in ledger}|{index[n] for n in (70,161)}|{'../../../index.csv','../../../AGENTS.md','../decisions.md','../reassign.md','../local.md','../local.py','../local.csv','../05-strategies/selection.md','../05-strategies/strategies.csv','../05-strategies/contributions/plant.md',b+'research/2026-11-18-legendes-repetitions/RAPPORT.md',b+'research/2026-11-18-legendes-repetitions/intersections/NOTE.md',b+'research/2026-11-18-noms-dans-une-phrase/RAPPORT.md',b+'research/2026-12-15-feuilles-et-ombelles/RAPPORT.md'}
wanted.update(path(p) for p in Path('..').glob('0[1-5]*/report.md'))
count=0
for md in Path('.').rglob('*.md'):
    for link in re.findall(r'\]\(([^)]+)\)',md.read_text()):
        if '://' in link: continue
        target=md.parent/link.split('#')[0]
        if target.name!='sources.csv' or target.resolve().parent!=here:
            assert target.is_file(),(md,link)
        count+=1
        if path(target).startswith('../'):wanted.add(path(target))
with open('sources.csv','w') as f:
    out=csv.writer(f)
    out.writerow('path url author_institution retrieved version sha256 accessed notes'.split())
    for p in sorted(wanted):
        sha=digest(p)
        if p in index:
            url,author,date,version,h,note=index[p]
            assert h==sha,p
        else:
            assert 'originals/' not in p and not p.endswith(('.tif','.pdf','.txt','.gz')),p
            url,author,date,version,note='','MS 408 project','local','snapshot '+stamp,'Local project work or source inventory.'
        out.writerow([p,url,author,date,version,sha,stamp,note])
assert len(set(r[0] for r in ledger))==len(ledger) and all(Path(r[6]).is_file() and r[8] for r in ledger)
print(len(ledger),'challenges,',len(wanted),'sources,',count,'relative links')
