from view import *
cur = R/'analysis/dictionary/10-review/visual/symbols/current'
herbs=R/'analysis/herbal-index'
def rows(path):
    with path.open() as f:yield from csv.DictReader(f,delimiter='\t')
def current():
    words={r['word']:r for r in rows(cur/'words.tsv') if r['scan']=='175'}
    held={r['ink'] for r in rows(cur/'held.tsv') if r['scan']=='175'}
    outside={r['ink'] for r in csv.DictReader(open(R/'analysis/parallel/outside.csv')) if r['scan']=='175'}
    keys={r['code'] for r in rows(cur/'key.tsv')}
    lines={str(i+116):c for i,c in enumerate('ABCDEFGH')}
    lines.update({'128':'below-L','129':'below-R'})
    fields='scan folio segment word ink aliases part code variant slants return_variant contact tentative box panels note status'
    data=[]
    for r in rows(cur/'locations.tsv'):
        if r['scan']!='175': continue
        if r['segment'] in lines:p=lines[r['segment']]
        elif r['word']=='17500408':p='above-F'
        else:continue
        w=words[r['word']]
        assert r['code'] in keys
        data.append([p]+[r[k] for k in fields.split()]+[w['before'],w['after'],w['status'],int(r['ink'] in held),int(r['ink'] in outside)])
    save('lookup','position '+fields+' before after run_status held outside',data)
    for p in ['above-F']+list(lines.values()):
        print(p,[(x[5],x[8],x[9]) for x in data if x[0]==p])
    files=[R/'index.csv',R/index[175]['file']]+[cur.parent.parent/'reader-guide'/n for n in ('definitions.tsv','key.png','variants.png')]+[R/'analysis/parallel/review/late-guide'/n for n in ('definitions.tsv','key.png')]+[cur/n for n in ('locations.tsv','words.tsv','key.tsv','held.tsv')]+[R/'analysis/parallel/outside.csv',herbs/'plants.tsv',herbs/'sources.tsv',herbs/'choices.tsv']
    with (D/'inputs.sha256').open('w') as f:
        for path in files:print(hashlib.sha256(path.read_bytes()).hexdigest(),' '+str(path.relative_to(R)),file=f)
def sheet():
    plants={r['id']:r for r in rows(herbs/'plants.tsv')}
    sources={r['id']:r for r in rows(herbs/'sources.tsv')}
    ids='m873-112-01 m873-182-02 m873-035-02 marciana-0141 marciana-0851 marciana-0909 m652-0172 m652-0112 well336-049 auslasser-097r auslasser-110r auslasser-170r belluno-102-01 florence-0148-01 pavia-0128-01 cotton-056-01 rome-075-r well626-078-01 m873-094-01 m873-057-01 rome-227-m m873-133-03 m873-137-03 m873-138-01 marciana-0775 marciana-0777 auslasser-244r'.split()
    output=Image.new('RGB',(3*390,9*410),'white');d=ImageDraw.Draw(output);font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',16)
    src=[]
    src_fields='id institution_or_author retrieved version_or_location original url sha256 register'
    for i,k in enumerate(ids):
        p=plants[k];s=sources[k]
        im=Image.open(R/p['image'])
        if p['box']:im=im.crop(tuple(map(int,p['box'].split(','))))
        im.thumbnail((380,380));x=i%3*390;y=i//3*410
        d.text((x+10,y+3),k+' '+p['location'].split(' · ')[0],font=font,fill='black')
        output.paste(im,(x+(390-im.width)//2,y+24+(380-im.height)//2))
        src.append([s[n] for n in src_fields.split()]+[p[n] for n in 'date location image box label note'.split()])
        assert hashlib.sha256((R/s['original'].split('#')[0]).read_bytes()).hexdigest()==s['sha256']
    save('comparisons',src_fields+' date location image box label note',src)
    output.crop((0,0,1170,1640)).save(D/'comparisons.jpg',quality=97)
    output.crop((0,1640,1170,2870)).save(D/'additional.jpg',quality=97)
    output.crop((0,2870,1170,3690)).save(D/'later.jpg',quality=97)
    folder=R/'analysis/north-italy/herbals'
    selected=[r for r in rows(folder/'sources.tsv') if r['path'] in [f'originals/marciana/{n:04}.jpg' for n in (142,852,910)]]
    save('versos','path url author_institution retrieved_utc version_or_scope sha256',[[str((folder/r['path']).relative_to(R))]+[r[k] for k in ('url','author_institution','retrieved_utc','version_or_scope','sha256')] for r in selected])
    out=Image.new('RGB',(960,750),'white')
    for i,r in enumerate(selected):
        p=folder/r['path'];assert hashlib.sha256(p.read_bytes()).hexdigest()==r['sha256']
        im=Image.open(p)
        print(im.size);out.paste(im.crop((0,0,960,250)),(0,250*i))
    out.save(D/'headings.jpg',quality=97)
if __name__=='__main__':current();sheet()
def citation_table():
    out=['# Sources for the comparison sheets','','The labels in the first column are the sheet identifiers. Locations and dates follow the [local herbal index](../../herbal-index/plants.tsv). [Image records and checksums](comparisons.tsv) preserve the identifying notes including uncertain labels and modern attributions. [Verso records](versos.tsv) supply the headings on the following pages. Retrieval dates refer to archived copies.','','| Identifier | Location | Institution | Local file and original | Retrieved |','| --- | --- | --- | --- | --- |']
    for r in rows(D/'comparisons.tsv'):
        out.append(f"| {r['id']} | {r['location']} | {r['institution_or_author']} | [Local](../../../{r['original']}) · [Original]({r['url']}) | {r['retrieved']} |")
    for r in rows(D/'versos.tsv'):
        out.append(f"| {Path(r['path']).stem} | {r['version_or_scope'].split()[-1]} | {r['author_institution']} | [Local](../../../{r['path']}) · [Original]({r['url']}) | {r['retrieved_utc']} |")
    (D/'sources.md').write_text('\n'.join(out)+'\n')
if __name__=='__main__':citation_table()
