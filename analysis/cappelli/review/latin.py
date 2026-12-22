import re, collections, sys
def stats(words, label):
    n=len(words); P=lambda k: f'{k} ({100*k/n:.2f}%)'
    print('==',label,'words',n)
    con=sum(1 for w in words if (w.startswith('con') or w.startswith('com')) and w!='cum'); cum=sum(1 for w in words if w=='cum')
    print(' con-/com- words', P(con), '| of which len>3', P(sum(1 for w in words if (w.startswith('con') or w.startswith('com')) and len(w)>3)), '| cum', P(cum))
    print(' -us', P(sum(w.endswith('us') and len(w)>2 for w in words)), '| -us incl. "us"?', P(sum(w.endswith('us') for w in words)))
    print(' -us/-os/-is', P(sum(w.endswith(('us','os','is')) and len(w)>2 for w in words)), '| any final s', P(sum(w.endswith('s') for w in words)))
    print(' con..us', P(sum((w.startswith('con') or w.startswith('com')) and w.endswith('us') for w in words)))
    print(' final m', P(sum(w.endswith('m') for w in words)), '| final um', P(sum(w.endswith('um') for w in words)))
    print(' qu-', P(sum(w.startswith('qu') for w in words)))
    us=collections.Counter(w[-3] for w in words if w.endswith('us') and len(w)>2); t=sum(us.values())
    print(' letter before -us top2', f'{100*sum(v for _,v in us.most_common(2))/t:.1f}%', us.most_common(3))
    s=collections.Counter(w[-2] for w in words if w.endswith('s') and len(w)>1); t=sum(s.values())
    print(' letter before final s top2', f'{100*sum(v for _,v in s.most_common(2))/t:.1f}%', s.most_common(4))
    m=collections.Counter(w[-2] for w in words if w.endswith('m') and len(w)>1); t=sum(m.values())
    print(' letter before final m top2', f'{100*sum(v for _,v in m.most_common(2))/t:.1f}%', m.most_common(3))
    # Cappelli's raised-9 gloss "us, os, is, s" plus the 9 for -cum/-con at word end (tecum, secum) and -bus via b9
    endc=collections.Counter(w[-1] for w in words); print(' top final letters', [(k,f'{100*v/n:.1f}') for k,v in endc.most_common(4)], 'top2 share', f'{100*sum(v for _,v in endc.most_common(2))/n:.1f}%')
txt=open('./analysis/bouchard-overlap/originals/voynich_phase28/data/source_texts/latin.txt',encoding='utf-8',errors='replace').read().lower()
w=re.findall(r'[a-z]+',txt); stats(w,'Apuleius (project baseline)')
# rough medieval medical Latin: Latin lines of Green's Trotula edition (English translation and apparatus filtered out heuristically)
LAT=set('et in cum de ad est uel vel que quod ut non sunt ex per aut si enim autem accipe item fiat ei eius eam eis super ita sicut postea uero vero hoc mulier mulieres matrice aqua uino oleo puluerem fac da detur sit fit ab sed etiam quia quando ubi'.split())
ENG=set('the and of to with is be it that for which a an by this as are or from let her she they on at should if not these into one'.split())
lat=[]
for line in open('./analysis/reproductive-tests/05-recipes/derived/green.txt',encoding='utf-8',errors='replace'):
    if re.search(r'\bom\.|—[a-z]{1,2}\.|[A-Z]{3,}\b',line): continue
    t=re.findall(r'[a-z]+',line.lower())
    if len(t)<5: continue
    l=sum(x in LAT for x in t); e=sum(x in ENG for x in t)
    if l>=2 and e==0: lat.extend(t)
stats(lat,'Trotula Latin lines (heuristic filter)')
open('trotula_latin_sample.txt','w').write(' '.join(lat[:3000]))
