from row import boxes,runs
import csv
rows=[
[(331,350,'small low closed oval'),(362,426,'two high shafts joined midway, right cap loops back, low open cup into rising hook'),(430,454,'broken pale eye and diagonal below')],
[(310,363,'high open arch falls back into small cup, angular low enclosure'),(369,388,'raised arch bends back to low foot'),(394,443,'angular bowl linked across rising eye and slanted leg')],
[(529,550,'two stacked enclosures with narrow waist'),(558,578,'low tilted oval'),(589,658,'two high shafts bridged, right arched cap over low angled bowl and crossing eye')],
[(512,561,'low cup with leftward crossing into raised loop then angular bowl'),(565,622,'high right turn back to stem then little eye and crossed longer loop')],
[(733,810,'raised loop crosses lower counter beside angular bowl linked to eye'),(814,856,'stacked loop and eye with long returning tail')],
[(717,793,'stacked return then low angled enclosure with crossing eye'),(800,868,'two low cupped turns spanned by high bent stroke then stacked loops')],
[(950,1023,'stacked loop, low enclosure and rising crossed eye'),(1024,1070,'pair of tall shafts with high right cap, low angular cup'),(1074,1097,'high backward arch curling down to foot')],
[(932,957,'short cross arm and very long falling stroke'),(959,986,'low tilted bowl'),(990,1064,'tall linked pair with right loop over low enclosure and crossed loop')],
[(1152,1213,'stacked loop with right sweeping crossing to eye then thin falling tail')],
[(1143,1159,'small closed oval'),(1168,1199,'raised bend falls beside a low eye with sweeping tail')],
[(1253,1326,'low dark bowl, paired high shafts with arches both sides and eye with long pale tail')],
[(1232,1322,'hairline from near left boundary rises into crossed eye then two open cups and weak trailing loop')],
[(1389,1413,'stacked loops'),(1415,1477,'short low bowl, short leaning stroke then broad raised hook doubles into descending eye')],
[(1385,1408,'raised loop folds back to low cup'),(1412,1463,'low cup to angular bowl with rising eye and crossing slant')],
[(1543,1569,'rising loop over low cup'),(1571,1613,'angled bowl with cross to raised eye'),(1615,1653,'stacked loops returning to eye with long tail')],
[(1526,1653,'long fall from high crossbar over low bowl, paired tall shafts with two caps, short cups and return loop')],
[(1706,1806,'raised reverse arch beside bridged shafts with right cap, low angled bowl rising to crossing eye')],
[(1691,1711,'eye with long leftward descent'),(1715,1754,'two bridged tall shafts right loop and low cup'),(1756,1805,'raised eye folds to low counter, pale cupped stroke into tail')],
[(1868,1988,'small low oval, slanted crossing eye, tall linked shafts with right loop then two cups'),(1994,2019,'terminal eye and returning hairline')],
[(1872,1988,'low oval under high twin arches and long shafts then small bowl, crossing loop and descending eye')]]
with open('lead/series.tsv','w') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n')
 w.writerow('scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status'.split())
 for i,(b,row) in enumerate(zip(boxes,rows)):
  prev=None
  for j,(x,u,obs) in enumerate(row,1):
   gap='' if prev is None else x-prev
   if prev is not None:assert (prev in [v for _,v in runs(b,128)] and x in [a for a,_ in runs(b,128)])
   w.writerow([136,'75v','lead',f'C{i//2+1:02}'+('b' if i%2 else 'a'),j,x+290,b[1]+970,u+290,b[3]+970,obs,[
   'faint last eye may be open, dark ends of hook and cup may coincide','raised arch could continue preceding low line','bridge may be shared or two touching caps','angled form may split at short slant','tail may be separate from upper loop','high bend appears over join, attachment unclear','one-pixel interval unstable as a division','crossbar may continue over bowl','low line could connect all three','high bend may lead directly into eye','two caps could belong to separate uprights','left sweep may meet drawing, last return faint','possible distinct low slash','low angles may be two returns','two thin intervening breaks unstable','far right near drawing, high left arch could span low bowl','initial arch may share upright','upper points near previous row','oval may be separate, projections touch','low bowl and crossed loop nearly touch'][i],gap,'visual, L<128 gaps'])
   prev=u
