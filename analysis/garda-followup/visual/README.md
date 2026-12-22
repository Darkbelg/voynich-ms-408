# What repeats around f75v?

**The closest repeated upper line on f75v also occurs in running text.** It is a useful shape to track without knowing where one written sign ends. It does not by itself identify a person, a place, a quantity or anything else in the picture.

I started with [scans 135](135.jpg), [136](136.jpg) and [137](137.jpg). My [initial descriptions and twenty boxes](first.md) were saved before I opened the comparison sequence. These [two complete pairs](pair.png) are positions 3 and 8 from the left in the [row](context.jpg). U and L mean upper and lower. Coordinates below are original pixels (left, top to right, bottom). [Originals and source links](sources.md) cover every sheet viewed.

![Positions 3 and 8 on f75v](pair.png)

## A repeat and a counterexample

Compare 3U and 8U with the **right end of line 6** of [f81v](148run.jpg), x2343–2511 y666–740. Stacked loops, an angled bowl meeting a loop on a diagonal foot, a second stack and a descending curl all recur. The last curl here falls farther, almost into the next line, and the second stack is dark. The last stack in 3U appears to touch the curl closely. In 8U the join is less clear. No identity of individual signs is assumed.

![f81v line 6 end](148u.jpg)

Three lines higher, x2220–2382 y497–550, a very similar start continues with another angled bowl and loop on a diagonal. On [f77v](140check.jpg), x1979–2213 y1541–1617, two similar starts sit side by side. The first stops before a larger gap. The next has the descending curl **without** the second stack. This directly tests whether recognizing the first shapes is enough to reconstruct the rest. Even the full 3U and 8U near-repeat sits above two quite different lower lines on f75v. Both lower lines end in stacked loops, but only 8L has the tall pair of stems. A proposed reading can now be checked at three locations and challenged with these shorter alternatives. No translation follows yet.

## What the drawing constrains

There are ten heads and ten narrow tracks in the [f75v row](context.jpg). The nine spaces between tracks and one space outside on the right each hold two lines. This favours placing a pair to the right of each track if the correspondence is one to one. The possibility that the writing simply occupies available spaces remains open.

The best comparison is [f84r](153a.jpg), x32–2422 y115–883. I count twelve heads and seven main falling tracks. The first four interior bays each contain two heads. Two more have one each, and a head appears outside at either end. The short stretches usually sit horizontally over the heads, with an additional small cluster beside a face near (639,560). The layout does not repeat the rule of two lines on the right of each track. [f77r](139a.jpg) has short writing between outlets even with just two figures at the ends. [f78v](142.jpg) and [f81r](147.jpg) have ranks of heads without a comparable row of isolated writing.

![f75v and f84r details](ends.png)

* **Top row** shows f75v 10L and f84r x1884–2043 y392–517. Both have a ring, tall stems looped at both sides above, a low cup, loop on a diagonal and a descending curl. On f84r this sits above the penultimate figure between two tracks. On f75v it is outside the last track. The low cup is rounder and the descent shorter on f84r.
* **Bottom row** shows f75v 9U and f84r x1389–1553 y394–509. They share the tall right-loop pair through the diagonal-foot loop, but the left mark is a high open bend on f75v and a small low loop on f84r. Related forms do not establish an ordered list. There is also intervening writing on f84r.

A competing explanation is that recurrent shapes refer to the drawn features, including the streams or arches. A promising separate control is [f82v above](150a.jpg), x2270–2460 y450–536, and [below](150b.jpg), x1555–1720 y2790–2880. Nearly the same long sequence accompanies two coloured arches. It lies near the right tip of the upper one and inside the lower drawing. A neighbouring shorter arch has a different ending (x1480–1640 y3002–3082). That contrast merits checking elsewhere before assigning any meaning.

## Another sequence worth keeping distinct

![f75v 2L, f82r, f83r, f84v](series.png)

Read across the rows of this comparison sheet.

1. f75v 2L begins with stacked loops, lower one open, then an angled bowl, raised hook, rounder bowl and a loop on a diagonal.
2. [f82r](149a.jpg), x512–665 y2562–2657, beside a wavy course. This is close, with a rounder first bowl, more closed stack and a rising baseline.
3. [f83r](151a.jpg), x593–842 y2690–2815, beside dots. Here a similar sequence continues into a further bend and descending curl.
4. [f84v](154a.jpg), x2489–2704 y1793–1888, outside a blue enclosure. There is a preceding curl and an extra short slant before the tall hook. Treating every example alike would erase this difference.

In particular the f83r comparison makes a fixed cut after the diagonal loop uncertain. The upper and lower lines on f75v could be parts of larger expressions. The near-repeats narrow down what to compare next but leave us no closer to a secure reading of a word.

## Scope and reproducibility

I reviewed all sheets from 138 to 154 in order at reduced size, then enlarged the separate stretches of writing and comparable diagrams. This was a targeted search, not a census of every stroke. I used ordinary Yale colour photographs only, with no supplied transcription or earlier selection of examples. Native-size views are libvips crops, some JPEG encoded. Black gutters separate examples.

I also tried two photo searches over 136 and 138–154 to look beyond the isolated writing. [First pass](find.py) compared the green channel of 3U, 8U and 2L at four sizes against pages reduced sixfold. Many upper and lower page edges scored highly. [Second pass](find-alt.py) used a locally blurred background subtraction and three sizes, and omitted outer margins. Both saved candidates for inspection at full size. The [first](search.txt) and [second](filtered.txt) logs list scan number followed by (spatial correlation, example number, reduced width, original centre x, original centre y). Run the scripts here with Python 3 and the vips CLI to regenerate the sheets. The useful f81v example was **three lines below** the second-pass candidate at (2286,528). I found f77v by inspecting the second-pass candidate at (2160,1572). Neither search reliably retrieved even the visually similar f82r trace of 2L. These searches can suggest places to look but cannot show absence, rarity or statistical significance.
