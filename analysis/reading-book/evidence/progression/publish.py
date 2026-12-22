"""Preserve the previous proposals at each revised site."""
from ..model import book,rows,table,write,HERE
from .prepare import OUT,SHA
from pathlib import Path
from collections import Counter
import hashlib

def packet(folder):
    result={}
    for t in table(OUT/'observations.tsv'):
        if not t['area'].startswith(folder.name):continue
        obs=[]
        for k in ('1','2'):
            matches=[r for r in table(folder/(k+'.tsv')) if (r['area'],r['x'])==(t['area'],t['x'+k])]
            if len(matches)==1:obs.append(matches[0])
        if len(obs)==2 and t['use1']==t['use2']=='1':
            result[int(t['ink'])]=({'file':str(Path(next(z['photo'] for z in table(folder/'areas.tsv') if z['area']==t['area'])).relative_to(HERE.parents[2])),'box':t['box']},*obs)
    return result

dots={69008008:('beech','Test a break after the descending pocket, as at 69008006. Both tall neighbours also leave comparable intervals below their upper strokes. The pocket could belong with either side.')}
withdraw={149018005:('plum','The 8–9 px gap after the descending loop matches the 9 px interval on its left. Compare the 60–61 px before the next triangle at 149018007. Leave the start of the barred pair open.')}
opened={
69008007:'Both readers see a 17–19 px interval below the tall return. Compare the similar intervals on both sides of the next tall form. The overhang makes a division uncertain.',
69008009:'Both readers see 15–17 px low down. The high return is faint and the boxes overlap. Compare the pocket before these shafts and the two slants after them.',
62003042:'Both readers see 26–27 px on each side of the small ring. This could isolate it. Elsewhere the ring usually stays with the descending loop and tall shafts that follow here.',
186044007:'Both readers see 14–15 px after the ring. It lies at the start of the close view and the box gap is just 11 px. Leave the break open.'}
strong={
69008006:'Both readers see two free cups then a pocket and 29 px before tall shafts. Compare the narrower intervals on either side of the next pocket.',
76005006:'Both readers find 29 px after the pocket. Compare the same ending after two cups at 69008006. The faint opening sign remains uncertain.',
25001021:'Both readers find 20 px after the pocket. The triangle, ring, single tall post and two cups recur before another pocket at 25005025.',
170002023:'Both readers find 29 px after the pocket. Compare the closer gaps around the single open cup at 170002014.',
202010006:'Both readers measure 34–35 px after the descending hook. Both are less sure of its shape. A clear gap can survive an uncertain sign.',
200013015:'Both readers see 24 px before the marked bar. Compare the same start on the next line, again after a descending loop. Both groups close at a pocket before a triangle.',
200014005:'Both readers see 25–28 px before the marked bar. Compare 200013015. Only the place just before the pocket changes in the following group.',
205022006:'Both readers see 23 px before the marked bar. Compare 205024012. The extra cup comes first in this entry.',
205024012:'Both readers see 23–24 px before the marked bar. The loop replaces the second free cup seen two rows above.',
153007026:'Both readers see 22–23 px before the next triangle. Here a double loop precedes the pocket. Compare the earlier cup and loop on this leaf.',
145033029:'Both readers see 31–32 px after the low curl and descent. Compare the corresponding group at 145030032.',
149022030:'Both readers find 31 px after the pocket. This is the middle of three similar groups. The second free cup here is less distinct.',
149018040:'Both readers find 22–23 px after the pocket. Compare the endings at 149023042 and 149030029.',
149030029:'Both readers find 51–52 px after the pocket. Compare the closer interval after the corresponding group at 149018040.'}
notes={
25005019:'Both readers find only 7 px here. The triangle, ring, tall post, two cups and pocket also start after a much clearer gap at 25001015. Retain the trial space for this recurrence.',
67030002:'The surrounding strokes predict a small ring here. Both readers see a dark block without a definite hollow. Keep the question mark.',
69008003:'Both readers suggest a tall form with an unclear left tip. Two open cups follow. No firm third cup can be separated from the damaged area.',
76005001:'Both readers tentatively see a triangular eye. The faint descending stroke may belong to the line below. Compare 69008001.',
62003047:'One reader suggests a pocket and the other a low arch. The return below the line is uncertain. Compare 155034041 before using this ending.',
155034041:'The readers disagree between a descending pocket and a low arch at the edge. Compare 62003047. The sequence alone cannot supply the descent.',
170002014:'Both readers find one low cup with open tips. The available width also favours a single cup here.',
187018052:'A ring would be frequent here. Both readers see a high narrow eye and projecting foot. One suggests G54 and one G63. Neither finds a secure tail. Keep open.',
202009012:'Both readers see a descending loop followed by 12–13 px. Its book assignment is tentative, so omit this copy from the firm six-site comparison.',
200013018:'First line beside the star. The marked bar covers its own cups. A free cup and a double loop precede the pocket. On the next line a second free cup takes the place of this loop.',
200014008:'The two free cups meet here. Compare the double loop at 200013018. A descending loop precedes both groups and a triangle and ring follow both.',
205022009:'Two free cups after the marked bar on the first line. Compare 205024015 and the opposite order at 200013018.',
205024015:'One free cup and a double loop before the pocket on the later line. The first line at 205022009 has two free cups instead.',
184012010:'Both readers see a double loop between the free cup and pocket. Compare the open cup in the corresponding place on the next line. Both pockets precede a clear interval and ring.',
184013005:'The two free cups touch and both readers find 31 px after the pocket. Compare 184012010 where a double loop replaces this cup.',
139045032:'This cup and the double loop at 139046025 have three matching sites on the left and two on the right. A fourth site back differs.',
139046025:'Both readers suggest a double loop close to the pocket. Compare the second open cup at 139045032.',
139034013:'The first of three groups ends with two free cups and a pocket. The other two take a double loop in place of the second cup. Compare 139034018 and 139034024.',
186012031:'A double loop here despite three nearby cups on the left. Compare the second cup at 186044015 with only one nearby cup.',
186044015:'This cup and the double loop at 186012031 run counter to the tendency to repeat nearby cups.',
149018012:'Compare the three copies on row 23. Each has a second cup where this group has a double loop. Counting all matches separately gives this one example too much weight.',
149022018:'First of three copies with two free cups. Compare 149022029 and 149022040 and the double loop at 149018012.',
153007025:'The double loop occurs later here. Both readers see a looped left tip at 153007023, unlike the free tips in the two groups above. The book leaves these tips unspecified.',
148010026:'Compare 148011012 and 148024017. Both readers see a looped left tip on the tall form here and free tips there. The recorded groups may hide another difference.',
183012036:'A double loop precedes this pocket at a proposed end. Compare the second cup before the wrap at 183038041 and the second cup at a proposed end at 183039031.',
183038041:'The same five places as at 183012036 except for an extra cup in place of the double loop. Here the writing continues onto the next line.'}

def main():
    ps=book()
    index={a.ink:(r,a) for rr in rows(ps).values() for r in rr for a in r.sites}
    saved=HERE/'carry/before/thirteenth.tsv'
    fresh=not saved.exists()
    if fresh:assert hashlib.sha256((HERE.parent/'readings.js').read_bytes()).hexdigest()==SHA
    old={} if fresh else {int(t['ink']):t for t in table(saved)}
    previous=list(table(HERE/'review.tsv'))
    archive,extra,tests=[],[],[]
    replies=[[],[]]
    assert len(set(strong)|set(dots)|set(withdraw)|set(opened)|set(notes))==sum(map(len,(strong,dots,withdraw,opened,notes)))
    for ink in sorted([*strong,*dots,*withdraw,*opened,*notes]):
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
        elif ink in strong:
            assert (d,g)==('space','tentative')
            after,strength,basis=d,'strong',strong[ink]
        elif ink in opened:
            assert g=='joined'
            after,strength,basis='none','open',opened[ink]
        else:
            after,strength,basis=d,g,notes[ink]
        extra.append(dict(site,before=d,grade=g,after=after,strength=strength,basis=basis))
    assert len(extra)==len(strong|opened|notes|withdraw|dots)
    if fresh:
        assert not {int(t['ink']) for t in previous}&{t['ink'] for t in extra}
        write(saved,archive)
        write(HERE/'review.tsv',previous+extra)
    else:
        assert not old
        assert all({k:str(v) for k,v in z.items()} in previous for z in extra)
    for suffix,data in zip(('','a','b'),(tests,*replies)):
        write(OUT/f'progression{suffix}.tsv',data)
    print(len(extra),Counter((t['grade'],t['strength']) for t in extra))
if __name__=='__main__':main()
