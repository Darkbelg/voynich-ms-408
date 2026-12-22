"""Generate offline evidence cards. No changes to the transcription."""
from challenge import *
import json
from make_queue import edition
from urllib.parse import quote

def photo(run,where,context=None,span=800):
    return (run,where,context,span)

sets={}
sets['arches']=[
 photo(15010401,'Under the red stripe',(2100,353),1080),
 photo(15011101,'Between nested arches',(1590,2860),1070),
 photo(13304901,'By a figure and stars',(1014,2434),910),
 photo(15808601,'At the scalloped border of ring 4',(1660,3125),1040),
 photo(15808101,'In the surrounding band',(2678,3890),1000),
 photo(15010701,'A different ending over the arch',(1590,2800),905),
 photo(15011201,'Under the smaller arch',(1550,2985),825)]
sets['taper']=[
 photo(17600101,'Between the jar and a toothed root',(708,402),1100),
 photo(17601205,'In the line just left of the hole',(1585,765),900),
 photo(16203501,'Between a finial and green leaves',(5570,1290),1060),
 photo(16220401,'Beneath a green fan, next to a bent root',(4160,451),1150),
 photo(15010901,'On a scalloped outlet',(2460,2790),965),
 photo(17511401,'Between two different roots',(2050,510),965),
 photo(17910201,'Obscured beginning above the toothed root',(1175,501),1530),
 photo(17910202,'Three marks after a doubtful space',(1175,501),1530),
 photo(17910401,'A shorter sequence to the lower left',(1040,747),920),
 photo(17910501,'The closest recorded line to the root neck',(1245,723),920)]
sets['flow']=[
 photo(14101001,'Beside a cylindrical join',(1950,840),1000),
 photo(14910601,'Beside a vertical stream',(1480,2700),970),
 photo(15110701,'Left of an outlet',(880,2740),950),
 photo(15410201,'By the inlet to the lower pool',(2310,1880),1070),
 photo(15410701,'By the lower edge of the same pool',(2280,2400),1100),
 photo(11400101,'A complete run outside a wheel',(908,720),1050),
 photo(14002101,'At the beginning of a text line'),
 photo(4600101,'Inside the opening line of a plant page')]
sets['star']=[
 photo(12302201,'Next to a single gold star',(2190,1510),780),
 photo(12302701,'Beside another star on the same leaf',(380,1885),725),
 photo(13900501,'Between two outlets under a beam',(1500,355),870),
 photo(12902801,'Beside a star held by a figure',(1130,1220),855),
 photo(12900202,'A comparison from a band on the same page',None,930),
 photo(14910301,'A figure by the green pool',(530,2710),860)]
sets['plant']=[]
sets['vessel']=[
 photo(17510101,'On the top of a container',(400,413),770),
 photo(17610101,'On the broad red band',(460,726),820),
 photo(16210401,'By a different kind of root',None,1100),
 photo(14510901,'Near an individual figure'),
 photo(14910301,'Near another figure'),
 photo(15410101,'At the side of a channel',(2380,1840),900)]
for r in read(RES/'decisions.tsv'):
    if r['target']=='red' and r['observed']=='1':
        n=int(r['scan'])
        a,b=flora([n])[n]
        xy=[round((int(a[k])+int(b[k]))/2) for k in ('x','y')]
        label=('Reserved' if r['stage']=='test' else 'Development')+(' · red or pink' if r['positive']=='1' else ' · no red or pink')
        sets['plant'].append(photo(int(r['runs'].split()[0]),label,xy,1010))
sets['plant'].sort(key=lambda x:'Reserved' not in x[1])
notes={int(row['run']):row for row in read(RES/'openings.tsv')}
sets['opening']=[photo(r,'Starts with ★ ✦ ◈' if row['role']=='case' else 'Comparison on the same scan',None,1040)
                 for r,row in notes.items()]

def make():
    pages=edition()['pages']
    loc={int(r['word']):int(r['scan']) for r in read(WORDS)}
    scans=sorted({loc[i] for rows in sets.values() for i,*_ in rows})
    book=corpus(scans)
    cards={}
    refs=[]
    heads={int(r['run']):r for r in read(RES/'heads.tsv') if r['role']=='target'}
    for k,items in sets.items():
        cards[k]=[]
        for r,label,xy,span in items:
            n=loc[r]
            w=book[n][r]
            p=pages[n-1]
            first=next(row for row in page_rows(n) if row[0]==int(w.items[0][2]))
            angle=p.get('stripAngles',{}).get(str(r),first[4])
            focus=[w.x,w.y]
            card=dict(n=n,folio=INDEX[n]['yale_label'],label=label,xy=xy or focus,span=span,
                      r=r,center=focus,angle=angle,width=p['width'],height=p['height'],
                      source=p['source'],yale=p['yale'],head=heads.get(r),
                      signs=[[m[2],m[5],m[4] or m[3],list(map(int,m[7:11])),int(m[6])] for m in w.items],
                      gaps=[w.before,w.after])
            cards[k].append(card)
            if k=='opening':
                card['reports']=[notes[r]['note_a'],notes[r]['note_b']]
            refs.append(dict(topic=k,caption=label,angle=angle,**w.details(),boxes=' '.join(','.join(m[7:11]) for m in w.items)))
    save(RES/'views.tsv',refs)
    (ROOT/'cards.js').write_text('const cards='+json.dumps(cards,ensure_ascii=False,separators=(',',':'))+';\n')
    print(len(refs),len(scans))
if __name__=='__main__':make()
