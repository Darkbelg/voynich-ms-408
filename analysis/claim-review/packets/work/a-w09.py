import os
H=['n']+[f'VQ{i}' for i in list(range(1,19))+list(range(20,26))]+['what']
R='''W079 overlap lid nothing swell1 stemfoot? b3+decor none none? notshown none sym none bulging none? equal none? spike absent closed notop ownline mid none one?|ribbed bulb with spire on wide pedestal
W120 free open+lid nothing swelln3 ring+stemfoot b1+decor none none wall none sym none straight? none inside insiderim? spike absent closed wide? ownline high opening? one|footed cup with tall pointed insert, dotted oval
W034 free lid nothing cyl none b1+plain none none notshown none sym none straight none nofoot overhang? knob absent closed notop nosection nosection none one|round-bottomed cylindrical case with domed knobbed cap
W075 free lid? nothing swelln3? feet3 b6+decor none none notshown none sym none bulging? none wider none spike absent closed mid? nosection nosection none one|carved gilt candlestick with pricket, paw feet
W116 free lid nothing swell1 feet3+stemfoot b6+decor none none notshown none sym none straight none equal overhang knob absent closed notop nosection nosection none one|jewelled crystal goblet with cover
W030 free closed? nothing swelln4 line b6+plain none none notshown none sym none bulging? none equal none none absent closed mid ownline low none one|carved wooden baluster or post
W071 free lid nothing swell1 stemfoot b3+plain none none notshown none sym none straight none equal overhang cross present closed notop ownline? mid? battlement+roof one|metal turret-shaped covered box on stem, cross
W112 free open? nothing tiers2? ring b3+plain+decor none none wall? body sym none straight none wider none none absent closed wide ownline mid opening? one|tall red tower-like cylinder with ringed bands
W026 joined open? plant organic roots b0 none plant notshown? none asym continues+rootlets+cutface straight? none nofoot none none absent runson wide? nosection nosection none one|flat-topped root crown with two leaf stalks
W067 free lid nothing swelln2 stemfoot+feet5 b6?+decor none none notshown none sym none bulging none equal none? spike absent closed notop ownline high none one|two banded bulbs on stem with toothed foot
W108 free open nothing swelln2? line? b0 pierced? none wall none sym none pinched neck nofoot none none absent closed third ownline low opening? one|waisted flask with short neck, oval below
W022 free lid? flame? swelln5? feet4 b6+decor handle2+cords none notshown body sym none bulging none wider none figure absent closed notop? ownline? low? none one|ornamental candelabrum of stacked vessels and creatures
W063 free lid nothing swelln3? stemfoot b3+decor none none notshown none sym none bulging none inside overhang? none absent closed mid ownline? mid none one|lobed double cup, upper mirrors lower'''
with open('readers/objects/a-w09.tsv','w') as f:
    f.write('\t'.join(H)+'\n')
    for l in R.split('\n'):
        a,w=l.split('|'); c=a.split()+[w]; assert len(c)==len(H),(c[0],len(c)); assert len(w.split())<=8,w
        f.write('\t'.join(c)+'\n')
