"""Build the offline comparison page, with existing images linked in place."""
from pathlib import Path
import csv, json, os
from html import escape
os.chdir(Path(__file__).resolve().parent)

def rows(path):
    with open(path, newline='', encoding='utf-8-sig') as f:
        return list(csv.DictReader(f, delimiter='\t'))

by_name={Path(r['crop']).stem:r for r in rows('../references/references.tsv')}
plants=[]
for stem,gloss,name in [
        ('apium','Celery','appio'),('feniculus','Fennel','finocchio'),
        ('petrosilinum','Parsley','prezzemolo'),('sparagus','Asparagus','sparagi'),
        ('brusti','Butcher’s broom?','brusci')]:
    p=by_name[stem]
    plants.append(dict(gloss=gloss,name=name,heading=p['heading_or_phrase'],
        image='../references/'+p['crop'], obs=p['observation'],fol=p['folio'],column=p['column'],
        pdf=p['source']+'#page='+p['pdf_page'],remote=p['original_url']+'#page='+p['pdf_page']))
    assert Path(plants[-1]['image']).is_file() and Path(p['source']).is_file()

notes={r['canister']:r['note'] for r in rows('../../recipe-parallels/formulas/formulas.tsv')}
groups={}
for r in rows('../panels/crosswalk.tsv'):
    v=r['canister']
    k='V'+v
    sheet=r['sheet']
    if k not in groups:
        groups[k]=dict(panel=r['panel'],sheet=sheet,note=notes[v],scan=r['scan'],
          image='../panels/blind/'+sheet+'.png',context='../panels/blind/context/'+sheet+'.png',
          pdf=r['local_file'],remote=r['yale'],status=r['status'],
          bounds=[int(r['sheet_'+a]) for a in ('x0','y0','x1','y1')],
          wide=[int(r['context_'+a]) for a in ('x0','y0','x1','y1')],drawings=[])
    groups[k]['drawings'].append(dict(code=r['code'],drawing=r['drawing'],x=int(r['tag_center_x']),
          box=[int(r[a]) for a in ('left','top','right','bottom')]))
assert len(groups)==7
profiles={r['code']:r for r in rows('../predictions/descriptions.tsv')}
for p,key in zip(plants,'PMLKN'):
    p['key']=key
    r=profiles[key]
    p['prediction']=r['below_ground_if_intact']+' '+r['above_ground_if_visible']
for r in rows('../scoring/summary.tsv'):
    if r['readers']=='ab' and r['accept']=='12':
        groups['V'+r['canister']]['maximum']=r['maximum']
for r in rows('../scoring/pairs.tsv'):
    g=groups['V'+r['canister']]
    d=g['drawings'][int(r['slot'])-1]
    assert d['code']==r['code'] and d['drawing']==r['drawing']
    d.setdefault('readers',{})[r['description']]=[r['a'],r['b']]
for g in groups.values():
    assert len(g['drawings'])==5
    assert 'maximum' in g and all(set(d['readers'])==set(profiles) for d in g['drawings'])
    assert all(Path(g[t]).is_file() for t in ('image','context','pdf'))
links={'Study overview':'../index.html','Full report':'../README.md','Source text':'../../recipe-parallels/roots/README.md','Herbal entries':'../references/README.md',
       'Botanical evidence':'../predictions/README.md','Selection rules':'../protocol.md',
       'Panel key':'../panels/README.md','Drawing coordinates':'../panels/crosswalk.tsv',
       'Reader A':'../reader-a/README.md','Reader B':'../reader-b/README.md','Scores':'../scoring/README.md'}
nav=''.join(f'<a href="{escape(path)}">{name}</a>' for name,path in links.items() if Path(path).is_file())
html=Path('template.html').read_text(encoding='utf-8')
Path('index.html').write_text(html.replace('@@links@@',nav)
    .replace('@@plants@@',json.dumps(plants,ensure_ascii=False))
    .replace('@@groups@@',json.dumps(groups,ensure_ascii=False)),encoding='utf-8')
