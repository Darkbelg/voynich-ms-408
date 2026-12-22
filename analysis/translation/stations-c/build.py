"""Reconcile the hand readings to the saved Arabic text. No external inputs."""
import csv
from collections import Counter
import hashlib
from pathlib import Path
import re

here=Path(__file__).resolve().parent
folder=Path('../../sky/aldebaran-medieval/arabic')
text_path=folder/'derived/qutayba.txt'

def load(p):
    with (here/p).open(encoding='utf-8-sig',newline='') as stream:
        return list(csv.DictReader(stream,delimiter=',' if p.suffix=='.csv' else '\t'))

def save(p,rows):
    with (here/p).open('w',encoding='utf-8',newline='') as stream:
        writer=csv.DictWriter(stream,fieldnames=rows[0].keys(),delimiter='\t',lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)

def digest(p):
    return hashlib.sha256((here/p).read_bytes()).hexdigest()

sources={}
html={}
for r in load(folder/'sources.csv'):
    f=Path(r['local_path'])
    if f.parent!=Path('originals/qutayba'):continue
    r['local_path']=str(folder/f)
    assert digest(r['local_path'])==r['sha256']
    sources[f.stem]=r
    if f.stem.isdigit():html[int(f.stem)]=(here/r['local_path']).read_text().splitlines()
assert set(html)==set(range(1,13))
save('sources.tsv',list(sources.values()))
(here/'derived.sha256').write_text(f"{digest(text_path)}  {text_path}\n")
lines=(here/text_path).read_text().splitlines()
page=section=None
addresses={}
for n,s in enumerate(lines,1):
    if m:=re.match(r'^\[HTML (\d+)\]',s):page=int(m[1])
    if m:=re.match(r'^(\d+)\)',s):section=int(m[1])
    addresses[n]=(page,section)

refs={}
def ref(n):
    if n in refs:return n
    page,section=addresses[n]
    s=lines[n-1]
    matches=[j for j,l in enumerate(html[page],1) if s and s in l]
    assert len(matches)==1,(n,s,matches)
    src=sources[str(page)]
    refs[n]=dict(line=n,section=section or '?',text_file=text_path,html_page=page,
                 html_line=matches[0],local=src['local_path'],original_url=src['original_url'],
                 key=s[:64])
    return n

for n in (368,375,377,379,382,383,387,400,402,432,433,439,441,443,444,581,643,843,
          943,944,946,947,993,994,997,1004,1005,1029,1030,1038,1039,1059,1077,1078,1079,1080,
          151,161,164,169,170,176,179):
    ref(n)

seasons=['spring','summer','autumn','winter']
zodiac='Aries Taurus Gemini Cancer Leo Virgo Libra Scorpio Sagittarius Capricorn Aquarius Pisces'.split()
# The source assigns seven thirds to a sign. Check against the eight shared slots of §133.
weather_seq=[('autumn',1039)]*5+[('winter',1059)]*7+[('spring',1005)]*7+[('summer',1030)]*7+[('autumn',1039)]*2
figs=load(Path('reading.tsv'))
assert len(figs)==28
out=[]
for i,row in enumerate(figs,1):
    assert i==int(row['slot'])
    f=[ref(int(t)) for t in row['figure_lines'].split()]
    w=ref(int(row['naw_line']))
    assert any(row['count_ar'] in lines[n-1] for n in f),row
    assert any(row['name_ar'] in lines[n-1] for n in f),row
    # Check every reported duration in its own Arabic clause in order.
    clause=re.split(r'(?:ونوء(?:ها|ه)?|ونوؤه)',lines[w-1])[-1]
    durations=[int(a) for a in (row['naw_first'],row['naw_other']) if a!='-']
    nums={'ليلة':1,'ثلث':3,'ثلاث':3,'ثلاثة':3,'أربع':4,'خمس':5,'ستّ':6,'ست':6,'سبع':7}
    attested=[nums[t] for t in re.findall(r'(?<!\w)(ليلة|ثلث|ثلاثة|ثلاث|أربع|خمس|ستّ|ست|سبع)(?!\w)',clause[:90])]
    assert attested[:len(durations)]==durations,(i,attested,durations,clause[:90])
    sec=lambda t:' '.join(str(n) for n in dict.fromkeys(addresses[t0][1] for t0 in t))
    src=refs[f[0]]
    j=(i-1)//7
    z=Counter(zodiac[b//7] for b in range(3*(i-1),3*i))
    zref='1077' if i<=9 else '1077 1078' if i==10 else '1078' if i<=23 else '1078 1079' if i==24 else '1079' if i==25 else '1079 1080' if i==26 else '1080'
    omen,omref={4:('ill','439 577 581'),18:('ill','439 581 770'),24:('auspicious name','804')}.get(i,('?','?'))
    out.append(dict(slot=i,name_ar=row['name_ar'],name=row['name'],stars=row['stars'],
                    feature=row['feature'],notes=row['notes'],count_ar=row['count_ar'],
                    figure_sections=sec(f),figure_lines=row['figure_lines'],local=src['local'],original_url=src['original_url'],
                    red_description=int(i in (4,18)),omen=omen,omen_lines=omref,
                    naw_first=row['naw_first'],naw_other=row['naw_other'],naw_unit='days' if i==1 else 'nights',
                    naw_section=sec([w]),naw_line=w,setting_interval_days=14 if i==10 else 13,interval_lines='379 382',
                    half='Syrian' if i<15 else 'Yemeni',half_line=377,opposite=(i+13)%28+1,opposite_line=1004,
                    sun_season=seasons[j],sun_line=[944,946,946,947][j],
                    naw_season=weather_seq[i-1][0],naw_season_line=weather_seq[i-1][1],
                    zodiac_thirds=' '.join(f'{k}={v}' for k,v in z.items()),split=int(len(z)==2),
                    zodiac_lines=zref))
assert [r['slot'] for r in out if r['split']]==[3,5,10,12,17,19,24,26]
assert [r['slot'] for r in out if r['red_description']]==[4,18]
assert sum(r['setting_interval_days'] for r in out)==365
assert all(out[r['opposite']-1]['opposite']==r['slot'] for r in out)
assert [r['stars'] for r in out[17:23]]==['1','2','8','0','2','2']
assert [r['slot'] for r in out if r['stars']=='?']==[28]
save('stations.tsv',out)
save('references.tsv',[refs[k] for k in sorted(refs)])
print('Star counts',Counter(r['stars'] for r in out))
print('Weather periods',Counter(r['naw_first'] for r in out))
print('Checked source lines',len(refs),'originals',len(sources))
