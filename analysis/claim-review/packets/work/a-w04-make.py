R='''W081 free open nothing cyl ring? b3+plain+decor handle2 none wall none sym none straight shoulder inside none none absent closed wide ownline? low none one|glazed two-handled jar painted with a portrait
W122 overlap lid? nothing cyl line? b1+plain none support? notshown none sym none straight none nofoot u none absent closed notop? nosection nosection none one|crosshatched round-bottomed container on a shelf
W036 overlap lid nothing cyl line b1+plain none none notshown none sym none straight none nofoot u knob absent closed notop? nosection nosection none one|cylindrical box with knobbed lid and shield
W077 free lid nothing cyl line b1+decor none none notshown body? sym none pinched none wider overhang none absent closed wide nosection nosection none one|painted lidded cylindrical jar with checked shield
W118 joined open? plant organic roots b0 none? plant notshown none asym continues+rootlets? bulging? none nofoot none none absent runson notop? nosection nosection none one|thick bent root with stalks in sockets
W032 free lid nothing cyl? ring+feet2 b3+decor pierced? none notshown none sym none straight none equal? overhang figure absent closed notop? nosection nosection none one|gilt lobed covered beaker on figure feet
W073 overlap open nothing swelln2? stemfoot+roots? b6+plain+decor none plant level? body? sym none? straight shoulder? equal? none none absent under? wide ownline mid none one|tall turned stand of drums, splayed strands below
W114 overlap open? nothing tiers3? ring? b3+plain+decor none plant level? none sym none straight none equal none none absent closed wide ownline mid none one|banded cylindrical container in three coloured sections
W028 free open? flame swelln3? feet2 b3?+plain cords none notshown body sym none bulging neck? inside? none none absent closed third? ownline? mid? none one|ornamental candelabrum with flames, masks and scrolls
W069 free open? other? swelln3? feet2+stemfoot b6+plain pierced none notshown none sym none straight? none wider none spike absent closed wide nosection nosection battlement one|brass pricket candlestick with crenellated tray, animal feet
W110 free open? nothing cyl? ring b3+plain+decor none none level? none sym none straight none wider none none absent closed wide ownline? mid none one|tall cylindrical container, blue above red
W024 joined open? other? swell1 none b1?+decor none plant things? none asym continues bulging none nofoot none none absent runson mid ownline high? none alike|two flower heads in green cups on stalks
W065 free lid? nothing tiers2 feet3 b3+decor none none notshown? none sym none straight none wider insiderim? knob absent closed mid ownline mid none one|two-tiered round box with knob, leafy feet'''
h=['n']+[f'VQ{i}' for i in list(range(1,19))+list(range(20,26))]+['what']
o=['\t'.join(h)]
for l in R.split('\n'):
    a,w=l.split('|'); r=a.split()+[w]; assert len(r)==len(h),(r[0],len(r)); o.append('\t'.join(r))
open('readers/objects/a-w04.tsv','w').write('\n'.join(o)+'\n')
