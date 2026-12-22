"""Publish the comparison and the independent notes. Python 3 and markdown-it-py."""
from pathlib import Path
from html import escape as e
import csv
from markdown_it import MarkdownIt
D=Path(__file__).resolve().parent
S=D.parent/'manuscript-shelf'
def read(p,sep='\t'):
 with open(p,encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter=sep))
books={x['id']:x for x in read(D/'inputs/catalogue.tsv') if x['added']=='2026-12-22'}
views={(x['id'],int(x['view'])):x for x in read(D/'inputs/views.tsv') if x['id'] in books}
yale={int(x['order']):x for x in read(D.parents[1]/'index.csv',',')}
md=MarkdownIt('commonmark',{'html':False}).enable('table')
def link(target,txt):
 return f'<a href="{e(str(target),quote=True)}">{e(str(txt))}</a>'
def links(*a):
 return '<div class="links">'+''.join(link(x,y) for x,y in a)+'</div>'
def refs(*items):
 out=[]
 for x in items:
  if isinstance(x,int):
   y=yale[x];name=f'Yale {x} · {y["yale_label"]}';local='../../'+y['file'];remote=y['yale_original_url']
  else:
   key,n=x;v=views[x];name=v['shelfmark']+' · '+str(n);local='../manuscript-shelf/'+v['original'];remote=v['source_url']
  out.append('<span>'+link(local,name)+' · '+link(remote,'source')+'</span>')
 return '<div class="refs">'+''.join(out)+'</div>'
def fig(path,caption):
 return f'<figure><a href="{path}"><img loading="lazy" src="{path}" alt="{e(caption)}"></a><figcaption>{e(caption)}</figcaption></figure>'
def details(title,body):
 return '<details><summary>'+e(title)+'</summary>'+body+'</details>'
def page(title,body,sub=False):
 base='../' if sub else ''
 return f'''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)} · Voynich MS 408</title><link rel="stylesheet" href="{base}../font/forms.css"><link rel="stylesheet" href="{base}style.css">
<body id="top"><nav>{link(base+'index.html','MS 408 · Comparison')}{link(base+'index.html#roots','Plants')}{link(base+'index.html#starts','Openings')}{link(base+'index.html#sky','Zodiac')}{link(base+'index.html#medicine','Medicine')}{link(base+'index.html#books','13 manuscripts')}{link(base+'sources.html','Source finder')}</nav>
<main>{body}</main><footer>{link('#top','Back to top')} · {link(base+'../manuscript-shelf/additions.html','Browse the additions')} · {link(base+'../parallel/index.html','Visual book')} · {link(base+'README.md','Methods and checks')}</footer></body></html>'''
def reports(*a):
 return links(*[('readers/'+k+'.html',titles[k]) for k in a])
titles={}
for p in sorted((D/'readers').glob('*.md')):
 text=p.read_text();title=text.splitlines()[0].lstrip('# ').replace('*','');titles[p.stem]=title
 body=md.render(text).replace('<table>','<div class="scroll"><table>').replace('</table>','</table></div>')
 p.with_suffix('.html').write_text(page(title,'<article>'+body+'</article>'+links((p.name,'Original notes'),('../sources.html','Find offline copies and original URLs')),True))
ms='mejce2xx';be='g3zxd4t8';a='hyv25euh';b='f63maau8';c='njuvenqj'
catalog={
 ms:(106,179,'Paired plants and a marginal name','rank roots names flora'),
 be:(12,7,'Headache under two different plants','betony names opening'),
 'ljs198':(37,175,'Chamomile listed under waters and flowers','indexing'),
 'cpp_10a_189':(168,175,'Figs, grapes and mulberries in a numbered list','indexing'),
 'ljs500':(43,183,'Ear pain under numbers 39 and 42','recipes indexing'),
 'cpp_10a_215':(64,199,'Ointment names repeated after a heading','recipes'),
 'ljs468':(25,190,'One prescription sign followed by four “also” clauses','recipes'),
 'ljs226':(9,121,'Planetary rulers and offset month divisions','wheel zodiac'),
 'ljs490':(169,123,'New and full moons in dated tables','tables'),
 'ljs57':(135,130,'Gemini, points on the bodies and coordinate rows','tables'),
 a:(267,146,'A covered pot and a route for vapour','women forecast'),
 b:(282,146,'A parallel account of the same procedure','women'),
 c:(187,129,'Two questions answered by dividing by nine','forecast')}
assert set(catalog)==set(books)
def bookrow(k):
 n,s,t,notes=catalog[k];v=views[k,n];z=books[k]
 return f"""<tr><td><strong>{e(z['shelfmark'])}</strong><br><small>{e(z['origin'])}</small></td>
 <td>{link('../manuscript-shelf/books/'+k+'.html#'+str(n)+'/'+str(s),t)}<br><small>View {n} of {z['views']} · Yale {s} · {link('../manuscript-shelf/'+v['original'],'offline')} · {link(v['source_url'],'source')}</small></td>
 <td><small>{' · '.join(link('readers/'+x+'.html',x) for x in notes.split())}</small></td></tr>"""
def sec(anchor,number,title):
 return f'</section><section id="{anchor}"><div class="eyebrow">{number}</div><h2>{title}</h2>'
def write(html):
 (D/'index.html').write_text(page('What can we read from the new manuscripts?',html))
def finder():
 data=['<header><h1>Find a source image</h1><p>Choose a manuscript and enter a view or Yale scan number. Folio labels follow each library’s catalogue. PDF numbers count from the start of the file.</p></header>']
 data.append('<label>Manuscript <select id="book"><option value="">All books</option><option value="y">Yale MS 408</option>'+''.join(f'<option value="{k}">{e(z["shelfmark"])}</option>' for k,z in books.items())+'</select></label> <label>Number <input id="number" inputmode="numeric" size="6"></label> <small id="count"></small><div id="list">')
 for (k,n),v in views.items():
  data.append(f'<div data-b="{k}" data-n="{n}">{e(v["shelfmark"])} · {n} · {e(v["label"])}<br>'+link('../manuscript-shelf/books/'+k+'.html#'+str(n),'viewer')+' · '+link('../manuscript-shelf/'+v['image'],'picture')+' · '+link('../manuscript-shelf/'+v['original'],'offline original')+' · '+link(v['source_url'],'online')+'</div>')
 for n,x in yale.items():
  data.append(f'<div data-b="y" data-n="{n}">Yale {n} · {e(x["yale_label"])}<br>'+link('../parallel/index.html#'+str(n),'book')+' · '+link('../../'+x['file'],'offline TIFF')+' · '+link(x['yale_original_url'],'online')+'</div>')
 data.append('''</div><script>
 const book=document.querySelector('#book'),num=document.querySelector('#number'),items=document.querySelectorAll('#list div')
 function show(){let count=0
 for(const x of items){x.hidden=!!((book.value && x.dataset.b!==book.value)||(num.value && +x.dataset.n!==+num.value))
 if(!x.hidden)count++}document.querySelector('#count').textContent=count+' views'}
 book.onchange=num.oninput=show
 show()</script>''')
 (D/'sources.html').write_text(page('Source finder',''.join(data)))
finder()
html=f'''<header><div class="eyebrow">Beinecke MS 408 &nbsp; / &nbsp; 22 December 2026</div>
<h1>What repeats between the roots and the stars?</h1>
<p>Thirteen manuscripts give us a better way to test an ingredient name. One short piece of writing can stand on its own or follow a tall opening. Its meaning is still open.</p></header>
<section id="reading"><div class="eyebrow">01 &nbsp; / &nbsp; Where to divide the writing</div>
<h2>Start with the five low forms between two roots</h2>
{fig('root-label.jpg','Yale f89r2, ink 162310001–005. Look below the green lobed shape, between the pale root and the three orange branches. Either neighbouring plant could be relevant.')}
{refs(162)}
<p>Read from the left. Two feet share a bar, then there is one more cup, a small ring, two lobes pinched together and a descending curl. The bar is faint. This sequence already figured in the project’s <a href="../readings-g7/index.html">ingredient test</a>. English ointment recipes suggest checking what happens when the same writing moves away from the head of an entry.</p>
<p>In 10a 215 a name set off as a heading recurs after “To make”. In LJS 500 a complaint can recur under different numbers. A repeated heading can name a preparation, a complaint or a material. We need to see which surrounding words stay with it.</p>
{refs(('cpp_10a_215',64),('cpp_10a_215',65),('ljs500',43))}
{fig('context.jpg','Yale f113r. Follow the red-centred star on line 10 and the pale one below on line 13. On line 10 the five low forms start immediately below the wide return. On 13 look past the first gap.')}
{refs(199)}
<p>The two lines share nine assigned positions. In line 10 the five low forms follow the first tall shaft inside one indexed run (199010002–006). On line 13 they occupy the next run in full (199013007–011). A fresh upright with a horizontal stroke begins after a gap in both. The following two-stemmed forms agree at first, then the endings diverge.</p>
<p class="call"><strong>My reading decision</strong> is to test the five as a unit after the tall opening, and let the next group vary. Keep the tall sign in the text. The five may still divide internally. I would reject a translation that requires all nine to be a single herb name.</p>'''
html+=details('Check all ten copies of the nine positions',fig('nine.jpg','Read across each pair of photographs. Near the middle of every example the descending curl precedes a space and a new upright. The final row starts with f113r line 13. The short ink numbers on the right belong to scan 203.')+refs(113,120,162,192,195,199,203)+'''
<p>Seven of ten gaps are rated clear, three possible. The bounding rectangles leave 20–39 pixels after position five. This is the only internal run boundary in each copy. The <a href="../cup-audit/findings.html">earlier cup audit</a> already showed that scan 162 line 7 and f113r line 10 continue together to twelve positions. The other eight copies here need agree only through nine.</p>
<p>The gap alone proves little about meaning. In 3,270 comparable nine-position windows with those same two forms at the join, the register separates 3,264. There are 34 with the same left five and 1,030 with the same right four. Recombining left and right sides within each scan gives about 13 expected encounters, versus 10 observed. This is a descriptive check after selecting the overlap. In body lines the left five occur 109 times, 69 as a complete indexed run. The right four occur 1,539 times, never as a complete indexed run. The nine often join the end of one unit to the start of another.</p>'''+links(('nine.tsv','Locations and gaps'),('junction.tsv','Counts by scan'),('five.tsv','All five-position hits'),('longer.py','Recount')))
html+=f'''<h3>The strongest objection to a plant name</h3>
{fig('other-labels.jpg','Upper left and right, f68r. Lower left, f72v. Lower right, the root label. In the first three, compare the writing after the tall part.')}
{refs(123,131,162)}
<p>Three seven-position labels have the same last five assignments. In the upper right a single shaft returns across itself. In the lower left two stems rise and a fine stroke towards the star crosses the extra cup. Those two are persuasive. In the upper left a reader saw the barred feet running straight into the ring. I cannot securely separate the extra cup in 123015004. Keep that example doubtful.</p>
<p>This could be a shared ending or a frequently reused expression. A plant associated with a star is also possible, but that needs an independently recoverable correspondence. The first test for a specific name would be the same complete label on another drawing with the same root and foliage, accompanied by the same use. The labels here do not supply that link.</p>
{reports('skycheck','recipes')}
{sec('roots','02 &nbsp; / &nbsp; What the drawings identify','Two neighbouring plants recur in the same order')}
{fig('readers/roots/pair.jpg','Left, Wellcome MS.574 f49v. Right, Yale f101v. Look first at the toothed fans, then the downward crescents. The Wellcome name lunaria is below the smaller plant.')}
{refs((ms,106),179,(ms,107))}
<p>Two readers independently selected this pair. One recorded the ranking before checking the names. The left plants both have stalked, roughly five-lobed toothed leaves. The right plants have successive levels of curved green blades with the tips turned down. <em>Lunaria</em> is legible under the Wellcome plant at x1205–1385, y1770–1840. I would add it to the names to test for F174 on f101v. This is a historical name, with the species open.</p>
<p>Both roots disagree. Dark paired swellings become a horizontal ringed stock on the left. On the right Wellcome has fine roots and a separate spike alongside the tiers. Yale shows an orange swelling and one stalk continuing above the tiers to a round head. The third Yale drawing has seven cones. The next Wellcome picture has paired oval leaves and pink flowers. A copied sequence would have been stronger evidence.</p>
{fig('labels.jpg','F101v at left, f94r at right. The green pigment blocks part of the second short inscription. Compare its visible right end with the middle row on the right, where a clear gap intervenes.')}
{refs(179,169)}
<p>Neither nearby caption belongs securely to F174. The <a href="../../PLANTS.md">existing plant list</a> already proposes <em>lunaria</em> on f94r, with several curved axes and a spray of six dark balls. The seven positions left of the f101v head (179101001–007) do not recur anywhere in the 119 single-plant scans. On the right I left 179102001–003 unresolved. The remaining three occur on f94r at 169006025–027 across a 35-pixel gap, and 118 times in all on 64 scans. That hit gives no useful confirmation.</p>
{links(('label-search.tsv','All 118 locations'),('../shelf-study/labels.tsv','Earlier location proposals'),('../dictionary/10-review/visual/symbols/current/held.tsv','Unresolved ink'),('../manuscript-shelf/books/mejce2xx.html#106/179','Open both pages'))}'''
html+=details('A stronger identification of a part on f102v, and a rival for f41v',fig('readers/roots/fan.jpg','Compare the elongated swellings spreading from one crown, with narrow threads continuing below.')+refs((ms,100),182,(ms,76),82,117)+'''
<p>I would call F238 on f102v a cluster of tuberous roots. About eight swellings widen before fine threads continue. The asphodel illustration labelled approximately <em>aspodilos</em> supports this existing interpretation of the part. Its many smooth blades do not match the two toothed combs at Yale. I would keep the species open.</p>
<p>A third reader preferred <em>napellus</em> as a lead for f41v. The paired swellings and toothed leaves are suggestive. The four pink hoods in MS.574 view 76 disagree with the many small radiating heads. F65r is a close rival for the roots and leaves. The name on view 106 at left is only securely legible at its end, <em>…pelus</em>.</p>''')
html+=f'''<h3>Why the nearest paragraph can mislead</h3>
<p>MS.574 f50v has peony below a paragraph still about dittany. In MS.575 the dittany passage also mentions poison and an arrow leaving a wound. Two other entries intervene before peony. The shared sequence of details helps more than distance from the illustration. These related copies also differ about including a pregnancy passage.</p>
{refs((ms,107),(ms,108),(be,68),(be,69))}
{reports('rank','roots','flora','names')}
{sec('starts','03 &nbsp; / &nbsp; Plant pages','Four possible openings on f3r')}
{fig('readers/opening/openings.jpg','A–D show the proposed starts on f3r, followed by other rows and two starts on f4r. The upper-left coordinates appear above each crop.')}
{refs(7,9,43)}
<p>Two readers picked the same four starts. A and C have two full shafts, with a weak raised mark over the next bar. B and D have a single shaft with a return and a bare bar. Each shows one extra cup beyond the two feet under the bar, then a ring. The ring in C is open at the top. Later strokes vary. The last two breaks are less secure because the conspicuous tall writing helped us select them.</p>
<p>Only f3r has four copies of the same three-position pattern after these tall starts in the 119-scan sample. But the pattern is also the most frequent of its kind. Pool the marked and bare bars and it occurs in 24 of 296 eligible starts, with 20 on 19 other scans. All four combinations of shaft and bar occur elsewhere. On f22r, the other proposed vervain drawing, none of the four eligible starts uses this pattern.</p>
<p>The recurrence helps compare the four passages. It cannot pick out vervain. The low sequence also follows low initials within the page. A reading as four remedies is still tied with repeated phrasing or a local writing habit.</p>
{details('Compare the same complaint under two different herbs',fig('headache.jpg','MS.575. Ad capitis dolorem means “for headache”. Betony above, plantain root hung round the neck below.')+refs((be,12),(be,20),(ms,14))+'<p>On f2r five red headings introduce different uses of betony. The headache heading returns under plantain on f6r. The useful prediction is a crossing pattern. One expression should follow the complaint across plants, another should follow the plant across complaints. A single repeated opening cannot choose between them.</p>')}
{links(('herb-starts.tsv','All 296 starts'),('readers/betony/motif.jpg','Local repetitions'),('readers/betony/matches.tsv','Local boxes'))}
{reports('opening','betony')}
{sec('entries','04 &nbsp; / &nbsp; The starred pages','Do the entries begin alike?')}
<p>In LJS 500 entries 39–42 all begin <em>Ad</em> (“for”). LJS 468 places four <em>Item</em> (“also”) starts after one prescription sign. In MS.575 successive betony remedies repeat the plant. These patterns give us different reasons to expect clustering at the beginnings of consecutive entries.</p>
{refs(('ljs500',43),('ljs468',25),(be,12))}
<p>I compared 302 noninitial lines aligned with stars on 23 late pages. I shuffled their order 9,999 times within each page and repeated the test separately on 749 unstarred lines. Below, positions refer to the current visual book with G13 expanded and assigned variants retained.</p>
<div class="scroll"><table><thead><tr><th>Shared positions on starred lines</th><th>Pairs</th><th>Shuffled mean count</th><th>Tail fraction</th></tr></thead><tbody>
<tr><td>First position</td><td>60 / 276</td><td>59.4</td><td>0.495</td></tr>
<tr><td>First five</td><td>3 / 268</td><td>2.2</td><td>0.375</td></tr>
<tr><td>Five after the first</td><td>1 / 268</td><td>1.7</td><td>0.853</td></tr>
<tr><td>Five anywhere in the first twenty</td><td>70 / 277</td><td>63.1</td><td>0.131</td></tr>
</tbody></table></div>
<p>There is little sign of identical openings clustered in page order. Allowing a shift also gives 219 of 724 unstarred pairs against 198.8 expected. Local reuse extends to ordinary lines. This cannot exclude recipes, variable headings or ordering by something other than the written opening.</p>
{fig('stars.jpg','The three matches from the first position. Left and right have different amounts of fill in the upper eyes. The match in the bottom row reaches into a divided G13 at position five. These are agreements in the register, with visible differences in the ink.')}
{refs(183,191,200)}
<p>When offsets are allowed, the longest agreement in the first twenty is the nine on f113r shown above. As another check, I paired neighbouring entries outside scans 184–185. Ten of 247 openings repeat their first five somewhere on their own next line, five on the neighbour’s next line at comparable offsets. If the opening can start anywhere in the first twenty the counts are 128 and 123 of 252. This is weak support at best for a repeated title.</p>
{links(('adjacency.tsv','All tests'),('continuations.tsv','Next lines'),('longer.tsv','Longest overlaps'),('matches.tsv','Ink and boxes'),('by-page.tsv','By page'))}
{details('Inspect the shifted matches', '<p>Each row shows two pairs. The 129 pairs of crops include overlapping windows from the same 70 pairs of lines. Some apparent repeats are only two ink locations after expanding G13.</p>'+links(*[(f'samples-{i}.jpg',f'Sheet {i}') for i in range(1,7)]))}
<h3>G7 can recur well into a line</h3>
<p>The <a href="../blocks/index.html">earlier project study</a> already found a preference for G7 at the start. In the new visual reading of f103v–104r, 24 of 27 proposed starts contain G7 somewhere, against 2 of 64 continuations. <strong>That contrast depends on the alignment.</strong> The older annotations omit both first rows from this test and assign four other stars one line earlier. They yield 18 of 26 versus 6 of 63. Keep both records.</p>
{refs(184,185)}
<p>On the other 21 pages G7 begins 109 of 276 starred lines and 38 of 686 unstarred lines. I then excluded lines starting with G7 and required 40 assigned, untentative positions. At positions 2–20 the counts are 6 of 125 versus 10 of 422. At positions 21–40 they are <strong>25 of 125 versus 17 of 422</strong>. With only the firmer alignments the latter comparison is 21 of 88 versus 15 of 376. The direction favours starred lines on 13 pages, reverses on five and ties on three.</p>
{fig('internal.jpg','On f106v line 9 look for the two returns at the right of centre. On f103r line 2 three returns occur on an unstarred line. Neither line begins with G7.')}
{refs(190,183)}
<p>A first line may have a distinctive way of writing throughout, or may contain several separate instructions. This longer range makes “take” a poor default gloss. A reliable recurring amount after a separately identifiable ingredient would give that reading a stronger test.</p>
{links(('alignment.tsv','Disagreements'),('line-cues.tsv','All rows'),('cue-totals.tsv','Totals'),('windows40.tsv','Equal windows'),('within.tsv','By page'),('../readings-g7/index.html','Earlier ingredient test'))}
{sec('index','05 &nbsp; / &nbsp; An index test','Which paragraph belongs to the label?')}
<p>In 10a 189 the list of figs, grapes and mulberries predicts chapter headings better than the first word of the prose. In LJS 198 chamomile recurs under both waters and flowers. In LJS 500 one ear-pain entry in the index points to more than one remedy, though the second number is faint.</p>
{refs(('cpp_10a_189',168),('cpp_10a_189',27),('cpp_10a_189',36),('cpp_10a_189',42),('ljs198',37),('ljs500',5))}
{fig('repeat.jpg','F99r. Top pair, inscription between roots and last run of the block below. Lower pair, another inscription and the end of the block above it.')}
{refs(175)}
<p>The upper pair shares a ring, a cup, two tall shafts joined high, another cup and a descending curl. But of 27 eligible inscriptions in four picture bands, only this one matches its following block as a complete run. Reassigning the four blocks in all 24 ways gives one match on average. The lower pair points upward instead. We cannot yet assign each band to its following paragraph.</p>
{reports('indexing')}'''
html+=f'''{sec('sky','06 &nbsp; / &nbsp; The zodiac','Test a planet name before proposing a date')}
<p>Penn LJS 226 lets a reader look up a planet from a sign. Gemini and Virgo share Mercury, Taurus and Libra share Venus, Aries and Scorpio share Mars, Pisces and Sagittarius share Jupiter, Aquarius and Capricorn share Saturn. Leo gives the Sun. Cancer contains a list including the Moon. The paired names form a mirror pattern around two neighbouring exceptions.</p>
{refs(('ljs226',9),121)}
{fig('readers/wheel/faces.jpg','F67r, right wheel. Twelve short inscriptions immediately inside the faces, turned for reading. Compare the two pairs of tall stems in 8 with 1, 2 and 4.')}
<p>If these were five identical pairs of names and two exceptions, only label 8 has two high bars with paired shafts, so it must be an exception. With 7 and 8 exempt, 1 must match 2. With 8 and 9 exempt, 1 must match 4. Neither works. The first has no pair of tall shafts, while 2 and 4 both have one.</p>
<p>Penn adds numerals, so I also allowed varying additions. Across all twelve choices of neighbouring exceptions, which cover either direction, at most <strong>two of five</strong> pairs share even three consecutive assigned positions anywhere. Two positions are short enough to work for all five in one or more arrangements. A shorter abbreviation or a different ring remains possible. I would set aside the reading as five repeated full names.</p>
{links(('faces.tsv','All 60 comparisons'),('../manuscript-shelf/books/ljs226.html#9/121','Compare both wheels'))}
{fig('readers/wheel/months.jpg','Penn’s red sign divisions cut across the month names. Below, the separate Latin-script annotations at Yale look like March, April twice and May twice.')}
{refs(('ljs226',9),127,128,129,130)}
<p>Aries in Penn spans March and April. Taurus spans April and May. At Yale both rams appear to carry April and both bulls May. This argues against assigning each animal to the successive month fragments in Penn. Five inner people and ten outer people give fifteen on each wheel and thirty per pair. May has 31 days. Thirty degrees and a schematic month remain possible. The fish have only 29 surrounding people and two separate stars. Counting one extra star would mix units.</p>
<p>LJS 57 gives a different check. Eighteen rows under Gemini continue with seven more, alongside seven dots outside the bodies. The Yale pair lacks that pattern of marked points. Penn’s fish are joined at the tails, while the Yale curves approach the mouths. In LJS 490 the Moon tables have repeated fields for day, hour and minute. None of these comparisons reveals how to enter a lunar position and read off conception or birth.</p>
{refs(('ljs57',135),('ljs57',136),('ljs57',141),('ljs490',169),('ljs490',172),123,127,130)}
{reports('wheel','zodiac','tables')}
{sec('medicine','07 &nbsp; / &nbsp; Women’s medicine','Which way does the liquid travel?')}
<div class="split"><div>{fig('cascade.jpg','Yale f80v. Follow the blue in the bowl through both open cylinders to the dots above a head.')}</div>
<div><p>Two related <em>Trotula</em> witnesses describe a covered pot, a woman above it and vapour reaching the womb. Both say <em>per calamum fumus exeat</em>, “let the vapour escape through a reed [or tube]”. A second instruction describes a perforated seat. Only that second account in MS.517 explicitly supplies coals here.</p>
<p>On f80v a woman sits above a narrowing bowl. Blue beside her legs and a path continuing from the bottom of each cylinder towards the head below favour a cascade. I see no separate seat or heat source. The drawing gives us a likely direction of flow. It leaves the purpose of the bath open.</p>
<p>The strongest rival is an upward vapour treatment with the source left out. A vessel below a seated figure with a clear upward route and no onward outlet would change my assessment.</p>
{refs(146,(a,267),(b,282),(b,283))}</div></div>
{details('Read the Latin side by side',fig('tube.jpg','The shared instruction appears in the third line of the upper photograph and fourth of the lower. The two manuscripts transmit closely related wording.'))}
<h3>Three ways to tell reproductive material apart</h3>
<ul><li><strong>A diagnostic test.</strong> MS.517 and MS.548 specify separate urine samples in two pots. The French account in MS.546 distinguishes the partners and allows a week or ten days. The two green bulbs on f83v have crossing extensions. Separate samples and donors cannot be identified there.</li>
<li><strong>Preparation for birth.</strong> Both Latin texts move from bathing to applying oils below the navel. Nothing in the examined f80v scenes securely shows this second action.</li>
<li><strong>A prediction.</strong> MS.546 f91r counts letters of names and divides by nine twice. One rule predicts a son or daughter. The next asks which spouse dies first. A calculation and two outcomes would still leave the subject uncertain.</li></ul>
{refs((a,268),(b,286),(c,104),152,(a,270),(b,288),(c,187))}
<p>One correction to a catalogue-level impression is worth keeping. MS.517 f22v actually describes development in days, twice using <em>sex primis … diebus</em> (“in the first six days”). This makes it useful for gestation comparisons alongside the later medical extracts. The nearby numbers organise the exposition. They do not by themselves establish a lunar calculation in either book.</p>
{refs((a,49),(a,50),(a,51))}
{reports('women','forecast')}
{sec('books','08 &nbsp; / &nbsp; Evidence','Open each manuscript beside MS 408')}
<p>Choose a passage to open both books offline. The separate readers’ reports preserve disagreements, coordinates, language readings and alternative explanations. The <a href="sources.html">source finder</a> pairs each cited view with its local file and original URL.</p>
<div class="scroll"><table><thead><tr><th>Manuscript</th><th>Compare the pages</th><th>Reader notes</th></tr></thead><tbody>{''.join(bookrow(k) for k in books)}</tbody></table></div>
<h3>What the image search missed</h3>
<p>All 2,517 views were screened against 134 large drawings and 238 details, giving 936,324 pairs. The readers examined selected passages closely. The automated comparison used seven overlapping regions for MS.574 and one for the other volumes. Its 289 first choices for MS.574 reflect both illustration density and extra opportunities to match. A resemblance score is no identification.</p>
{fig('retrieval.jpg','The highest-scoring large pair shares a broad outline but disagrees on the heads and root. The highest-scoring detail is matched to a page of writing.')}
{refs(69,(ms,19),179,('ljs490',113))}
<p>For successive triples of views I also checked steps of one and two in both directions. Shuffling the Yale order did as well or better for MS.574 in 390 of 499 trials for large drawings and 356 for details. The best large triple across all books led to three blank pages. The best small triple led to prose. Those false matches are a useful check on the method.</p>
{links(('order-Hcpp_10a_189.jpg','Blank leaves'),('order-Fljs468.jpg','Prose'),('order-Hmejce2xx.jpg','MS.574 large'),('order-Fmejce2xx.jpg','MS.574 details'),('matrix/coverage.tsv','Coverage'),('matrix/order.tsv','Order test'),('matrix/ranks.tsv','Ranks'))}
<h3>How to check the conclusions</h3>
<p>The historical texts give predictions. They supply no verified translation of MS 408. The original book and dictionary remain unchanged. I would first test the short group between roots in further passages where the accompanying drawing or action can independently identify its subject.</p>
<p>Counts use the shared inventory through the current reading book, with G13 expanded unless an individual report specifies whole forms. A position may be part of a sign. Book matches retain the specified variants, with uncertainty recorded separately. Coordinates refer to the upper left of ordinary Yale colour photographs or to the named shelf view.</p>
{links(('plan.md','Initial plan'),('assignment.md','Reader instructions'),('README.md','Methods and limits'),('../manuscript-shelf/views.tsv','View paths'),('../manuscript-shelf/sources.tsv','Sources, dates and checksums'),('../dictionary/10-review/corpus/sources.csv','Yale provenance'),('../shelf-study/index.html','Earlier fifteen collections'),('../bouchard-overlap/README.md','Prior research comparison'))}
</section>'''
write(html)
