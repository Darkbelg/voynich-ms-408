"""Reconcile the archived proposal tables and supplementary reports offline."""
import csv
import hashlib
import json
import zipfile
import html
import re
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
VR = ROOT / 'analysis/visualize-roots'
NAMES = VR / 'names'
BOUCHARD = ROOT / 'analysis/bouchard-overlap'
GARDEN = NAMES / 'originals/proposals.html'
EARLY = ROOT / 'analysis/plant-label-index/first-leaf/originals/extra.html'
STUDIES = NAMES / 'studies.tsv'
HERBAL = VR / 'plant-names.tsv'
FRAGMENTS = ROOT / 'analysis/plant-label-index/fragment.csv'
COLUMNS = 'id source author date folio targets scope common taxon note local url'.split()


def read(path):
    with path.open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream, delimiter=',' if path.suffix=='.csv' else '\t'))


def write(name, columns, rows):
    with (HERE/name).open('w', encoding='utf-8', newline='') as stream:
        writer = csv.writer(stream, delimiter='\t', lineterminator='\n')
        writer.writerow(columns)
        for row in rows:
            assert len(row) == len(columns)
            assert all(not re.search(r'[\r\n\t]', str(value)) for value in row)
            writer.writerow(row)


def rows(path):
    text = path.read_text()
    for match in re.finditer(r'<tr\b[^>]*>(.*?)</tr>',text,re.I|re.S):
        cells = re.findall(r'<td\b[^>]*>(.*?)</td>',match[1],re.I|re.S)
        plain = [' '.join(html.unescape(re.sub(r'<[^>]*>', ' ', c)).split()) for c in cells]
        yield text.count('\n',0,match.start())+1, plain, cells


def digest(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda: f.read(1024*1024), b''):
            h.update(chunk)
    return h.hexdigest()


def rel(path):
    return str(path.relative_to(ROOT))


def build():
    proposals, audit, links = [], [], []
    sources = {}
    for item in read(NAMES/'sources.tsv'):
        path = (NAMES/item['file']).resolve()
        if path in (GARDEN,EARLY,NAMES/'originals/about.html'):
            sources[path] = [item[k] for k in ('author','original','retrieved','version','sha256')]
    for path in (HERBAL,FRAGMENTS,STUDIES):
        sources[path] = ['MS 408 project','','local','working table',digest(path)]
    b_meta = {i['local_path']:i for i in read(BOUCHARD/'sources.csv')}
    views = {r['view']:r['folio'] for r in read(HERBAL)}
    assert len(views)==134
    by_folio = defaultdict(list)
    for view, folio in views.items():
        by_folio[folio].append(view)
    fragments = {f"F{int(r['id']):03}":r['folio'] for r in read(FRAGMENTS)}
    labels = views | fragments

    def add(key,source,author,date,folio,targets,common,taxon,note,path,line):
        scope = 'unplaced' if not targets else 'exact' if len(targets)==1 else 'folio'
        assert set(targets) <= labels.keys()
        if scope=='exact':
            assert labels[targets[0]] == folio
        local = f'{rel(path)}#L{line}'
        url = sources[path][1]
        if path.is_relative_to(BOUCHARD):
            url += f'#L{line}'
        proposals.append([key,source,author,date,folio,'|'.join(targets),scope,common,taxon,
                          note.strip(),local,url])

    # The early table records mixed Latin and vernacular strings. Do not repair them.
    elv = 'Ethel Voynich'
    cols = [('petersen','Petersen','Theodore C. Petersen'),
            ('grolier','Grolier Club',elv), ('beinecke','Beinecke',elv)]
    early_lines = {}
    for n,r,_ in rows(EARLY):
        if not r or not r[0].startswith('f'):
            continue
        folio = r[0]
        if len(r)==3:
            audit.append([n,folio,'Marginalia',r[1],f'early-margin-{folio}' if folio=='f65r' else 'context'])
            if folio=='f65r':
                add(f'early-margin-{folio}','Zandbergen · marginalia',cols[0][2],'',folio,
                    by_folio[folio],r[1],'','Reference to Fuchs. A comparison only.',EARLY,n)
            continue
        assert len(r)==4 and folio in by_folio
        early_lines[folio]=n
        for (code,title,author),entry in zip(cols,r[1:]):
            key = f'early-{code}-{folio}'
            if not entry or re.fullmatch(r'\[illeg\.?\]',entry):
                audit.append([n,folio,title,entry,'illegible' if entry else 'blank'])
                continue
            targets = by_folio[folio]
            note = ('Petersen also recorded others’ suggestions.' if code=='petersen' else
                    'Both notebook columns refer to Ethel Voynich.')
            parts = [(key,entry,targets)]
            if code=='petersen' and folio=='f27r':
                parts = [(key,entry,['H051'])]
                note += ' The bracket singles out the smaller drawing.'
            if code=='petersen' and folio=='f87v':
                left,right = entry.split(' Right:')
                parts = [(key+'-left',left,['H119']),(key+'-right','Right:'+right,['H120'])]
                note += ' The source distinguishes left and right.'
            if folio=='f48r' and code=='petersen':
                note += ' Explicit rejection.'
            if folio=='f53v':
                note += ' The marginal note at line 1163 compares only the flower and objects to the leaves.'
            for rid,value,candidates in parts:
                comment = note + (' Drawing unspecified.' if len(candidates)>1 else '')
                add(rid,'Zandbergen · '+title,author,'',folio,candidates,value,'',comment,EARLY,n)
            audit.append([n,folio,title,entry,'|'.join(p[0] for p in parts)])
    assert len(early_lines)==129

    studies = {int(row['reference'].split('#L')[1]):(line,row)
               for line,row in enumerate(read(STUDIES),2)}
    assert len(studies)==202==len(read(STUDIES))
    garden = [(n,r,c) for n,r,c in rows(GARDEN) if len(r)==10]
    assert len(garden)==567
    for n,r,cells in garden:
        _,code,common,taxon,author,date,_,_,_,_ = r
        folio = code.split('-')[0]
        targets = by_folio.get(folio,[])
        remarks = [code + '.']
        if folio=='f89v':
            remarks.append('Garden labels do not establish which foldout panel is meant.')
        elif folio=='f94v':
            targets = ['H128','H129','H130']
            remarks.append('Three Garden codes on one foldout. Panel order unresolved.')
        elif folio in ('f90r','f90v','f95r','f95v'):
            targets = by_folio[folio+'1'] + by_folio[folio+'2']
            remarks.append('Panel numbering unresolved.')
        elif len(targets)>1:
            remarks.append('No verified key from the Garden letter to the drawing.')
        else:
            assert len(targets)==1 and code.endswith('-a')
        href = re.search(r'href="([^"]+)"',cells[8])
        cited = html.unescape(href[1]) if href else ''
        dependency = ''
        if cited == sources[EARLY][1]:
            dependency = 'early'
            remarks.append('Derived from Zandbergen’s table. Check the original wording.')
        elif author==elv:
            dependency = 'notebooks'
            remarks.append('Same author as both early notebook columns.')
        elif author==cols[0][2]:
            dependency = 'credit disputed'
            remarks.append('Garden lists Petersen in 2008 but links to Sherwood.')
        if common.startswith('Not '):
            remarks.append('Negative wording.')
        study = ''
        if n in studies:
            line,s = studies.pop(n)
            assert [s['view']]==targets and [s[k] for k in ('folio','name','scientific','credit')]==[folio,common,taxon,author]
            study = f'{rel(STUDIES)}#L{line}'
        rid = f'garden-{n:04}'
        links.append([rid,code,r[0],study,dependency,cited])
        add(rid,'The Voynich Garden',author,date,folio,targets,common,taxon,' '.join(remarks),GARDEN,n)
    assert not studies and sum(r[4]=='early' for r in links)==196

    for item in read(HERE/'reports.tsv'):
        path = 'originals/research/2026-11-18-'+item['path']
        data = b_meta[path]
        archive = BOUCHARD/path
        sources[archive] = [data[k] for k in ('publisher','original_url','retrieval_date','commit','sha256')]
        folio = item['folio']
        targets = item['targets'].split('|') if item['targets'] else by_folio[folio]
        assert all(labels[k]==folio for k in targets)
        line = int(item['line'])
        assert item['token'] in archive.read_text().split('\n')[line-1]
        add('report-'+item['id'],'Bouchard · reports',item['author'],item['date'],folio,
            targets,item['common'],item['taxon'],item['note'],archive,line)
    # One archived text-layer copy. A second extraction preserves the same table.
    library = ROOT/'analysis/voynich-ninja'
    archive = library/'originals/voynich-library-texts-jsonl.zip'
    meta = next(r for r in read(library/'sources.tsv') if r['local_path']==rel(archive).split('voynich-ninja/')[1])
    sources[archive] = [meta[k] for k in ('author_or_institution','original_url','retrieved_utc','version','sha256')]
    with zipfile.ZipFile(archive) as z, z.open('texts-00000-of-00003.jsonl') as stream:
        paper = json.loads(next(line for n,line in enumerate(stream) if n==3630))
    assert paper['text_id']=='ET_69cd661c3aac9fa4d80e1864'
    text = HERE/'gisclon.txt'
    text.write_bytes(paper['body'].encode())
    sources[text] = [paper['author'],paper['source_url'],meta['retrieved_utc'],
                     'June 2026 via Corpus Voynichianum, shard 0 row 3630', paper['sha256']]
    lines = text.read_text().split('\n')
    comparisons = []
    skipped = 0
    garden_sherwood = defaultdict(list)
    for row in proposals:
        if row[2]=='Edith Sherwood':
            garden_sherwood[row[4]].append(row)
    for n,line in enumerate(lines,1):
        m = re.fullmatch(r'(f\d+[rv])(\([LMR]\))?',line.strip())
        if not (m and 120<=n<=709):
            continue
        folio,position = m.groups()
        note = line.strip()+'. '
        targets = by_folio.get(folio,[])
        if folio in ('f90r','f90v','f95r','f95v'):
            targets = by_folio[folio+'1'] + by_folio[folio+'2']
        elif folio=='f94v':
            targets = ['H128','H129','H130']
        elif line.strip()=='f87v(L)':
            targets=['H119']
        if len(targets)!=1:
            note += 'Drawing or panel correspondence unresolved. '
        if n<190:
            taxon = lines[n+2].strip()
            source = 'Sherwood'
            note += 'Earlier identification displaced in section 2.2. '
        else:
            taxon = lines[n].strip()
            source = lines[n+1].strip().rstrip(' ★')
            if n==206:
                taxon,source = taxon.split(' Sherwood')
                source = 'Sherwood'+source+' (diktamos)'
        authors = [name for key,name in [('Sherwood','Sherwood'),('Herrmann','Herrmann'),
                   ('SIA','Olivier Gisclon'),('Voynich Temple','Voynich Temple')] if key in source]
        assert authors
        key = f'gisclon-{n}'
        if 'Sherwood' in source:
            related = garden_sherwood[folio]
            same = [g[0] for g in related if g[8]==taxon]
            comparisons.append([n,line.strip(),taxon,'|'.join(g[0] for g in related),'|'.join(same)])
            if same and source=='Sherwood' and not position:
                skipped += 1
                continue
            note += ('Sherwood attribution repeated in the Garden. ' if same else
                     'Attributed to Sherwood here. Garden wording differs or is absent. ')
        if 'SIA' in source:
            note += 'Includes an EVA-based phonetic claim. '
        note += 'Source column — '+source+'.'
        add(key,'Gisclon · 2026',' / '.join(authors),'2026',folio,targets,'',taxon,note,text,n)
    write('gisclon.tsv','line folio taxon garden_sherwood exact_string'.split(),comparisons)
    assert sum(r[0].startswith('gisclon-') for r in proposals)+skipped==131
    from proposal_mail import register
    register(archive,sources,add,by_folio,fragments,sources[archive][2])
    assert len({r[0] for r in proposals if r[0].startswith('don-')})==30
    for path,meta in sources.items():
        assert digest(path)==meta[-1], path
    assert len({r[0] for r in proposals})==len(proposals)
    write('sources.tsv','local author url retrieved version sha256'.split(),[[rel(path),*meta] for path,meta in sources.items()])
    write('early.tsv','line folio column text status'.split(),audit)
    write('garden.tsv','id code number study dependency cited_url'.split(),links)
    write('proposals.tsv',COLUMNS,proposals)
    print(len(proposals),Counter(r[1] for r in proposals),Counter(r[6] for r in proposals))

if __name__ == '__main__':
    build()
