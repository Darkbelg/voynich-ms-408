"""Translate explicit contour decisions to book parts. No automatic reclassification."""
from inventory import *
import sys
messages={
    'span':'A bar spans two distinct lower curves inside the old single-cup guide.',
    'hook':'A high hook rises from the side of a bent foot. Its upper end turns to the left. Retain the unusually curved foot in the comparison with G63.',
    'rise':'A separate raised curve sits above the shared bar. It has no clear connection to the line above. I read G5 with a detached mark.',
    'joinedrise':'A high open hook rises from the right part of the shared bar. The descending shaft above lies to its left. I read G5.',
    'free':'Two separate upper tips and two low returns. The open space above the feet favours two G296 cups.',
    'low':'Two upper tips are free. Contact low on the cups leaves two G296 outlines.',
    'bar':'A shared upper stroke spans both low returns. The two indexed cups form G2.',
    'thin':'A fine line runs between the tips above two distinct feet. The middle of the G2 bar is paler than its ends.',
    'foot':'The low curve continues the crossing. It is the foot of the same outline.',
    'single':'One upper tip and one returning foot. The older pair of guides covered a single cup.',
    'extra':'Two free tips and two low curves fit inside the old single-cup guide.',
    'one':'One open tip and one lower turn. I find no second foot within the pair.',
    'edge':'The adjacent form may share this stroke. Keep the existing guides pending a boundary check.',
    'faint':'The link or separation is too faint for a secure change.',
    'hold':'The proposed reading needs another check against the surrounding strokes.',
}
C='G296'
B='G2'
names={d['code']:d['group'] for d in read('../parallel/groups.tsv')}
def box(m):return [m[k] for k in ('left','top','right','bottom')]
def pair(x,y):return [op(a,b) for op,a,b in zip([min,min,max,max],x,y)]
def split(x,angle,ratio):
    l,t,r,b=x;u=math.cos(math.radians(angle));v=math.sin(math.radians(angle))
    # Approximate registered bounds. Preserve the union of the two rectangles.
    advance=math.hypot((r-l)*u,(b-t)*v)
    def sub(a,z):
        dx=advance*u;dy=advance*v
        return [l+max(0,round(max(dx*a,-dx*(1-z))-1)),t+max(0,round(max(dy*a,-dy*(1-z))-1)),
                r-max(0,round(max(dx*(1-z),-dx*a)-1)),b-max(0,round(max(dy*(1-z),-dy*a)-1))]
    a=sub(0,ratio);b2=sub(ratio,1)
    assert pair(a,b2)==x and all(q[0]<q[2] and q[1]<q[3] for q in (a,b2))
    return [a,b2]
def operation(site,s,r,action,option,rows):
    i=int(s['pos'])
    old=r['book'].split('+');new=r['a_reading'].split('+')
    assert old==s['pattern'].split('+')
    j=next((x for x in range(min(len(old),len(new))) if old[x]!=new[x]),min(len(old),len(new)))
    if action in ('bar','thin'):
        assert old[j:j+2]==[C,C] and new==old[:j]+[B]+old[j+2:],(site,old,new)
        q=rows[i+j:i+j+2];bb=[(B,pair(*map(box,q)))]
    elif action in ('low','free','extra'):
        if action=='extra':j=int(option[1]) if len(option)>1 else len(old)-1
        assert old[j]==(C if action=='extra' else B) and new==old[:j]+[C,C]+old[j+1:],(site,old,new)
        q=[rows[i+j]]
        bb=[(C,b) for b in split(box(q[0]),float(s['angle']),int(option[0] if option else 50)/100)]
    elif action in ('hook','rise','joinedrise'):
        target='G63' if action=='hook' else 'G5'
        assert old[j]==(C if action=='hook' else B) and new==old[:j]+[target]+old[j+1:]
        q=[rows[i+j]]
        bounds=box(q[0])
        if action!='hook':
            assert int(option[0])<bounds[1]
            bounds[1]=int(option[0])
        bb=[(target,bounds)]
    elif action=='foot':
        assert new==['NONE'] and old==[C]
        q=rows[i-1:i+1]
        assert q[0]['code'] in ('G4','G7','G57','G75')
        bb=[(q[0]['code'],pair(*map(box,q)))]
    elif action=='single':
        j=int(option[0]) if option else 0
        assert old[j:j+2]==[C,C] and new==old[:j]+[C]+old[j+2:],site
        q=rows[i+j:i+j+2];bb=[(C,pair(*map(box,q)))]
    elif action=='span':
        assert old[j]==C and new==old[:j]+[B]+old[j+1:]
        q=[rows[i+j]];bb=[(B,box(q[0]))]
    elif action=='one':
        assert old[j]==B and new==old[:j]+[C]+old[j+1:]
        q=[rows[i+j]];bb=[(C,box(q[0]))]
    else:raise ValueError(action)
    return q,bb
def main():
    rows=load()
    sites={d['site']:d for d in read('design/sites.tsv')}
    obs={d['site']:d for d in read('results/observations.tsv')}
    raw=raw_records()
    pages=json.loads(Path('../parallel/book.js').read_text().removeprefix('const book=').rstrip(';\n'))['pages']
    # Protect earlier page-specific annotations, including joined feet.
    busy=set()
    for path in ('114v/decisions.tsv','115r/decisions.tsv','115r/review.tsv'):
        for d in read('../parallel/'+path):
            busy.update([d['ink'],d.get('foot','')])
    for pg in pages:
        for key in ('localGroups','local13','inkVariants','tentative','openReview'):
            busy.update(str(m) for m in pg.get(key,{}))
        for ids in pg.get('shared',[]):busy.update(map(str,ids))
    for name in ['cups.tsv','guided-cups.tsv','review/decisions.tsv','review/joins.tsv']:
        for d in read('../parallel/'+name):
            busy.update(d.get(k,'') for k in ['ink','primary','also'])
    busy.update(['195037019','195037020','195038015','81010021','81010022'])
    prior_checks=set()
    for path in ('../alternation/cups/results/checks.tsv','../alternation/cups/recheck/results/paired.tsv'):
        for d in read(path):prior_checks.update(d['ids'].split())
    done={};changes=[];notes=[];affected=set()
    for path in sorted(Path('editor').glob('*.txt')):
        cases={d['site']:d for d in read(path.with_suffix('.tsv'))}
        remain=set(cases)
        for line in path.read_text().splitlines():
            if not line.strip() or line.startswith('#'):continue
            action,*ids=line.split()
            for item in ids:
                site,*option=item.split('/')
                assert site in remain and site not in done,(site,item)
                remain.remove(site)
                s=sites[site];r=cases[site]
                assert obs[site]==r and r['case']=='inspect'
                scan=int(s['scan'])
                msg=messages[action];outcome='open'
                if action not in ('edge','faint','hold') and prior_checks.intersection(s['ids'].split()):
                    msg='Earlier inspection found a conflicting or uncertain reading. Preserve the earlier guides pending direct comparison.'
                    print('prior',site)
                elif action not in ('edge','faint','hold'):
                    q,bb=operation(site,s,r,action,option,rows)
                    ids=[m['ink'] for m in q]
                    assert not set(ids)&affected
                    originals=[raw[scan,id] for id in ids]
                    conflict=any(m['run']!=s['run'] or m['ink'] in busy or m['tentative'] or
                        orig[9] or orig[2]!=names[m['code']] or orig[5:9]!=box(m) for m,orig in zip(q,originals))
                    if conflict:
                        print('layer',site,ids,action)
                        outcome='overlay'
                        msg+=' An existing edition layer requires separate reconciliation.'
                    else:
                        affected.update(ids)
                        changes.append(dict(scan=scan,ink=ids[0],also=ids[1] if len(ids)>1 else '',
                            prior='|'.join(a[2] for a in originals),parts=json.dumps([[names[c],False,*b] for c,b in bb],separators=(',',':')),note=msg))
                        outcome='revised'
                if site=='11825':
                    msg='Both readers see G5. Its rising hook meets the end of the long stroke descending from the previous row. I cannot assign that ink securely.'
                done[site]=outcome
                notes.append(dict(site=site,scan=scan,ink=s['ink'],ids=s['ids'],prior=s['pattern'],proposal=r['a_reading'],
                    cue=action,outcome=outcome,note=msg))
        assert not remain,(path,sorted(remain,key=int))
    if '--trial' not in sys.argv:
        assert len(obs)==21739 and not any(m['case']=='single' for m in obs.values())
        assert set(done)=={id for id,m in obs.items() if m['case']=='inspect'}
        save('results/verdicts.tsv',sorted(notes,key=lambda r:int(r['site'])))
        save('results/edits.tsv',sorted(changes,key=lambda r:(r['scan'],int(r['ink']))))
    print(len(notes),'reviewed',collections.Counter(done.values()),collections.Counter(r['cue'] for r in notes if r['outcome']=='revised'))
if __name__=='__main__':main()
