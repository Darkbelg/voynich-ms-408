from drawings import *
exemplars={
'Quince':'m873-123-02 marciana-0177 well336-173',
'Chicory':'m873-160-01 marciana-0459 belluno-245-01',
'Lily':'m873-112-01 marciana-0141 well336-067',
'Squill':'m873-164-03 marciana-0166 well336-103',
'Rose':'m873-151-01 marciana-0321 well336-024',
'Jujube':'carrara-130-01 tacuinum-034 well336-164',
'Birthwort':'m873-016-02 marciana-0797 belluno-121-02',
'Lettuce':'m873-113-03 marciana-0527 carrara-342-01',
'Elder':'m873-164-01 marciana-0243 belluno-162-01',
'Plantain':'m873-143-03 auslasser-137r belluno-111-01',
'Fennel':'m873-087-01 marciana-0267 well336-138',
'Purslane':'m873-140-03 marciana-0085 belluno-180-01',
'Liquorice':'m873-111-02 marciana-0847 well336-124',
'Asarabacca':'m873-024-01 marciana-0475 carrara-349-01',
'Mallow':'m873-120-02 marciana-0785 well336-113',
'Ivy':'m873-082-01 marciana-0333 carrara-077-01',
'Willow':'m873-163-03 marciana-0385 rome-450-m',
'Quince controls':'belluno-261-03 rome-310-m well626-327-01',
'Fruit controls':'marciana-0823 tacuinum-019 marciana-0795',
'Birthwort controls':'well336-021 well336-133 belluno-121-01'}
ids='T1 T2 T3 T4 T5 M1 M2 M3 M4 M5 B1 B2 B3 B4 T6 T7 T8 T9 T10 M6 M7 M8 M9 M10 B5 B6 B7 B8 B9'.split()
plants={r['id']:r for r in records(R/'analysis/herbal-index/plants.tsv')}
sources={r['id']:r for r in records(R/'analysis/herbal-index/sources.tsv')}
yale={r['id']:r for r in records(R/'analysis/herbal-index/voynich.tsv') if r['folio']=='f101r'}
initial={r['id']:r for r in records(D/'initial.tsv')}
hashes={}
def check(path,sha256):
    p=R/path.split('#')[0]
    if p not in hashes:hashes[p]=sha(p)
    assert hashes[p]==sha256,path
def sheet():
    src=[];links=['# Historical illustrations','','Selection by names in the [local index](../../herbal-index/plants.tsv). These include tentative readings and catalogue attributions. The [archive details](sources.tsv) give each original URL and checksum, attribution, retrieval date, extent of any crop and source notes. Paths there start at the repository root.','','|Sheet | Comparison | Identifier | Page or plate | Local and original |','|---|---|---|---|---|']
    font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',15)
    for i,(query,keys) in enumerate(exemplars.items()):
        row=i%4;sheet=i//4+1
        if row==0:im=Image.new('RGB',(1080,min(4,len(exemplars)-i)*370),'white');d=ImageDraw.Draw(im)
        for j,k in enumerate(keys.split()):
            p=plants[k];s=sources[k]
            check(s['original'],s['sha256'])
            v=Image.open(R/p['image'])
            if p['box']:v=v.crop(tuple(map(int,p['box'].split(','))))
            v.thumbnail((354,335))
            x=j*360;y=row*370
            d.text((x+5,y+5),query+'   '+k,font=font,fill='black')
            im.paste(v,(x+(360-v.width)//2,y+26+(335-v.height)//2))
            src.append([sheet,query]+[s[n] for n in ('id','institution_or_author','retrieved','version_or_location','original','url','sha256','register')]+[p[n] for n in ('title','date','location','image','box','label','note')])
            links.append(f"| [Sheet {sheet}](sheet{sheet}.jpg) | {query} | {k} | {p['location']} | [Local](../../../{s['original']}) · [Original]({s['url']}) |")
        if row==3 or i==len(exemplars)-1:im.save(D/f'sheet{sheet}.jpg',quality=97,subsampling=0)
    save('sources','sheet query id institution_or_author retrieved version_or_location original url sha256 register title date location image box label note',src)
    (D/'sources.md').write_text('\n'.join(links)+'\n')
def makeindex():
    paths=['index.csv',rec['file'],'analysis/alternation/sources.tsv']+['analysis/herbal-index/'+n for n in ('plants.tsv','sources.tsv','voynich.tsv')]+['analysis/dictionary/10-review/visual/reader-guide/'+n for n in ('definitions.tsv','key.png','variants.png')]+['analysis/parallel/review/late-guide/'+n for n in ('definitions.tsv','key.png')]
    with (D/'inputs.sha256').open('w') as f:
        for p in paths:print(sha(R/p),' '+p,file=f)
    save('positions','drawing_id id scan folio independent_ltrb registered_ltrb crop original yale',[[k,label,178,'f101r',initial[label]['approximate_ltrb'],yale[k]['box'].replace(',',' '),initial[label]['crop']+'.jpg',rec['file'],rec['yale_original_url']] for k,label in zip(sorted(yale),ids)])
if __name__=='__main__':makeindex();sheet()
