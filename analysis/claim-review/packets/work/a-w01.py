h=['n']+[f'VQ{i}' for i in list(range(1,19))+list(range(20,26))]+['what']
R='''W006|overlap|open|flame?|swelln3?|stemfoot+feet3|b3+decor|none|none|wall|none|sym|none|straight|none|wider|none|none|absent|closed|wide|nosection|nosection|none|one|tall ornate candlestick holding a burning candle
W047|free|lid|nothing|swell1|stemfoot+feet3|b1+decor|pierced?|none|notshown|none|sym|none|straight?|none|wider|insiderim?|spike?|absent|closed|wide?|nosection|nosection|none|one|lidded striped goblet on three-legged foot
W088|joined|closed|plant|organic|roots?|b0|none|plant|notshown|none|asym|continues+rootlets|bulging|none|nofoot|none|none|absent|runson|notop|nosection|nosection|none|one|bulbous upper part of a creeping root
W002|free|open+lid|nothing|swelln2|h|b1+plain|none|none|notshown|none|sym|none|bulging|none|h|insiderim|knob?|absent|closed?|mid|nosection?|nosection?|none|one|pear-shaped flask with globe stopper in mouth
W043|free|lid|nothing|swell1|stemfoot+feet3|b3+decor|handle2?|none|notshown|body|sym|none|bulging|neck?|equal|overhang|knob|absent|closed|wide|nosection|nosection|none|one|metal-mounted carved nut cup with lid
W084|overlap|open?|nothing|tiers3?|ring|b3+plain|none|plant|level?|none|sym|none|straight|shoulder?|wider|none|none|absent|closed|mid|ownline|high|none|one|stacked cylinders with narrow waist, coloured bands
W125|overlap|h|h|cyl|h|b3+decor|none|none|notshown|none|sym?|none|straight|none|wider?|none|h|absent|h|h|nosection|nosection|none|one|slender column with moulded capital and base
W039|free|open|nothing|tiers2|ring|b3+decor|none|none|level|body|sym|none|straight|shoulder?|wider|none|none|absent|closed|mid?|ownline|mid|opening?|one|two-tier cylindrical container, open, with green contents
W080|free|open?|nothing|tiers2|ring|b1+plain|none|none|level?|none|sym|none|straight|none?|wider|none|none|absent|closed|wide|ownline|mid|none|one|slim two-tier cylinder, blue above red
W121|overlap?|lid|nothing|swell1|stemfoot|b1+plain|none|plant?|notshown|none|sym|none|bulging|none|wider|insiderim|spike?|absent|closed?|mid?|nosection|nosection|none|one|round lidded goblet with pointed finial, jagged foot
W035|overlap|closed?|nothing|swelln2?|h|b0|none|support?|notshown|none|asym?|none|bulging|neck|h|none|spike|absent|closed?|notop|runson|high?|none|one?|spired bulb set in a scaly border
W076|free|lid|nothing|tiers2?|feet3?|b3+decor|none|none|notshown|none|sym|none|straight|none|wider|insiderim|knob|absent|closed|mid?|ownline|high|none?|one|lidded cup on stem above footed drum
W117|free|open|nothing|cyl|ring|b6+decor|none|none|wall|none|sym|none|pinched|shoulder|inside|none|none|absent|closed|wide|ownline?|mid|none|one|blue and white ceramic jar, wide mouth'''
rows=[r.split('|') for r in R.split('\n')]
for r in rows: assert len(r)==len(h),(r[0],len(r))
open('readers/objects/a-w01.tsv','w').write('\n'.join('\t'.join(r) for r in [h]+rows)+'\n')
