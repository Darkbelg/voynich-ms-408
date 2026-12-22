# The six short inscriptions in the middle diagram

Scan 126, Yale label 69v and 70r, middle panel near x4067 y1723. [Local ordinary colour TIFF](../../../images/126_69v_and_70r_1006199.tif) and [Yale University Library original](https://collections.library.yale.edu/download/tiff/1006199), image 1006199. [Central crop with neighbours](centre.png) and [index](../../../index.csv), row 127. No prior reading of these targets. I opened the three illustrated guide resources linked in [the independent report](first.md) before reading the photo. The [first table](first.tsv), [arch count](divisions.tsv) and report were [frozen](first.sha256) before the comparison.

**Six inward-facing runs, one per interval between rays.** The closest pair is NW and NE. Even if their last marks match, the NW line has a distinct extra cup at ink 126125003, x3979–4002 y1574–1595. NE has no such cup after its tall pair. Replacing one complete inscription with the other would lose this difference. The 58 arches include 29 with interior marks. Their approximate spacing between successive ray ends varies from seven to twelve arches. The drawing supplies neither equal subdivisions nor a unique starting point. The count alone gives no reading of what these inscriptions mean.

## Comparison after freezing

The [crosswalk](crosswalk.tsv) aligns every independent observation by order within the sector, checking its page point against the [current box](../../dictionary/10-review/visual/symbols/current/locations.tsv). It preserves the full location records, the [run](../../dictionary/10-review/visual/symbols/current/words.tsv) boundaries, rotations and original group, and [held](../../dictionary/10-review/visual/symbols/current/held.tsv) membership. The [key](../../dictionary/10-review/visual/symbols/current/key.tsv) and [group register](../../parallel/groups.tsv) give the families. No G13 occurs, no aliases or split parts occur, and no location is flagged tentative. The [book](../../parallel/index.html#126/2/126125001) leaves one location open. Of 32 assigned positions, 29 agree with the first choice at family level. This comparison checks the same photograph twice.

| View | Ink range | Book bounding box of run | Inward angle in view / book | Evidence to retain |
|---|---|---|---|---|
| [NW](NW.png) | 126125001–006 | 3952 1517 4051 1668 | 65° / 60° | In 002 a short tip appears free. The low cup after it is small but visible. The final descent bends back left. |
| [NE](NE.png) | 126126001–005 | 4091 1533 4227 1673 | 135° / 130° | In 002 the raised tip seems to enclose a small light space. At 005 my lead was G57. The book has G75. A faint continuing trace is possible just above the ray but less clear than NW. |
| [E](E.png) | 126127001–006 | 4151 1723 4292 1817 | 180° / 185° | One full stem at 002 and a short return agree with the book's [G7a variant](../../parallel/README.md). Two ring and tail pairs follow. |
| [SE](SE.png) | 126128001–005 | 4057 1810 4134 1961 | 247° / 247° | The book and first choice take 004 together as G57. The upper join is still faint enough to allow a cup and independent short slant. |
| [SW](SW.png) | 126129001–006 | 3898 1775 4016 1885 | 322° / 321° | The tall sign's tip is filled. Two readings differ and the end remains open. See below. |
| [W](W.png) | 126130001–005 | 3827 1660 3959 1740 | 0° / 351° | Short free tip at 002. First descent faint. At the end a low projecting leg precedes a separate diagonally tailed eye. |

The book records no G3 tip variant in these four runs. I would preserve the NW and NE tip contrast as an observation. A closed light centre at NE is the strongest evidence for it. Loss of a thin return at NW could weaken that contrast.

At SW, x3950–3976 y1813–1840, the book takes 126129004 as a second G296. I first preferred a weak G87. Closure is too faint to decide. At 126129005, x3951–3994 y1791–1836, I see a raised hook and an angled projecting foot, favouring G63. The book has G64. A separate lower lobe would favour that reading, but it is hard to establish without borrowing the adjacent patch. At 126129006, x3969–4016 y1775–1822, I saw a possible G64. I would keep the [open decision](../../parallel/review/README.md). The upper speck and dark base do not show a clear waist. All discussion here leaves the book unchanged.

For another test, compare fresh pairs with the same tall stem and neighbouring ring. Record the presence of a separate cup outside both feet and the shape of the left tip independently. The six inscriptions alone cannot establish that one variation predicts the other or that either changes meaning.

## Reproduction

[Source hashes](sources.sha256) use paths relative to this directory. The TIFF is an existing local copy, 8886 × 3876 pixels. The acquisition date is absent from the index. I verified the copy on 2026-12-22. The project guide and generated current tables are local snapshots identified by their hashes, without separate release numbers. The repository base was ec2eb045122e4b978c0e21d80a845d8df5281bc6.

From the repository root with Python 3.10+ and Pillow, run the following.

```sh
python3 analysis/translation/rays-b/views.py
python3 analysis/translation/rays-b/check.py
```

[Views](views.py) rotate around x4067 y1723 without mirroring. The source point corresponding to view coordinates X,Y is this centre plus the clockwise rotation of (X/4 − 300, Y/4 − 93) by the listed view angle. The four strips use nearest pixels around x4053 y1723, 12 display pixels per degree clockwise from north and radius 340 − Y/3. The strips locate the border. Verify actual shapes in the TIFF. [Check](check.py) verifies the frozen files, sources and local links, checks every point and regenerates the comparison in memory. Add `--write` to recreate the crosswalk. The checks verify bookkeeping, not the visual decisions.
