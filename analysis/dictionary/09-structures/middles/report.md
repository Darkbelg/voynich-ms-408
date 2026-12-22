# Which strokes can we recover inside a recurring stretch?

[Open the search](../index.html#middles/*******/0/0) · [Compare three passages](../index.html#compareInk/7) · [Coverage by scan](scans.csv) · [Reader instructions](read.md) · [Rebuild locally](../method.md)

**Preserve the little curves even in a close repetition.** We can now retrieve better counterparts and make a better first guess at the number of short strokes. A useful search result can still give a wrong restoration.

## Read the lines

Start at the red star in [f115v, x1081–1311 y1431–1499](passages/17.png). A long horizontal stroke through an upright, low bends and a hanging curl stand at the left. Farther in, a raised hook sits above linked bends. A crossed loop, high pair, low bends, stacked loops and a fall occur twice in succession. Watch the second run. Between the high pair and the stack I see about four low bends, the last two under a raised hook. The right continues through low ink to an oval and a crossing.

On [f106r, x591–843 y826–889](passages/18.png), again beside a star, the same landmarks enclose about five bends. One lies **after** the pair under the raised hook. The next stretch opens with a triangular descent, ring and high shafts. On [the foldout, scan 156, x7081–7291 y847–910](passages/19.png), I count three. There is a common top and no clear raised hook. The descending line from above reaches the upper lobe. The immediately preceding stretch has a similar ending. [Two extended readings](passages/b2.md) and [the individual selections](../index.html#entry/middles-t5/0) preserve the different joins. Four and five both registered as “four or more” in [the search](../index.html#compareInk/5). Neither candidate passed the close comparison. I would not fill in a hook from a matching outline.

[On f66r](passages/8.png) two feet share a top. A further low turn leads to a bar running across two tall shafts. Beyond them are short curves, a stack and fall. [Beside the pipe on f78r](passages/9.png), that low crossing survives even though the loop at the upper right is clearer. [On f83r](passages/10.png) the shafts stand clear beneath their high join. Their tops rise past the guide. The number of bends before them changes too. [Both original readers](../index.html#compareInk/7) preferred the version with a low crossing despite a stronger image score for the one without it. [Inspect both rows and their neighbours](passages/b1.md).

The same high pair can be followed by different numbers of **short slants**. [The earlier reference on f104r](../index.html#entry/outlines-return/114) stopped at x1209 because it tested the shafts. Extend to [x1245](../index.html#entry/middles-return/0). After a triangular head, round, high shafts and a low eye with its own sloping side, count two short slants before the turning stroke. [On f78r](passages/6.png) there is one. [Beside two figures on f79r](passages/7.png) there are two. The descending stem almost meets another angular head directly below. The dark tip above the right turn may be detached here and on f104r. See [A](passages/comparisons-A.md) and [B](passages/comparisons-B.md), with [original positions](passages/comparisons.csv). Reading the interval does not tell us how to divide it.

## Forecasting a count on other pages

After [freezing the rules](lock.md), forty readers examined 27,542 positions on 168 scans. Four different readers repeated every twelfth sheet beginning at six. All were independent sessions of the same model family. Common tendencies are possible. The partition held 41 scans back from fitting, used 116 for fitting and left 11 earlier discovery scans out. The original reservations including buffers, control surfaces and exposure warnings remain outside. No new blind pages. These are forecasts of reader judgments about complete windows, conditional on a visible anchor. They do not show that we can identify that anchor in damaged text.

[Predictions](predictions.csv) · [Loss and hits by page](performance.csv) · [Which guesses changed](robust.csv) · [Observed counts and exclusions](observations.csv)

| Information used | Bends correct / 591 | Mean loss in bits | Slants correct / 650 | Mean loss in bits |
|---|---:|---:|---:|---:|
| Pooled frequencies | 251 | 1.454 | 373 | 1.417 |
| Layout | 354 | 1.289 | 369 | 1.374 |
| Layout and width | 357 | 1.257 | 389 | 1.320 |
| Layout, edges and high pair | 410 | **0.956** | 379 | 1.349 |
| All together | **439** | 0.975 | **426** | **1.224** |

The choices are zero, one, or at least two. Lower loss rewards confident correct forecasts and penalizes confident mistakes. Adding the edge and shaft information to width helped on 100 bend cases and hurt on 18. Four figure scans account for 54 of the net 82 gains. On slants there were 58 gains and 21 losses. In the late star section the total fell by one. The width-free rule gives better probabilities for bends even though it gets fewer top choices right. In an additional check substituting second readers wherever they counted, combined versus width scored 49 against 40 in 55 bend cases and 31 against 28 in 48 slant cases.

[On f22v](../index.html#middle/3094) the combined forecast of at least two fails. There are two bends under the bar, **then a closed oval**. Zero bends directly precede the stack. A little farther right the bar and oval lead to a crossing instead. [On f34v](../index.html#middle/4979) the bar leads straight into the stack, with the second foot faint. Here the same forecast wins. [On f8v](../index.html#middle/1656) it wrongly supplies two slants between a small eye and a sharply angled foot. Similar sweeping returns flank it. The marked foot has an angular base and may belong to a different construction. [On f2v](../index.html#middle/583), zero extra slants is right even though longer runs occur just above and below. [Selection rule](context.md) · [Extended readings A](passages/forecasts-A.md) and [B](passages/forecasts-B.md).

[Copying the immediate neighbour](adjacent.csv) when the three earlier features coincide gets 14 of 19 bend cases either way. The model gets 8 or 13 according to which side is the target. For slants copying gets 5 of 17 and the model gets 12 or 5. The reversed trials reuse the same pairs. Neither a reading direction nor a general copying rule follows.

## Finding a counterpart

The [named comparison](named/lock.md) failed to produce a useful sample. Only one reference qualified. The agreement on the one-slant variant was partial. For the two-slant candidate one reader saw a full match and the other saw a partial one because the return passes outside the reference cut. We preserve [both judgments](named/scores.csv) and [the clipped reference](../index.html#entry/outlines-return/114).

The [separate follow-up](unassigned/lock.md) excludes those three windows. It uses 160 reference windows without a named overlap at selection. For each, the closest available counterpart sharing all seven observations competes against the closest one with the same edges and high pair but different interior. The four added observations describe the shafts, presence of stacked lobes, open bends and short slants. Any of them could supply the difference. Eight new readers worked in pairs, unaware of the search labels, seeing a reference and both alternatives on the same row of a sheet. The original pages are different for all three positions in each trial. The trial need not be independent of other trials from those pages.

| Both readers accepted throughout | Seven alone | Three alone | Both | Neither |
|---|---:|---:|---:|---:|
| Bends, 80 | 42 | 0 | 2 | 36 |
| Slants, 80 | 39 | 2 | 5 | 34 |
| Subset with weaker image similarity for seven, 59 | 17 | 2 | 2 | 38 |

[Full scores](unassigned/scores.csv) · [Trial summary](unassigned/summary.csv) · [Assess the images](../index.html#compareInk/1)

Always choosing the detailed match gives 88 jointly positive choices, choosing by image score gives 73, always choosing A gives 46 and always choosing B gives 51. The less detailed match receives 9. There was one abstention on [28A](../index.html#compareInk/28). Both said partial on 62 detailed choices and 143 rivals. A broad resemblance alone cannot support copying. The seven-feature search explicitly optimizes visible differences the readers were asked to check, so a win supports **finding visual parallels**, with no implication that those features distinguish meanings.

[Trial 42](../index.html#compareInk/42) shows a failure in both directions. The three-feature match preserves the crossed loop next to a bowl and was accepted throughout. But the [wider f106r line](passages/26.png) shows three intervening slants and [f39r](passages/27.png) only two. The seven-feature match on [f76v](passages/28.png) has three yet includes another loop, a ring and a tall bend. I withdraw an exact identification of either. In [trial 78](../index.html#compareInk/78) even the reference count is uncertain. [Check both exceptions](passages/b4.md). The scores stand as recorded before the wider readings.

[Other cases](entries.tsv) include a [detached oval](../index.html#compareInk/21), [a broad arc inside a line](../index.html#compareInk/3), [two low rounds](../index.html#compareInk/2) and [two different ways of linking curves](../index.html#compareInk/4). Use “Show both readings” to open the adjacent rows. All eight extended triples and two additional entries have individual [selections](sites.tsv). The other comparisons remain searchable as trials. Their presence does not assign a word to a box.

## Does the writing name a figure or a stage?

[Explore all 21 cases](../index.html#poolRows/32) · [Rule fixed after the earlier comparison](outer/lock.md) · [All search results](outer/wheel.csv) · [Panel coordinates](passages/wheel.csv)

On f73r a [short dark stretch between figures](../index.html#poolRows/32) has a little cup or round, two shafts, one bend, stacked lobes and a falling eye. The [paler one inside the wheel](../index.html#poolRows/33) has an extra round. This is a reason to qualify the earlier [f73v comparison](../outlines/pool/report.md). An isolated inscription **can** resemble the shorter version at the pool. The opening and upper join on f73r are uncertain. The earlier conclusion about the two central inscriptions on f73v still holds. The search missed [one](../index.html#middle/11686) and [the other](../index.html#middle/11687) because the shafts were doubtful. A [diagonal inscription](../index.html#poolRows/36) has a clearer intervening round. One [arc example](../index.html#poolRows/35) also has two more bends before the falling eye. [Another](../index.html#poolRows/37) may include an oval merged with a lower lobe. [Wheel notes A](passages/wheel1.md) and [B](passages/wheel2.md).

On f84r compare [the inscription between two streams](../index.html#poolRows/39) with [the first line under the pool](../index.html#poolRows/40) and [the following line](../index.html#poolRows/42). The projections on both sides, right loop, bend, pinched lobes and descending eye survive the change of setting. Another [apparent match](../index.html#poolRows/41) has two scoops and a fork where we expected one bend and stacked loops. Here the second count is better. The isolated [neighbouring bay](../index.html#poolRows/38) contains additional ink across a gap. [Pool notes A](passages/wheel3.md) and [B](passages/wheel4.md).

What the short description loses is clearest in [three consecutive rows](../index.html#entry/middles-crossing/0). A closed round precedes a **crossed eye** before the pair of shafts. On the first and third rows strokes from above complicate the contact. On the [middle row](../index.html#poolRows/46), about 12 pixels of ground separate the crossed loop from the shafts. The same visible sequence runs through three different surroundings. The angular opening to the right repeats twice. On the third row a longer interval leads to a round instead. We cannot infer that the break before the shafts divides two words. [Higher up](../index.html#poolRows/44), a second round intervenes. [Farther down](../index.html#poolRows/50), the row beneath the target has two bends instead of one. [Lower rows A](passages/wheel5.md) and [B](passages/wheel6.md).

The chosen features cover 222 unflagged one-bend windows on 53 scans and 218 with zero on 78 scans. Another 55 have warnings. Zero means no bend **immediately** before the stack. It does not assert an oval. Among all 21 hits on these three scans, five lie beside figures, three on curved lines and thirteen in running rows. The f84r running rows alone account for all thirteen. These are selected examples on differently laid out pages, with earlier annotation concentrated on some groups. The frequency is unsuitable for estimating what fraction of labels have any particular meaning.

A name could recur in prose. Neither the order of the figures nor an independent value for an interval is recovered by this rule. A test of conception timing would need a consistent relation between independently identified lunar positions and a second quantity or dated outcome. A shared writing pattern would also fit medical astrology more broadly. See the [earlier timing test](../../../reproductive-tests/04-astronomy/timing/report.md). There is no recovered name, calendar instruction or dosage.

The [21 later reviews](../index.html#middles/*******/0/0/revised) record the shorter cuts, missed details and false comparisons found in full rows. They take precedence for interpretation. The original codes still determine the search counts and all test results. The rejected direct pool match is excluded from suggested parallels on individual reading pages. [Review log](corrections.tsv).

## What has been inspected

[All positions](scans.csv) · [Raw interiors](observations.csv) · [Late edges](outer/observations.csv) · [Repeated sets](families.csv) · [Open positions with nearby named parallels](leads.csv)

The new inventory reads all 27,542 eligible windows on 168 scans. Of 36,493 active map windows, 802 have exposure cautions, another 61 are controls and a further 8,088 are in the original protected blocks including margins. These exclusions keep the release conditions intact. A box can contain a fraction of a stretch, several, or ink from a drawing. A page may contain several views of the same writing. These totals count positions.

The first readers marked at least one interior feature unclear in 3,035 cases, including 472 with all four unresolved. Of the 2,304 double readings, 765 differ in at least one field. On the 1,314 where both gave a bend count they agreed exactly 1,233 times. For slants it was 361 of 406. In another 213 the readers disagreed about whether there was a qualifying upturn at all. [Agreement and abstentions](agreement.csv) · [All paired outcomes](confusion.csv).

The 6,454 positions without an earlier edge profile include 1,412 ring windows. Ten fresh readers added profiles after scoring, with 648 checks by three others. All four fields agree in 379 checks. Among the 632 mutually clear right edges there are 105 disagreements. See [field counts](outer/agreement.csv), [conditions](outer/read.md) and [reader notes and sheets via the viewer](../index.html#middles/*******/0/0/extra). With multiple tall pairs a reader sometimes used the leftmost projection. The original profiles, tests and choices are unchanged.

First readings produce 1,044 sets repeated across scans, linking 19,129 positions. Among them 411 of 1,605 second interior readings differ. Another 1,002 positions have comparable features confined to one scan and 7,411 fall outside these sets through uncertainty, a condition warning or conflicting evidence about the shafts. The viewer keeps them all. Of 21,295 eligible windows without a named overlap, 14,699 have a repeated pattern and 9,797 share features with a close overlap elsewhere. These are leads, including contrasts. Use both the unturned page and the local view. The complete historical register and its alternatives remain accessible through the [map](../index.html#scans). No Petersen catalogue entries entered this inventory.

## Does matching all seven features recover a repeated line?

[Browse the pattern directory](../index.html#patterns/all/0/0). Of 1,044 patterns, [947](../index.html#patterns/change/0/0) have a counterpart differing in a single interior observation with the same edges and high pair. Changing one recorded feature need not leave the unrecorded ink fixed. Only 287 patterns have even one close overlap with a named selection. The directory uses first readings and keeps second readings inspectable. Disagreement in one field can affect several others.

The [adjacency prediction](sequences.md) did not hold in both directions. In [4,094 overlapping runs of three](triples.csv) on 140 scans, compare the left window with the middle and with the right. All seven features matched only the immediate neighbour 80 times and only the farther one 72 times. From the right, the comparison was 72 against 72. [Three features alone](sequence-scores.csv) gave 181 against 198 and 185 against 198. Overlapping triples share ink. No choice of direction follows.

Only two triples agreed throughout in all seven observations. We checked both in their surrounding lines, then the first three with matching outer observations and a different middle. [Panel coordinates](passages/triples.csv) · [Reader A](passages/three1.md) · [Reader B](passages/three2.md).

* [f66r, x353–1115 y575–647](../index.html#repetition/53). After the angle and ring the first high pair is doubtful. Two little open bends then a round in the first position give way to about one bend then a round in the next two. The count was zero for all three because the round intervenes before the stack. A fourth angular beginning takes a different finish. Counting only next to the stack loses the variation farther back.
* [f76v, x1535–2026 y1793–1880](../index.html#repetition/54). Each has a bar over two low turns, one more turn, pinched lobes and a falling eye. The first two bars carry raised marks and the third does not. Downstrokes from above approach the first two stacks. The short row below repeats the bar, extra turn and fall without a clear stack. Keep the raised marks and the crossings distinct.
* [f2r](../index.html#repetition/55) has a crossing and oval inside the first stretch missing in the third. On [f15v](../index.html#repetition/56) the segmentation is doubtful. On [f23r](../index.html#repetition/57) the two outside stretches agree more closely. Each has barred turns, an oval and a narrow crossed eye around a different middle. More crossings continue farther right. The recurrence spans a change in what comes between and remains compatible with several divisions.

For reconstruction I would carry over the common outline with a question mark, leaving the raised stroke, number of earlier turns and attachment of a descending line to be read independently. The repetitions do not distinguish copying, parallel wording, a repeated reference or a regular construction.
