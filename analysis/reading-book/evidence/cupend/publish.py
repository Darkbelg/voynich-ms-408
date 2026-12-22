"""Publish reviewed intervals and preserve previous edits and unchanged assignments."""
from .check import packet
from .select import OUT,book,rows,table,write,HERE
from collections import Counter
import hashlib

# A division applies after this physical site. Every change of dot has two reports.
dots={
91003031:('vine','Both readers separate the large return from the arch and two free slants. Neither sees a projecting foot securely. Compare the angled foot at 91001031.'),
172010011:('bay','The indexed boxes leave 4 px under a high arm. Both readers see 29 px between the feet and the first cup. Try the paired shafts separately. On this line the three cups go on to a double loop.'),
180005028:('twig','The high arch extends over the open cup, leaving the feet apart. The hook connection may be broken. Try a division here as well as after the two cups.'),
180028031:('twig','There is space on both sides of the angled foot. Compare the hook at 194005027. A short separate group is possible.'),
194005027:('../pivot/pairD','The upper hook overlaps the box of the low arch. Both readers see space at writing height. A pocket precedes the hook, and a close arch and loop follow. The hook may instead go with the arch.')}
withdraw={
162040033:('fruit','Fading near the fold could conceal an extra stroke. The last curve may have a descent. Both readers question what lies in the pale interval.'),
167029001:('oak','The pocket at the return to the left margin sits only 9 px from a possible hooked foot. Compare the last two signs on the preceding line.'),
179001020:('pod','Just under the roots the two readers disagree between close and uncertain. The interval after the hook is more than twice as wide.'),
180028025:('twig','A small wedge near x6772 and a thin descending stroke intervene before the ring. It could be part of the drawing. The formerly strong dot depends on ignoring this ink.')}
opened={
204035007:'Both readers see a clear 14 px before the high shafts, much less than the 35–36 px before this oval. A separate oval and an attached opening both remain possible.',
97007011:'The low ring leaves about 18–20 px before the shafts. One reader finds clear room, the other hesitates. The high tips alone do not decide the space.',
162040036:'A brown patch around x7368 at the fold could be damage or a further stroke. One reader sees room after it, the other is unsure.'}
notes={
34022006:'Both readers see three open curves after the shafts, then 42 px before the double loop. Compare 172010011 where the larger gap comes before the cups.',
48012017:'Two pairs of readers see a clear interval before the oval, about 46–47 px. This is the only wide gap after these five sites among 886 straight matches. Other cups can lead into the oval.',
81019027:'Both readers find a final cup after a faint double loop at the end of the line. Compare 86001053. Neither ending determines whether the following line starts a new word.',
86001053:'A single open cup ends this line after the double loop. Compare the much fainter ending at 81019027. No secure sentence break.',
91001035:'After the returning bowl, two bridged cups with a raised hook and two more cups lie between gaps. The next triangle is 36–37 px away. Compare 91003035.',
91003035:'There are about 44 px on each side of these four feet. The high hook looks detached and the bar under it is uncertain. On the first line the hook looks connected.',
113013019:'The last pale curve may belong with the construction to its left. No reliable reading of the whole closing.',
120002014:'Both readers find the interval, but both see a possible tail on the last cup. Check a descending pocket before treating it as two unbarred cups.',
134035005:'A final open cup lies beside the pale outline of the figure. The two earlier feet may share a bar. A separate label can end here without implying punctuation.',
163002020:'Both readers measure about 29 px to a curve in the crease. The next cup stands beside it. A fold could account for the interval.',
163012019:'Both readers find a gap but see a possible oval at the left of it. The pale rim may be broken.',
167028014:'About 14 px to the hook by the leaf, close to one reader and uncertain to the other. Compare the first two sites of the following row.',
167028015:'The hook ends the row by the green leaf. At the left margin the pocket and possible hook recur. The two appearances could be separate or form a longer sequence across the turn.',
172008040:'This line ends short of its neighbours. The next line begins with looped shafts and a possible raised mark, like a starred opening on f107v. There is no star here and a line wrap remains plausible.',
178013094:'The gap before the double loop looks clear. Green staining makes the third cup uncertain. A short leg may survive beside it.',
180009037:'About 46–47 px before the double loop. A faint upright at the edge of the green wash may close the preceding curve or descend from it.',
180028029:'Beyond the box a backward hook almost closes this curve. Both readers measure 14 px after that trace and disagree on the gap. A damaged ring remains possible.',
185039049:'Both readers see only 5–6 px from the returning bowl to a final cup. Elsewhere after three slants and a bowl we often see space. Try both readings.',
185039050:'A small open curve stands at the end of the row after the bowl. The following line starts with a low ring. No secure link or sentence break.',
190030034:'Both readers find about 47 px before the shafts with a free left tip. Compare the looped tip at the similar internal gap on f113v.',
192010031:'A shorter row precedes a pale star and paired shafts with a triangular left loop. Compare the same basic opening inside the line at 200036022. The star supports an entry break.',
194011051:'The pale star spans this and the following row. The next line begins with looped shafts, a raised hook and an additional cup. An entry division is plausible. Exact alignment with the star is uncertain.',
200036021:'Both readers see 47–48 px before looped shafts and a raised hook. Similar openings follow stars on f107v and f115v. No independent sign of a sentence ending here.',
201002050:'Both readers suspect that the fourth apparent cup is the lower loop of the next form. Try three cups before the double loop. The original two guides remain separately accessible.',
204020033:'The next row starts by a red-centred star. Both readers question the join between the last cup and a descending stroke. A damaged or separate stroke could change the apparent match to f107v.'}

def main():
    ps=book()
    index={a.ink:(r,a) for rr in rows(ps).values() for r in rr for a in r.sites}
    saved=HERE/'carry/before/eighth.tsv'
    fresh=not saved.exists()
    if fresh:assert hashlib.sha256((HERE.parent/'readings.js').read_bytes()).hexdigest()=='8d15cb4047294c89ca938f712fd2dbffd7b22c17e7d9d67bb0b7d34622f6981a'
    old={} if fresh else {int(t['ink']):t for t in table(saved)}
    previous=list(table(HERE/'review.tsv'))
    archive,extra,tests=[],[],[]
    replies=[[],[]]
    assert len(set(dots)|set(withdraw)|set(opened)|set(notes))==sum(map(len,(dots,withdraw,opened,notes)))
    for ink in sorted([*dots,*withdraw,*opened,*notes]):
        r,a=index[ink]
        p=ps[r.s-1]
        site=dict(scan=r.s,row=r.n,ink=ink,part=a.part)
        if fresh:
            assert str(a.idx) not in p.get('priorTrial',{}),ink
            d,g,t=p['evidence'][a.idx]
            archive.append(dict(site,idx=a.idx,decision=d,grade=g,details=t))
        else:
            rec=old.pop(ink)
            assert int(rec['idx'])==a.idx
            d,g=rec['decision'],rec['grade']
        if ink in dots or ink in withdraw:
            batch,basis=(dots|withdraw)[ink]
            right=r.sites[r.sites.index(a)+1]
            loc,u,v=packet(OUT/batch)[ink]
            assert loc['file']==p['source'] and a.box==tuple(map(int,loc['box'].split()))
            assert (ink in dots)==(d=='none')==(u['gap']==v['gap']=='clear')
            if ink in withdraw:assert 'clear' not in (u['gap'],v['gap']) and d=='space'
            after,strength=('space','tentative') if ink in dots else ('none','open')
            x,y=a.box,right.box
            ref=dict(scan=r.s,row=r.n,left=ink,right=right.ink)
            tests.append(dict(ref,x=(x[2]+y[0])//2,y=(x[1]+x[3]+y[1]+y[3])//4,left_center=(x[0]+x[2])//2,right_center=(y[0]+y[2])//2))
            for arr,obs in zip(replies,(u,v)):
                arr.append(dict(ref,gap={'clear':'wide','close':'close','doubtful':'unsure'}[obs['gap']],px=obs['px'],evidence=obs['observation']))
        elif ink in opened:
            assert g=='joined'
            after,strength,basis='none','open',opened[ink]
        else:
            after,strength,basis=d,g,notes[ink]
        extra.append(dict(site,before=d,grade=g,after=after,strength=strength,basis=basis))
    if fresh:
        assert not {int(t['ink']) for t in previous}&{t['ink'] for t in extra}
        write(saved,archive)
        write(HERE/'review.tsv',previous+extra)
    else:
        assert not old
        assert all({k:str(v) for k,v in z.items()} in previous for z in extra)
    for suffix,data in zip(('','a','b'),(tests,*replies)):
        write(OUT/f'cupend{suffix}.tsv',data)
    print(len(extra),Counter((t['grade'],t['strength']) for t in extra))
if __name__=='__main__':main()
