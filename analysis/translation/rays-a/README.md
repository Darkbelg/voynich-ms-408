# The six inner inscriptions on f70r1

[Check the ink, arches and ray tips](index.html) · [First reading](first.md) · [Exact positions](ink.tsv) · [Full wheel](context.png) · [Scan 126](../../../images/126_69v_and_70r_1006199.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006199)

**The six groups face inward.** With the long shafts upright and the fine tails below the bodies, the left group reads toward the right and the right group toward the left. The tops face the clockwise edge of each sector. This fixes a useful comparison order within each group. I see no sign fixing where to start around the wheel.

The ordinary photograph supports the small extra curve at [126125003](north.png) in the northwest, between the two tall shafts and the next ring. There is a pale gap from the second foot. The shallow turn comes very close to the ring. At [126126002–003](index.html#i126126001) in the northeast I see no such turn. The left tip above the shafts also looks more looped there, and the final pocket has a shorter visible descent. Treat the extra curve as a visible difference. Counting a separate sign remains a choice.

I had seen the northwest location and proposed sequence in a previous search for a different question. **That inscription is not an independent confirmation.** I recorded the [whole array before consulting the assignments for this task](first.md), with the prior exposure and estimated native boxes. Its [checksum](first.sha256) identifies that version.

## Apparent alternation

The [book](../../parallel/index.html#126/2/126125001) gives alternating lengths from the northwest clockwise, six then five three times. The fourth and fifth groups are the least secure. Coordinates below are current book boxes in original pixels. Follow each link for the rotated image, reading and notes.

| Sector | Ink | Box | Comparison |
|---|---|---|---|
| [NW](index.html#i126125001) | 126125001–006 | 3952 1517 4051 1668 | Small cup at 003. |
| [NE](index.html#i126126001) | 126126001–005 | 4091 1533 4227 1673 | No cup between shafts and ring. |
| [East](index.html#i126127001) | 126127001–006 | 4151 1723 4292 1817 | One tall shaft, compact arm G7a. Two successive ring and crossed-eye pairs. |
| [South](index.html#i126128001) | 126128001–005 | 4057 1810 4134 1961 | [004](south.png) has two visible short strokes. I first leaned toward two slants. The book counts one G57. The pale upper junction leaves both readings open. |
| [SW](index.html#i126129001) | 126129001–006 | 3898 1775 4016 1885 | The book gives two cups then G64. At [005](southwest.png) I see a high open hook and a heavy projecting foot, closer to G63. A low loop is hard to separate from the preceding turn. The final swelling could have two lobes but 006 remains [open](../../parallel/review/queue.tsv#L1531). |
| [West](index.html#i126130001) | 126130001–005 | 3827 1660 3959 1740 | Two shafts and a shallow cup followed by a low arch. The first tail is very pale. |

No G3 tip variant is assigned in these six groups. None contains a G13, an alias, a split part or a tentative assignment. A held position still contributes one place to the book’s count.

## Counting the drawn divisions

Starting just clockwise of north, follow the shared sides in four overlapping strips. The [first](arc0.png), [second](arc1.png), [third](arc2.png) and [fourth](arc3.png) portions account for 15, 14, 14 and 15 complete arches from the chosen side to its counterpart on the next strip. Each overlap is counted once. The result is **58 arches, alternating [29 marked](trace-review.png) and [29 apparently empty](blanks.png)**. The [angular ledger](arches.tsv) records start and end pixels on each strip. A separate [blue band](blue.png) has nine outward lobes. Its last 20 degrees duplicate the start for checking.

The [north](tip1.png) ray ends inside the width of a marked arch. The [northeast](tip2.png) tip approaches a blank. Follow the [southeast](tip3.png) and [southwest](tip4.png) strokes into or close to shared sides. The [west](tip5.png) end stops near an empty arch. The [northwest](tip6.png) pair runs up to the marked area and its neighbour. No repeated run of the same number of arches lies between all six rays.

I estimate two dashes in 21 marked arches and three in eight, giving about 66 traces. The third is especially close to a rim in arch 18. Several faint traces are uncertain. The resemblance to twice 33 book positions arose **after** counting. A simple test is whether the dashes between adjacent rays likewise number twice the positions there.

| NW clockwise | NW | NE | E | S | SW | W |
|---|---:|---:|---:|---:|---:|---:|
| Twice the book positions | 12 | 10 | 12 | 10 | 12 | 10 |
| Dashes by [tip directions](tips.tsv) | 12 | 10 | 15 | 11 | 9 | 9 |

I projected straight lines through the six estimated tips from x4067 y1723 and assigned each [dash centre](traces.tsv) to an interval. Directions are comparison aids. Some rays curve. Arches 2 and 48 lie close to cuts. Even [varying each direction by up to three degrees](sensitivity.tsv), the east and southwest counts stay 15 and nine. I would reject that local doubling rule. Neither the alternating arches nor the group lengths identify dates or words. A useful next test would require an independently identified quantity that predicts which member of the northern pair takes the shallow turn.

## Reproduction

[Source record](source.tsv) from the [Yale index](../../../index.csv#L127), [panel register](../../../inventory/panels.csv) and [archive record](../../grounding/sources.tsv). Existing Yale University Library file, retrieved 18 December 2026. SHA-256 verified. No book data changed.

Run `python3 -B crops.py`, `python3 -B evidence.py`, `python3 -B dots.py`, `python3 -B gallery.py`, then `python3 -B check.py` here with Pillow and Node available. [Crops](crops.py) records rotations and scales. The unrolled strips sample the nearest original colour pixel clockwise from north. [Evidence](evidence.py) records the manual sides and checks both forms and parts against the [shared inventory](../../parallel/inventory.cjs). [Dots](dots.py) records estimated positions in twofold enlarged native-pixel samples. In the viewer, use **Possible dashes** and **Ray directions** separately to inspect the proposed alignment.
