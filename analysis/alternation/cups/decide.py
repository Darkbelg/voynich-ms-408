"""Record explicit editorial decisions on the concordant challenges to the old guides."""
import json
from context import data,save,Counter,decode

# Each change names its original first ID and the consecutive guides it replaces.
# X intervals are in the source TIFF. Vertical bounds cover the original guide(s).
edits=[]
decisions={}
groups={'o':'Group 296','=':'Bare'}
def record(i,action,note,change=None):
    d=data[i-1]
    ids=d['ids'].split()
    before=d['pattern']
    after=before
    if change:
        first,n,pat,spans=change
        j=ids.index(str(first))
        assert n in (1,2) and len(spans)==len(pat)
        after=before[:j]+pat+before[j+n:]
        assert after==d['choice'] and d['grade']!='unsure' and before!=after,(i,d)
        bounds=[list(map(int,b.split(','))) for b in d['boxes'].split()[j:j+n]]
        t=min(b[1] for b in bounds)
        b=max(b[3] for b in bounds)
        parts=[[groups[c],False,x,t,r,b] for c,(x,r) in zip(pat,spans)]
        edits.append(dict(scan=d['scan'],ink=first,also=ids[j+1] if n==2 else '',
                          prior='|'.join(groups[c] for c in before[j:j+n]),
                          parts=json.dumps(parts,separators=(',',':')),note=note))
    assert i not in decisions
    decisions[i]=dict(issue=i,scan=d['scan'],ink=ids[0],ids=d['ids'],action=action,prior=before,
                      proposed=d['choice'],current=after,reason=note)

def change(i,first,n,pat,spans,note):record(i,'revised',note,(first,n,pat,spans))
def hold(i,note):record(i,'open',note)
def keep(i,note):record(i,'retained',note)
for i in [1,7,8,9,10,15,16,19,22,23,25,26,31,32,33,34,38,39,47,48,52,54]:
    keep(i,'The neighbouring G5 already includes the pair under the raised stroke. The reader counted across that boundary.' if i not in (47,48) else
         'The neighbouring G5 has a raised stroke over a pair. The readers included part of that construction. Keep its boundary for now.')
for i in [12,13,40,50,51]:
    hold(i,'The low return is close to the crossing in G4. Moving the boundary could change the count. Leave both outlines available.')
change(2,195037042,2,'o',[(1677,1700)],'One open cup between the tall foot and the enclosed hollow. The two old guides overlap the same bend.')
change(3,195037053,2,'o',[(2123,2144)],'One open cup. The next low curve closes against the upright of the stacked loops in G64.')
change(4,195038037,1,'oo',[(1797,1821),(1819,1835)],'Two free upper tips and a low contact. The short right foot favours a second G296, though a spur on one broad cup is possible.')
change(5,195038041,2,'o',[(1929,1950)],'One cup before G75. The low curve at the right returns to the descending side of its bowl.')
change(6,195001002,2,'=',[(330,375)],'A continuous upper stroke spans both low returns. Read the joined pair as G2.')
hold(11,'The raised pair overlaps the start of the proposed extra curve. Its extent remains unclear.')
change(14,195005018,1,'=o',[(1045,1085),(1085,1104)],'The bar covers two low returns. A further free cup precedes the falling form.')
hold(17,'I see only two clear curves. The tips nearly touch and the last box overlaps G64. The division needs a closer look.')
hold(18,'The final open curve reaches a falling stroke. The photograph permits either a cup or the beginning of G75.')
change(20,195009033,1,'oo',[(1385,1401),(1399,1417)],'Three low curves before G64. Two distinct upper tips remain within the right part of this stretch.')
hold(21,'A faint extra turn before the short slants may belong to the following form.')
change(24,195014041,1,'oo',[(1688,1710),(1708,1726)],'Two curves touch low down with a light interval between their upper ends. The bowl farther right belongs to G75.')
hold(27,'Two clear bends, but the first tip approaches the second. I cannot place the end of the possible upper stroke confidently.')
change(28,195017041,2,'o',[(1652,1680)],'One free cup follows the two returns under the thin rising stroke. The diagonal leads into the next tall form.')
change(29,195019038,1,'oo',[(1590,1610),(1609,1629)],'Two open cups with separate tips between the tall foot and the closed oval.')
change(30,195021031,1,'oo',[(1405,1429),(1429,1448)],'Two low cups with a light gap between them and no upper link between the two stacks of loops.')
hold(35,'Three bends seem possible. The rightmost starts close to the following bowl and lies outside most of the old guide.')
change(36,195027046,2,'o',[(1830,1852)],'After the joined pair I see one open cup. The following low bend closes into the stacked form.')
change(37,195028022,1,'oo',[(978,996),(995,1012)],'Two small open returns with separate tips before the bowl of G75.')
hold(41,'The low line thickens into a second small shape. Its opening is too indistinct to separate confidently.')
change(42,195032041,1,'oo',[(1681,1700),(1698,1718)],'Three open cups precede G64. The last two have separate upper tips and meet low down.')
change(43,195034050,2,'o',[(1934,1955)],'Only one free cup before the enclosed bowl of the descending form. The other bend belongs to that bowl.')
change(44,195040022,2,'o',[(1187,1210)],'The old guides cover the same open curve. The next enclosed oval is already recorded.')
change(45,195042029,2,'o',[(1286,1306)],'One free cup follows the joined pair. The next low curve closes into G64.')
change(46,195042047,2,'o',[(1921,1944)],'The long low stroke after the pair runs into one open cup before G64. It has no additional upper tip.')
hold(49,'One likely free cup, but the top of the following loop is faint where a second cup would begin.')
hold(53,'The extra bend may be the lead-in to the slants. The upper contact is unclear.')
keep(55,'A light interval separates the last cup from the joined pair. Keep the cup across that interval without inferring a word space.')
hold(56,'A faint horizontal trace between the tips could be a worn bar.')
hold(57,'The pale diagonal over the first two turns might join them. Its left end is indistinct.')
change(58,86010041,1,'=o',[(2316,2366),(2368,2384)],'Two low returns under one bar, then a short separate cup before the stacked loops.')
change(59,116027014,2,'=',[(1548,1595)],'A pale but continuous stroke runs across the first two cups. The third upper tip is free.')
hold(60,'The two upper tips almost meet. A small light interval remains and the bar is uncertain.')
change(61,175005037,2,'o',[(2139,2166)],'The first bend continues the tall shaft into its foot. Only the next bend has a free upper tip before the oval.')
change(62,197046016,1,'oo',[(813,846),(843,866)],'Two separately rising tips with a low contact. I see no spanning upper stroke.')
change(63,198027041,1,'oo',[(2084,2108),(2106,2129)],'The curves meet low down. The first tip ends above a light gap before the second rises to G64.')
change(64,198031007,1,'oo',[(973,1000),(999,1025)],'Two cups with separate upper tips in front of the enclosed hollow. The lower stroke approaches the second cup.')
hold(65,'A faint trace between the tips makes a worn bar hard to exclude.')
assert set(decisions)==set(range(1,66))
save('results/decisions.tsv',[decisions[i] for i in sorted(decisions)])
save('../../parallel/cups.tsv',sorted(edits,key=lambda d:d['ink']))
print(Counter((d['scan'],d['action']) for d in decisions.values()),len(edits))
print(Counter((d['prior'],d['current']) for d in decisions.values() if d['action']=='revised'))
