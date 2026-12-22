"""Generate the location register and coverage from visual notes. No automatic sign recognition."""
from detail import *
from collections import Counter
uncertain={
'12b':'Rounded left lobe, possibly a different hanging shape. Foot meets low bar a row down.',
'21a':'Cross, no secure oblique side on left. Ring to right then small open curve and crossing.',
'22a':'Pale left edge over irregular surface. Leg in two visible sections.',
'32a':'Rounded rather than clearly pointed left lobe.',
'35a':'Long left flick and thick central point, weak triangle. Fleck above separate ring.',
'42a':'Oblique return on a curved band. Fine rule and long tail near star make orientation of head uncertain.',
'44a':'Very short lower tip under a broad filled triangle. Pale small bends to right at fold.',
'45a':'Lower shaft extremely faint. Faint line from left may be unrelated.'
}
# Immediate shape only. A compact, low closed contour needs a visible interior.
other={'10a':'Open low turn leading towards paired posts. Fine oblique from row above.',
       '34b':'Short notch, then a high stepped post and low bar. Oblique overhang. No low ring before crossing.'}
doubt={'12a':'Very narrow opening at top of curled neighbour.',
       '25b':'Irregular bottom, perhaps paired small strokes instead of closed contour.',
       '32b':'Top of neighbour interrupted or faint.',
       '33a':'Dark filled lozenge. Cannot confirm a hole.',
       '53b':'Narrow but visible opening above low curve, almost closed.'}
pairYes='1 18 26 35 59'.split()
pairMaybe={'3':'Very pale bar and turn over posts.','12':'Angular curled bowl with small gap below.',
'22':'Small loop in mottled area.','29':'Light seam at upper left of bowl and another pair directly below.',
'43':'Post and foot partly lost in fold.','46':'Pale low turn under bar.','41':'Sloped foot rising to low curl before oval, difficult to separate.'}
gap={'4a':'Distinct interval, about 9 PNG pixels from spur to oval. Cup before paired stems.',
     '5a':'Short interruption of about 3–4 px. Filled point. Stem fades below.',
     '12b':'Clear interval roughly 4–6 px after short stub.',
     '35a':'Visible interval roughly 9–10 px, raised fleck above.',
     '38a':'Pale stub, then about 5–7 px before oval. Short shaft.'}
unclear='3a 8a 11a 12a 13a 15a 16a 21a 21b 22a 24a 24c 25a 25b 27b 29a 32b 37a 40a 40b 45a 48a 51b 58a 59b 60b 62a'.split()
detailNotes={'1a':'Green wash. Low angular form follows ring.','2a':'Low turn between ring and posts.',
'3a':'Shaft runs down toward hooked form one row below.','7a':'Foot meets separate round on row below.',
'7b':'Fine bar. Crossed return next, below is another crossing.','8a':'Thin bar and rising hook beyond.',
'9a':'Short strokes and return beyond paired posts.','14a':'Small open curves then pinched loop, no immediate posts.',
'16a':'One tall stepped shaft overhanging left.','19a':'Low turn before pair. Tail below appears to reach ring.',
'20a':'Short leg. Ring before posts.','23b':'Descender from row above near posts.',
'25c':'Near right boundary. Pinched double loop next, checked in margin.',
'27a':'Low open turn before posts, compare second example on same row.',
'28a':'Foot appears to meet pinched loop of lower row.',
'29a':'Aligned upper and lower pairs beyond ring.',
'36a':'Leg runs into rim, uncertain endpoint.',
'37a':'Thin possible thread. Tall step beyond.','39a':'Clear continuous line above next paired tips.',
'40a':'Over green.','40b':'Thin pale trace to ring, possible break rather than assured separation.',
'41b':'Black fleck on tall pair beyond.','41c':'Leg meets outline of head below.',
'46a':'Low turn between ring and pale posts near leaf.',
'47a':'Long leg intersects upper part of lower pair.',
'51b':'Pale thread. Intersects vertical from above and dark patch below.',
'52a':'Tail from above reaches high loop to right.',
'55b':'Crossing after posts near leg of upper row.','56a':'Crossed bend beyond ring and slants, no immediate pair.',
'56b':'Foot down to bar of next row.','59a':'Vertical below and second low round near posts on lower row.',
'59b':'Lower high loop nearly meets shaft.','60c':'Descending stem appears to touch top of pair below.',
'61c':'Thin loop below ring.','63c':'Lower tips approach shaft at boundary.'}
def record(id,n,x,y):
    r=rows[id]
    X=x+int(r['crop_x0'])
    Y=y+int(r['crop_y0'])
    assert int(r['x0'])<=X<int(r['x1']) and int(r['y0'])<=Y<int(r['y1']),n
    if n.endswith('p'):
        k=n[:-1]
        typ='paired comparison'
        out='ring' if k in pairYes else '?' if k in pairMaybe else 'other'
        seam='-'
        note=pairMaybe.get(k,'')
    else:
        typ='uncertain anchor' if n in uncertain else 'pointed drop'
        out='other' if n in other else '?' if n in doubt else 'ring'
        seam='-' if out=='other' else 'gap' if n in gap else '?' if n in unclear else 'apparent contact'
        note=' '.join(d[n] for d in (uncertain,other,doubt,gap,detailNotes) if n in d)
    return [id,n,'lead',X,Y,X-50,Y-58,X+144,Y+58,typ,out,seam,note]
if __name__=='__main__':
    data=[record(*v) for v in items()]
    with open('locations.csv','w') as f:
        w=csv.writer(f)
        w.writerow(['id','tile','reader','focus_x','focus_y','x0','y0','x1','y1','anchor','immediate_right','seam','note'])
        w.writerows(data)
    for k in ('pointed drop','uncertain anchor','paired comparison'):
        print(k,Counter(a[10] for a in data if a[9]==k),Counter(a[11] for a in data if a[9]==k and a[10]=='ring'))
    with open('coverage.csv','w') as f:
        w=csv.writer(f)
        w.writerow('id folio x0 y0 x1 y1 readers clear_drop ring other unresolved uncertain_anchor comparisons'.split())
        for id,r in rows.items():
            ds=[a for a in data if a[0]==id]
            c=Counter(a[10] for a in ds if a[9]=='pointed drop')
            w.writerow([id,r['folio_or_panel'],*[r[k] for k in ('x0','y0','x1','y1')],id[0]+'F + '+id[0]+'R + lead',sum(c.values()),c['ring'],c['other'],c['?'],sum(a[9]=='uncertain anchor' for a in ds),sum(a[9]=='paired comparison' for a in ds)])
    print(len(data))
