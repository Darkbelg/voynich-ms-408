import csv,itertools
# Positions follow the illustration, not shuffled card numbers. 1 present, 0 absent, ? withheld.
A=('1111000000','1111000000','0000000000')
B=('110','100','111')
C=('1???1?111110','101010101000','?0010?101?10')
D=('0'*9,'0'*9,'100000000')
E=('11111?11','1111111?','??11????')
FG=('10','10','11')
panels=[
 ('F above',FG,'00','00'),
 ('F arch allow clipped',FG,'01','00'),
 ('G either',FG,'10','00'),
 ('A nearest centre',A,'?11010010?','?00010000?'),

 ('A lower',A,'1101001000','0001000000'),
 ('A higher',A,'0100000010','0100000010'),
 ('B above',B,'111','100'),
 ('C order',C,'100000101?00','000000001?00'),
 ('C compartments',('1?111110','11111000','?0111?10'),'10011?00','00001?00'),
 ('C whole cards',C,'100000001000','000000001000'),
 ('C inner only',C,'?00000101?0?','?00000001?0?'),
 ('C count narrow gap',C,'100000101100','000000001100'),
 ('C exchange pairs',C,'100001010?00','000000010?00'),
 ('D nearer',D,'010?0000?','00000000?'),
 ('D farther',D,'00010?100','000000000'),
 ('D full projection',D,'010?00000','000000000'),
 ('D admit uncertain within reach',D,'01010000?','00000000?'),
 ('D farther admit uncertain',D,'000101100','000000000'),
 ('E clockwise',E,'?00000?0','000000?0'),
 ('E short leg',E,'?0000010','00000010'),
 ('E short leg next figure',E,'0?000001','0?000001'),
]
def scores():
 for panel,ys,x,p in panels:
  for shape,bits in [('X',x),('P',p)]:
   for label,truth in zip(['reach','face','contact'],ys):
    if shape=='P' and label=='contact': continue
    assert len(truth)==len(bits),(panel,bits,truth)
    keep=[i for i in range(len(bits)) if '?' not in [bits[i],truth[i]]]
    n=len(keep)
    if not n:continue
    a=''.join(bits[i] for i in keep)
    b=''.join(truth[i] for i in keep)
    pos=''.join('1' if i<len(bits)//2 else '0' for i in keep)
    match=lambda z:sum(u==v for u,v in zip(z,b))
    hit=sum(u==v=='1' for u,v in zip(a,b))
    swaps=[sum(b[i]=='1' for i in c) for c in itertools.combinations(range(n),a.count('1'))]
    rolls=[match(a[j:]+a[:j]) for j in range(n)]
    yield [panel,shape,label,bits,truth,' '.join(str(i+1) for i in keep),n,len(bits)-n,a.count('1'),b.count('1'),hit,match(a),match(pos),sum(s>=hit for s in swaps),len(swaps),' '.join(map(str,rolls))]
with open('scores.csv','w') as f:
 w=csv.writer(f)
 w.writerow('row shape outcome predictions observed decided_positions n withheld positive_predictions visible_yes hits correct left_half_correct swaps_as_good assignments cyclic_correct_starting_at_zero'.split())
 w.writerows(scores())
