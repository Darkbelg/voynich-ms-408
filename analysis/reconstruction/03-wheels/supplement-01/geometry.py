"""Decompose span box unions exactly. Coordinates are half-open throughout."""
from collections import Counter,defaultdict
def rectangles(bounds,items):
    """Output disjoint rectangles with constant set of reader/version flags."""
    left,top,right,bottom=bounds
    enter=defaultdict(list)
    for (x,y,z,w),bit in items:
        x,z=max(x,left),min(z,right)
        y,w=max(y,top),min(w,bottom)
        if x>=z or y>=w:continue
        enter[x].append((y,w,bit,1))
        enter[z].append((y,w,bit,-1))
    live=Counter()
    pending={}
    steps=sorted({*enter,left,right})
    for x,z in zip(steps,steps[1:]):
        for y,w,bit,delta in enter[x]:
            live[y,w,bit]+=delta
            if not live[y,w,bit]:del live[y,w,bit]
        events=defaultdict(list)
        for y,w,bit in live:
            events[y].append((bit,1))
            events[w].append((bit,-1))
        ys=sorted({*events,top,bottom})
        counts=Counter()
        bands=[]
        for y,w in zip(ys,ys[1:]):
            for bit,delta in events[y]:counts[bit]+=delta
            mask=sum(b for b in counts if counts[b])
            if bands and bands[-1][2]==mask:bands[-1]=(bands[-1][0],w,mask)
            else:bands.append((y,w,mask))
        next_pending={}
        for band in bands:next_pending[band]=pending.pop(band,x)
        for (y,w,mask),a in pending.items():yield a,y,x,w,mask
        pending=next_pending
    for (y,w,mask),a in pending.items():yield a,y,right,w,mask
def measures(counts):
    old=sum(area for m,area in counts.items() if m&3)
    onlya=sum(area for m,area in counts.items() if m&12==4)
    onlyb=sum(area for m,area in counts.items() if m&12==8)
    both=sum(area for m,area in counts.items() if m&12==12)
    fresh=counts[4]+counts[8]+counts[12]
    outside=counts[0]
    assert sum(counts.values())==old+fresh+outside
    return [old,onlya,onlyb,both,onlya+onlyb+both-fresh,fresh,counts[12],outside]
