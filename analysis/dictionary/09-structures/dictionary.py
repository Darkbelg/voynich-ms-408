from build_maps import *
from PIL import Image
from itertools import groupby
import re
def build():
    entries={}
    sites=defaultdict(list)
    cov=read(A/'mapping/coverage.csv',',')
    kinds={'Opening':'Candidate recurring lead. Test how many different continuations it permits.',
           'Ending':'Candidate finish. Check whether it also occurs before more low writing.',
           'Label':'Possible label. Compare both the object and the nearest running text.',
           'Group':'Possible reusable unit. A smaller part might carry the resemblance.',
           'Sequence':'Candidate repeated frame. Test changes to its parts independently.',
           'Band':'Candidate repeated arrangement. Compare the neighbouring tracks.'}
    for e in data(A/'../07-lexicon/entries.js'):
        key=e['id']
        entries[key]=dict(id=key,lane='earlier',title=e['title'],form=e['visible'],function=kinds[e['type']],rival=e['alternative'],support=e['comparison'],against='',next='',kind=e['type'])
    for r in read(A/'locations.csv',','):
        key=r['entry']
        if key not in entries:continue
        n=int(r['scan'])
        role={'contrast':'counter','unclear':'uncertain','parallel':'variant'}.get(r['relation'],r['relation'])
        sites[key].append(dict(scan=n,b=rect(r),turn=int(r['clockwise'] or 0),visible=r['visible'],neighbours=r['nearby'],
            position='Earlier selection · '+r['layer'],illustration=cov[n-1]['layout'],role=role,caution=r['caution'],reason=r['comparison'],src='../08-concordance/'+r['crop'],source='../08-concordance/'+r['link']))
    for k,e in entries.items():
        contra=[s for s in sites[k] if s['role']=='counter']
        if contra:e['against']=contra[0]['reason']+' (scan '+str(contra[0]['scan'])+')'
        else:e['against']='No separate contrast linked. The extent of this resemblance remains open.'
        e['next']='Compare the original cut to nearby ink and check the proposed continuation on another leaf.'
        assert sites[k],k
        sites[k].sort(key=lambda s:s['role']!='example')
    new=defaultdict(list)
    for folder in ('entries','syntax','anchors','rings','challenge','transfer','continuity/a','continuity/b','meaning','flanks','loss','surfaces','trials/early','trials/late','doubles','loss/hidden','turns','outlines/contact','outlines','outlines/pool','outlines/light','recuts','middles'):
        ids={}
        for r in read(D/folder/'entries.tsv'):
            assert None not in r and all(r.values()),r
            key=folder.replace('/','-')+'-'+r['id']
            assert key not in entries
            ids[r['id']]=key
            entries[key]=dict(r,id=key,lane=folder)
        for i,r in enumerate(read(D/folder/'sites.tsv'),2):
            assert None not in r and None not in r.values(),(folder,i)
            k=ids[r['entry']]
            n=int(r['scan'])
            b=rect(r);check(pages[n-1],b)
            s={field:r[field] for field in ('visible','neighbours','position','illustration','role','caution')}
            assert s['role'] in ['example','counter','variant','uncertain'],s
            s.update(scan=n,b=b,turn=int(r['turn']),source=f'{folder}/sites.tsv#L{i}',src=f'crops/{k}-{i}.png')
            sites[k].append(s)
            new[n].append(s)
        for key in ids.values():
            assert len(sites[key])>=2,key
    # Keep every diagram trial, including agreed negatives and reader abstentions.
    selection={r['card']:r for r in read(D/'challenge/selection.tsv')}
    for i,r in enumerate(read(D/'challenge/decoded.tsv'),2):
        k,target,what={'P':('CH1','10','Tall pair'),'O':('CH2','10','Free oval'),'D':('CH3','01','Low extension')}[r['feature']]
        k='challenge-'+k
        t=selection[r['card']]
        n=int(t['scan']);b=rect(t);check(pages[n-1],b)
        if any(s['b']==b and s['scan']==n for s in sites[k]):continue
        outcome=r['both']
        loc={'10':'left only','01':'right only','00':'absent','11':'both halves'}.get(outcome,'unresolved')
        s=dict(scan=n,b=b,turn=int(t['turn']),source=f'challenge/decoded.tsv#L{i}',src=f'crops/trial-{t["card"]}.png',
          visible=what+' · '+loc,neighbours='Short run in the outer circuit of figures. Compare the next slot along this circuit.',
          position=f'Wheel {t["wheel"]} · {t["ray"]} · card {t["card"]}',illustration=cov[n-1]['layout'],
          role='uncertain' if '?' in outcome else 'variant' if outcome==target else 'counter',
          caution=f'Reader A {r["A"]} / B {r["B"]} · left and right in local view. 1 present, 0 absent, ? unclear.')
        sites[k].append(s)
        new[n].append(s)
    from inspection.merge import append
    append(sites,new,cov)
    from middles.append_sites import attach
    attach(sites,new,cov)
    (D/'crops').mkdir(exist_ok=True)
    for n,ss in new.items():
        with Image.open(D/pages[n-1]['file']) as im:
            for s in ss:
                im.crop(s['b']).rotate(-s['turn'],expand=True).save(D/s['src'])
    with open(D/'occurrences.csv','w') as f:
        out=csv.writer(f)
        out.writerow('entry title scan folio x0 y0 x1 y1 clockwise role visible neighbours position illustration caution comparison crop source local_tiff yale sha256 link'.split())
        for k,ss in sites.items():
            for i,s in enumerate(ss):
                p=pages[s['scan']-1]; check(p,s['b'])
                assert (D/s['src']).is_file()
                out.writerow([k,entries[k]['title'],p['n'],p['label'],*s['b'],s['turn'],*[s.get(field,'') for field in ('role','visible','neighbours','position','illustration','caution','reason','src','source')],p['file'],p['url'],p['sha'],f'index.html#entry/{k}/{i}'])
    print(Counter(e['lane']for e in entries.values()),len(entries),'entries',sum(map(len,sites.values())),'selections',sum(map(len,new.values())),'new')
    (D/'dictionary.js').write_text('const entries='+save(entries)+',sites='+save(sites)+';\n')
if __name__=='__main__':build()
