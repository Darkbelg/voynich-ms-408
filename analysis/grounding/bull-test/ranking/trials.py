"""One fixed visual index, explicit reference predictions, no language model or inferred word breaks."""
from export import here, base, repo, rows, save, Counter, defaultdict
from itertools import combinations, permutations, product, groupby
from math import factorial
from pathlib import Path
import json

A,B='▲■✦▼▼▷','▲■◆▲◈'
glosses=['May','neck','throat','planting','Moon','favourable','Venus','cold','dry','Taurus']
families=['May','neck or throat','planting','Moon','favourable','Venus','cold or dry','Taurus']
family={g:next(f for f in families if g in f.split(' or ')) for g in glosses}
allrows=list(rows(here/'runs.tsv'))
byid={r['run']:r for r in allrows}
known=[r for r in allrows if r['use']=='1']
bands=[r for r in allrows if r['band']]
subjects=list(dict.fromkeys(r['subject'] for r in bands))
others=set(subjects)-{'Taurus'}
assert len(subjects)==10 and len(bands)==998
T={'Taurus'}
def names(group):return ' '.join(x for x in subjects if x in group)
def st(s):return set(s.split()) & set(subjects)
def occ(s,r):return r['use']=='1' and s==r['signs']
def find(s,seq):return [r for r in seq if occ(s,r)]
def slist(rr):return ' '.join(r['run'] for r in rr)
actions=list(rows(base/'lunar-actions/harley.tsv'))
fav={r['sign'] for r in actions if r['section_paragraph']=='54.1' and r['polarity']=='favour'} & set(subjects)
assert fav==st('Pisces Aries Taurus Cancer Virgo Sagittarius')
expected={g:T for g in glosses}
expected.update(Moon=set(subjects),favourable=fav,Venus=T|{'Libra'},cold=st('Taurus Virgo Pisces Cancer Scorpio'),dry=st('Taurus Virgo Aries Leo Sagittarius'))
alternate={
 'neck':[('cupping too',T|{'Aries'})],
 'planting':[('sowing too',T|{'Virgo'})],
 'Moon':[('literal Luna in either paragraph',set(subjects)-{'Libra'}),('literal Luna in body list',set(subjects)-{'Libra','Leo'}),('literal Luna in advice',st('Taurus Cancer Leo Virgo Scorpio Sagittarius')),('house, exaltation, fall',st('Cancer Taurus Scorpio'))],
 'favourable':[('without corrected Aries',fav-{'Aries'})]}
notes={'May':'Later names only. May and bull pictures coincide.','neck':'Assigned anatomy in §7. The Aries cupping warning also mentions the neck.','throat':'Assigned anatomy in §7. §54 adds a possible warning.','planting':'Trees in §54. Sowing is a separate action.','Moon':'Condition of the §54 series, whether written or supplied.','favourable':'Some action explicitly favoured in §54 paragraph one, with editorial correction.','Venus':'Two houses in §6.','cold':'Cold and moist or cold and dry in §5.','dry':'Hot and dry or cold and dry in §5.','Taurus':'Pictured subject. The wheel is the selection criterion.'}
def observed(key,mode):
    rr=[r for r in bands if r['use']=='1']
    if mode=='inner':rr=[r for r in rr if r['inner']=='1']
    if mode=='firm':rr=[r for r in rr if r['firm']=='1']
    if mode=='captions too':rr=[r for r in known if r['subject']]
    places=[r for r in rr if (key in r['signs'] if mode=='embedded' else key==r['signs'])]
    ss={r['subject'] for r in places}
    if mode=='both rams' and len({r['panel'] for r in places if r['subject']=='Aries'})<2:ss.discard('Aries')
    return ss,places
def metrics(p,o,universe=others):
    p=p&universe;o=o&universe
    return dict(predicted=len(p),hits=len(o&p),missing=names(p-o),extra=names(o-p),errors=len(o^p))
def ranking(data,score='errors',field='rank'):
    for row in data:row[field]=1+sum(x[score]<row[score] for x in data)
    return sorted(data,key=lambda d:d[score])
modes=['all','inner','firm','both rams','captions too','embedded']
OBS={(k,m):observed(key,m) for k,key in zip('AB',(A,B)) for m in modes}
SA,SB=[OBS[k,'all'][0]&others for k in 'AB']
assert SB==set()
hist=list(rows(here/'history/combinations.tsv'))
assert not set(' '.join(t['order'] for t in hist).split())-set(glosses)
# Project just the requested concepts from one source row. Never join separate statements.
def source_matches(seq):
    def where(r):
        words=r['order'].split()
        return [i for i in range(len(words)) if words[i:i+len(seq)]==list(seq)]
    def subseq(r):
        it=iter(r['order'].split())
        return all(g in it for g in seq)
    def ids(test):return ' '.join(r['id'] for r in hist if test(r))
    positive=lambda r:r['scope']=='direct' and r['polarity'] in ('descriptive','positive')
    return dict(in_order=ids(lambda r:positive(r) and where(r)),
                with_intervening=ids(lambda r:positive(r) and subseq(r) and not where(r)),
                warning_or_neutral=ids(lambda r:r['scope']=='direct' and not positive(r) and subseq(r)),
                context_only=ids(lambda r:r['scope']=='context' and subseq(r)),
                controls=ids(lambda r:r['scope']=='control' and subseq(r)))
def make_singles():
    records=[]; blanks=[]
    eligible=[r for r in bands if r['use']=='1']
    formes=defaultdict(set)
    for r in eligible:formes[r['signs']].add(r['subject'])
    controls=[v-T for v in formes.values() if 'Taurus' in v]
    for g in glosses:
        for k in 'BA':
            for m in modes:
                seen,pos=OBS[k,m]
                for typ,pred in [('primary',expected[g])]+alternate.get(g,[]):
                    opts=[('all nine',others)]
                    if g=='favourable':opts.append(('omit silent Gemini and Libra',others-{'Gemini','Libra'}))
                    for scope,universe in opts:
                        met=metrics(pred,seen,universe)
                        records.append(dict(term=g,slot=k,rule=typ,bands=m,scope=scope,expect=names(pred),found=names(seen),**met,locations=slist(pos)))
    save('sensitivity.tsv',records)
    single=[]
    for k in 'BA':
        temp=[]
        for r in records:
            if r['slot']==k and r['rule']=='primary' and r['bands']=='all' and r['scope']=='all nine':
                g=r['term'];pred=expected[g]-T
                temp.append(dict(**r,at_least_as_close=sum(len(s^pred)<=r['errors'] for s in controls),bull_forms=len(controls),note=notes[g]))
        single+=ranking(temp)
        for ref in ('unlabelled','universal'):
            pred=set() if ref=='unlabelled' else others
            blanks.append(dict(slot=k,reference=ref,**metrics(pred,OBS[k,'all'][0])))
    save('singles.tsv',single)
    save('baselines.tsv',blanks)
    print('single',[(t['slot'],t['term'],t['hits'],t['errors'],t['at_least_as_close']) for t in single])
    return single
def trial_pairs():
    rings=defaultdict(list)
    for r in bands:rings[r['panel'],r['band']].append(r)
    elsewhere={r['subject'] for group in rings.values()
               for r,t in zip(group,group[1:]+group[:1])
               if r['subject'] in others and occ(A,r) and occ(B,t)}
    out=[]
    for a,b in product(glosses,repeat=2):
        first=metrics(expected[a],SA)
        second=metrics(expected[b],SB)
        e=first['errors']+second['errors']
        joint=expected[a]&expected[b]&others
        details=source_matches((a,b))
        rev=source_matches((b,a))
        item=dict(A=a,B=b,errors=e,A_hits=first['hits'],A_missing=first['missing'],A_extra=first['extra'],B_hits=second['hits'],B_missing=second['missing'],B_extra=second['extra'],joint_prediction=names(joint),AB_other_subjects=len(elsewhere),**details,reverse_parallel=rev['in_order'],reverse_intervening=rev['with_intervening'],reverse_warning=rev['warning_or_neutral'],same_label=int(a==b))
        for mode in modes[1:]:
            item[mode+'_errors']=sum(metrics(expected[g],OBS[k,mode][0])['errors'] for k,g in zip('AB',(a,b)))
        out.append(item)
    rankings=ranking(out)
    save('pairs.tsv',rankings)
    seven=[]
    for fa,fb in product(families[:-1],repeat=2):
        tests=[r for r in out if family[r['A']]==fa and family[r['B']]==fb]
        seven.append(dict(A=fa,B=fb,errors=min(r['errors'] for r in tests),max_errors=max(r['errors'] for r in tests),variants=' | '.join(f"{r['A']} + {r['B']}" for r in tests),source_order=' '.join(sorted(set(' '.join(r['in_order'] for r in tests).split()))),reverse_order=' '.join(sorted(set(' '.join(r['reverse_parallel'] for r in tests).split())))))
    save('seven-rows.tsv',ranking(seven))
    print('ordered pairs',[(r['A'],r['B'],r['errors'],r['in_order']) for r in rankings if r['in_order'] and r['A']!=r['B']][:14])
    return rankings
def subsets():
    # The number of orders explodes, but an order cannot change either set prediction.
    # Enumerate matches from every source order by extracting every continuous slice.
    strict=defaultdict(set)
    loose=defaultdict(set)
    for r in hist:
        if r['scope']!='direct' or r['polarity'] not in ['descriptive','positive']:continue
        obs=r['order'].split()
        for i in range(len(obs)):
            for j in range(i+1,len(obs)+1):
                key=tuple(obs[i:j])
                if len(set(key))==len(key):strict[key].add(r['id'])
        for n in range(1,len(obs)+1):
            for key in combinations(obs,n):
                if len(set(key))==len(key):loose[key].add(r['id'])
    groups=[];sizes=[]
    for n in range(1,len(glosses)+1):
        tot=0;ok=0;skips=0
        for seq in combinations(glosses,n):
            u=set.union(*(expected[g] for g in seq))-T
            inter=set.intersection(*(expected[g] for g in seq))-T
            orders=[];jumps=[];non=0
            for order in permutations(seq):
                tot+=1
                if order in strict:
                    ok+=1;orders.append(' '.join(order)+' ('+', '.join(sorted(strict[order]))+')')
                elif order in loose:
                    skips+=1;jumps.append(' '.join(order)+' ('+', '.join(sorted(loose[order]))+')')
                else:non+=1
            groups.append(dict(size=n,terms=' + '.join(seq),orders=factorial(n),as_compound_missing=names(inter),as_compound_errors=len(inter^SB),alternative_senses_missing=names(u),alternative_senses_errors=len(u^SB),direct_orders=' | '.join(orders),skipped_terms=' | '.join(jumps),other_orders=non))
        sizes.append(dict(length=n,sets=sum(t['size']==n for t in groups),orders=tot,direct=ok,with_skips=skips,other=tot-ok-skips))
    save('sets.tsv',groups)
    save('lengths.tsv',sizes)
    print('sets/orders',len(groups),sum(r['orders'] for r in sizes),sizes[:4])
    return groups
def reassignment():
    # Preserve duplicated subject structure. Reassign labels of eight single subjects.
    one=sorted(others-{'Aries'})
    shuffles=list(permutations(one))
    form=defaultdict(set)
    for r in bands:
        if r['use']=='1':form[r['signs']].add(r['panel'])
    pop=[r for r,v in form.items() if {'f71v','f72r1'}<=v]
    print('shared by both panels',len(pop))
    ans=[]
    for m in ['all','inner','firm','both rams']:
        o=OBS['A',m][0]&others
        for g in glosses:
            p=expected[g]&others
            errs=len(p^o)
            histo=Counter()
            for perm in shuffles:
                moved=({'Aries'}&o)|{b for a,b in zip(one,perm) if a in o}
                histo[len(p^moved)]+=1
            ans.append(dict(rule=m,term=g,A_errors=errs,as_close_or_closer=sum(v for k,v in histo.items() if k<=errs),total=len(shuffles),distribution=json.dumps(dict(sorted(histo.items())))))
    save('reassign.tsv',ans)
    print('favourable',[r for r in ans if r['term']=='favourable'])
if __name__=='__main__':
    make_singles()
    trial_pairs()
    subsets()
    reassignment()
