# Do the groups by the star recur together?

[Compare the ink and signs](index.html) · [Visual book](../../../parallel/index.html#197/0/197003028) · [Whole-book search](../index.html#V40/12800603) · [Yale photographs and local copies](../photographs.md) · [Source checksums](../../sources.tsv)

**The strongest visual repeat is a pair on the Taurus rim and f112r, line 6.** A third group sits immediately before the pair on the wheel and immediately after it on the text page. That gives us a place to test what happens when an extra sign is present. We have no established meaning or sound. The repeated material is in the circulating writing around the pictures. No line ties the groups to a particular star.

## What moved

Use the letters here only as handles for whole indexed groups. A and C differ in the two-lobed ★ before the long tail. Counts are of complete eligible runs in the book, including uncertain spaces.

| Group | Visible key | Codes | Alone in a run | With ◇ in front |
|---|---|---|---:|---:|
| A | ▲■●●✚ | G87 G3 G296 G296 G75 | 301 | 320 |
| B | ◆●★✦□ | G2 G296 G64 G57 G54 | 27 | 0 |
| C | ▲■●●★✚ | G87 G3 G296 G296 G64 G75 | 215 | 382 |

| Passage | Order | Original ink and boxes in pixels |
|---|---|---|
| [f72r1, Taurus outer band](index.html#threegroups) | A B C | 130038017–021 and 130039001–011, x3509–3831 y515–731 |
| [f112r, row 6](index.html#threegroups) | B C A | 197006001–016, x314–875 y520–595 |
| [f108r, row 42](index.html#leaf) | ◇C ◇A B | 193042011–028, x696–1274 y2631–2738 |
| [f108v, row 8](index.html#leaf) | C C B | 194008026–042, x1388–1909 y625–726 |

The first Taurus group falls just before a break between two index segments. Both readers followed the same physical arc across it. They measured about 21 pixels between the groups. On f112r the gaps were about 25 and 32 pixels. The two middle groups B C appear as C B on [f43v, row 14 and f108v](index.html#reverse). Changing places while keeping their internal shapes is evidence for useful divisions. The middle space on Taurus is classed as possible. We still cannot treat every group as a discrete word.

**The test of a third order has an important condition.** On f108r both triangular heads are visible, with rightward connections and long descending lines. Treating a single initial G1 as detachable gives C A B. The [full comparison](rotation-test.tsv) retains both readings. This rule was suggested by the f108r hit. Across 24,909 eligible adjacent triples, five sets of distinct groups exhibit all three cyclic orders on at least three scans as written. Setting aside one initial G1 on every eligible group raises the count to 21. [Counts](cycle-counts.tsv) · [Examples](three-orders.tsv). The reverse side of f108 is a counterexample to simply reading a cycle. Its first two groups each have the extra ★. Nor is the earlier and later side of one leaf independent evidence for a subject.

**What to test next.** A and C begin with a ring and take ◇ often. B starts with a bar. A simpler explanation for the pattern on f108r is that the triangle favours forms starting with a ring, regardless of subject. To test a grammatical role, compare new instances with other ring-initial groups of similar frequency at the same line position. A reading would need to predict when the triangle appears and what it changes in an independently identifiable passage. No page used here is held out.

## What changes when we require the same order?

[Four 14-sign matches](continuous.tsv) remain in the comparison between 36 circular bands and eligible non-zodiac segments. This search ignores spaces inside a segment and allows the register seam of each ring. It stops at uncertain components. No longer unbroken match was found under those rules. Each match includes at least one partial group.

* [f72r1 and f112r](index.html#six) share ◆●★✦□ ▲■●●★✚ ▲■●. After the first eleven signs the next three coincide, then a small oval on Taurus looks more closed than the cup on f112r. The next sign clearly differs. The sixteen signs in the three-group comparison above change order.
* [f71v and f107v](index.html#otherbull) share ■✦▼▼▷ ▲■✦▼▼▷ ▲■◆. Both readers favour two bowl returns. Both ends of the sequence cut through indexed groups.
* [f73v and the two bathing pages f78v and f84v](index.html#archer) share ✚ ▲■●★✚ ◉●★✚ ◇▲■● in the index. The stronger point is the middle nine signs. The raised curl is over a pair of feet, with one additional cup to its right on each page. The low form after the last two tall shafts on f84v is less certain. The writing on f73v passes several illustrated figures. This does not distinguish an astrological instruction, a medical term or common phrasing. It gives no support specific to pregnancy or lunar timing.

## Three corrections to the visual book

The [exact component changes](correction.tsv) are the entire difference between the two exports. Original records remain intact. None of the three was a literal question mark. The count of 2,841 stays unchanged.

* [f112r, 197003028](index.html#ending), x1370–1409 y332–371. G63 ◈ to G9a ▷. The turn is continuous with the far rim of the scoop. Both earlier readers [recorded G9a on a control](../../../parallel/review/f112r-1/compare.tsv), also noted in the [review log](../../../parallel/review/progress.md). The Taurus comparison at 130040018 has a projecting foot and a faint connection. Both new readers also questioned the division before the slants on f112r. Even if that earlier division stands, this pair no longer qualifies. The same change adds a single-group hit for [Z68](../index.html#Z68/19700306).
* [f113v, 200002019](index.html#side), final box x1107–1139 y294–340. The automatic G13 ending supplied a bowl. The high curl approaches the upper side of a projecting foot. I favour G63, with the original four boxes now showing ✦▼▼◈. Both independent readers favoured it tentatively. Compare 200002022 on the same row. This removes the fifth [earlier 14-sign match](before-continuous.tsv). It also removes a Z68 occurrence without eliminating the page. The book already shares the guides 200002025 and 026, so the apparent missing ID supplies no extra ink.
* [f71v, 130034002](index.html#extra), x1481–1515 y1661–1686. The two feet under the bar belong to 130034001. Count two further cups with free tops before the shafts. The old guide counted one. A reversed pair with f105r at 18702210–11 drops out. That extra cup sits before the remaining continuous comparison with f107v. [Local cup guides](../../../parallel/ring-cups.tsv).

## Checks against false positives

The earlier alternative of matching zodiac and star passages by single groups made accidental matches easy. Here I searched 998 positions on 12 wheels in the [ring register](../../lunar-actions/label_test.tsv), allowing the last and first to be neighbours. The other passages use the [visual book](../corpus.py) with its raw run divisions, component signs and panel assignment. G13 is expanded and G9 tip variants are pooled. Registration order is a working orientation. Reversing two groups keeps every internal stroke in its original order.

**Pairs.** For 808 eligible wheel pairs and 29,533 eligible pairs on 221 other panels there are 2,652 wheel–panel comparisons. Each distinct pair counts once per comparison. Use eleven signs as the minimum, the length of the initial Aries example. The [earlier index](before-links.tsv) gave f72r1 and f112r three matches, one in each of the first three [star-marked blocks](../../../blocks/tests/stars.tsv), scan 197, rows 3, 6 and 13. After the corrections, [two](ring-links.tsv) remain, both in the same order. No other comparison has two at that threshold. Requiring a firm middle space leaves just [line 13](index.html#thirteen), where a crease crosses the Taurus pocket and a possible slant competes with the first cup on f112r. Requiring firm outside edges as well leaves zero. [Thresholds 8–12 before](before-ranks.tsv) · [after](ranks.tsv).

**Triples.** Among 745 wheel triples and 24,157 other triples on 220 panels, there were [ten shared sets](triples.tsv) of three consecutive groups allowing any permutation. Only f72r1 with f112r reached sixteen signs. None of that length has all internal spaces firm at both sites. There are also 7 non-band zodiac triples, included only in the book-wide totals.

**Chance comparisons.** Each entry is the number of 10,000 rearrangements with a result this large anywhere in the search. Only complete groups move, each within its own band. The rest of the book is fixed. Fixed seeds and distributions are in the [pair](shuffle.tsv) and [triple](triple-shuffle.tsv) tables. 

| Which positions can exchange groups | At least two distinct same-order pairs of 11+ signs in one wheel–panel comparison | At least one triple of 16+ signs in any order |
|---|---:|---:|
| Same band | 2,986 | 2,111 |
| Same band and length | 1,915 | 4,096 |
| Same band, length and initial sign | 1,847 | 4,168 |

These are sensitivity tests after selection. The length choices and the three-group extension were prompted by what we saw. Shuffling breaks real local constraints. In the last control, additionally holding every same-order shared pair of 11+ signs in place makes the triple inevitable. The only two five-sign ring-initial slots on this band are both A. The third group supplies weak extra evidence once the existing pair and those slots are known.

## Return to the original star

[f68v2](index.html#aries) has ▲■●●★✚ on one side of a painted star and ◆●■✦□ on the other in the index. Ink 124041002, near x4234 y2342, is a small dark wedge before the tall pair. The cup on Aries at 128006013 is more open. I would keep the f68v2 reading provisional. Within eligible runs ◆●■ appears 258 times, ◆▼■ zero times. Those counts inherit the classification being tested.

The second half occurs in 12 complete runs including the source. It appears on [both Aries wheels and twice on consecutive lines on f89v1](index.html#jars). The second half at f71r ends against darker paint. [Cancer](index.html#crab) has a near match across a segment boundary ending ◈ in place of □. The original f70v1 ring is the only full consecutive match found elsewhere. Its right boundary is doubtful. [Conditional comparison](controls.md) uses local labels A and B for that earlier two-group test only.

To look for missed examples I tried a cup, a slant and no separate mark, separate cups in place of a shared bar, both orders, and one or two uncertain boxes standing for up to three signs in total. I also scanned held segments, unlinked guides and the artificial register order across neighbouring segments. A register join can cross a drawing. The four partial possibilities on f67r1, f77r, f85r2 and f104r all require extra shapes that the photographs fail to support. On f111r the entry starts with an additional ◇ and lacks the disputed cup. [All alternatives](stretches.tsv) · [One change](neighbours.tsv) · [Whole pairs](whole-pairs.tsv). Testing all six orders of the three Taurus groups with the same gaps and ignoring spaces found [only the two indexed occurrences](triple-windows.tsv). The two other [nearby readings](triple-neighbours.tsv) are on the two sides of f108. Entirely unindexed writing and multiple simultaneous errors remain possible.

## Independent observations and reproduction

Readers received locations chosen through the visual index with the [definitions](../../../dictionary/10-review/visual/reader-guide/definitions.tsv), [labelled examples](../../../dictionary/10-review/visual/reader-guide/key.png), [variants](../../../dictionary/10-review/visual/reader-guide/variants.png) and [alternate late examples](../../../parallel/review/late-guide/key.png). Separate judgments share the same illustrated key. Brackets and disagreement in these notes are part of the evidence.

| Positions and original pixel boxes | Independent visual readings |
|---|---|
| [Wedge and neighbours](small.tsv) | [1](small1.md) · [2](small2.md) |
| [Aries and jars](pale.tsv) | [1](pale1.md) · [2](pale2.md) |
| [Other occurrences](compare.tsv) | [1](compare1.md) · [2](compare2.md) |
| [Uncertain boxes](gaps.tsv) | [1](gaps-a.md) · [2](gaps-b.md) |
| [Reversed groups and Cancer](rings.tsv) | [1](rings-a.md) · [2](rings-b.md) |
| [Comparison of endings](check.tsv) | [1](check-a.md) · [2](check-b.md) |
| [Three groups and neighbours](long.tsv) | [1](long-a.md) · [2](long-b.md) |
| [Both sides of f108](leaf.tsv) | [1](leaf-a.md) · [2](leaf-b.md) |
| [Other long stretches](edges.tsv) | [1](edges-a.md) · [2](edges-b.md) |

Use the [parent rebuild steps](../README.md) to create the [current export](../projection.sha256). The previous SHA-256 was ba4a138c8e62106f93acb4226a5eb8e3131773a2be41fcac96f55e3084ebfe31. Run these commands in this directory. The two commands with --before recover the three earlier readings in memory. All source TIFFs are ordinary colour copies. The gallery links to the original pixels, local scans and Yale.

```sh
python3 positions.py
python3 plates.py
python3 trace.py
python3 trace.py --triples
python3 controls.py
python3 pairs.py
python3 rotated.py
python3 continuous.py
python3 continuous.py --before
python3 shuffle.py
python3 shuffle.py --before
python3 triples.py
python3 cycles.py
python3 gallery.py
python3 ../verify.py
```
