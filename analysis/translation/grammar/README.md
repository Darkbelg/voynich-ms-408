# Does the triangle before a plant label mean “of” or “and”?

[Inspect the photographs with MS 408 Forms](index.html) · [Prediction written before the search](prediction.md) · [Results](scores.tsv)

**I would leave G1 untranslated.** Including it finds genuine counterparts to some isolated labels. It does not predict which labels recur beside their drawings. The strongest linguistic clue is that a group can occur with or without the triangle near another similarly built group. A preceding ending, or a conventional opening consisting of both triangle and ring, could explain that change.

## Two neighbours worth reading together

On [f36v, scan 72](../../../images/072_36v_1006145.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006145)), compare [two rows just above and beside the painted head](72-1.png). The book gives the same opening up to a ring following a triangle. Then the upper line has two tall shafts. The lower has one returning shaft and two cups under a bar. Both end with a ring and a high hook. The two short free slants precede a bowl in both rows. Box gaps of 26 and 28 px separate the bowls from the triangles.

| Location | Original pixels | What the label comparison adds |
|---|---|---|
| [72002011–018](index.html#i72002011) | 1394 596 1773 700 | After the triangle, compare [F087](index.html#i175125001). Its left tip is explicitly free. The prose tip has no assigned variant. |
| [72004001–009](index.html#i72004001) | 1608 665 2038 776 | After the triangle, compare [F133](index.html#i178103001). The single shaft, paired cups, ring and hook recur. |
| [Facing f37r, 73001006–020](index.html#i73001006) | 593 520 1336 649 | The two alternatives occur side by side, with the triangle only on the **first**. The second follows a 62 px box gap. [Scan 73](../../../images/073_37r_1006146.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006146) |

This pairing emerged **after** searching. The tempting reading “F019 and F087 / F019 and F133” loses the contrast between the free left tip at [F019](index.html#i162109001) and both looped tips on f36v. The first oval on the upper line also looks open. The three labels come from different scans. On f37r the triangle appears on the opposite side of the proposed list break. The [full stretches](contexts.tsv) each occur only once. The common opening through the linked ring occurs 53 times with G13 expanded and 52 with its two slants retained inside a single G13.

**“Of asarabacca” fails its plant test.** The [working comparison](../../../PLANTS.md#repeated-and-broader-identifications) pairs [F133 on scan 178](../../../images/178_100v_and_101r_1006249.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006249)) with the [lower right plant on f27r](53-1.png), [scan 53](../../../images/053_27r_1006126.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006126)). No complete label occurs in the straight text there, even across indexed spaces or allowing one changed, missing or extra position, with or without G1. Two plants share that page. Its text may omit the smaller one. The two complete prefixed runs occur on f36v and [f3r, 7020013–018](index.html#i7020013), [scan 7](../../../images/007_3r_1006080.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006080)). Both follow a two-slant G13. Their preceding groups otherwise differ. This is worth testing if an independent reading of either preceding group becomes available.

## What failed in reserve

Florence II.VII.14 uses *radice di appio*, “root of celery”, then *appio* alone. It also gives *radice di endivia* and *seme d’ indivia*. Both spelling and the form of “of” change. In II.VII.24 *di* recurs across five names after one mention of root bark. A different list in II.VII.14 uses *et* only for its last item. [Fittipaldi edition pp. 94](florence94.png) [and 96](florence96.png) · [Local PDF](../../recipe-parallels/roots/originals/florence.pdf#page=94) · [Original](https://www.pluteus.it/wp-content/uploads/2014/01/nuovo%20ricettario.pdf#page=94) · [Provenance](../../recipe-parallels/roots/sources.tsv). These give testable structures without requiring Italian.

* Among 31 clear ring-initial labels reserved on scans 175–182, four match an indexed prose run on their own scan with G1 added. Twelve of 30 nonzero cyclic shifts tie or beat four. Trial divisions give the same four. Ignoring gaps gives five, with eight shifts tying or beating five. Bare indexed forms score four too. Development gave zero prefixed hits among 16 clear ring starts.
* [F070 and F084](index.html#i175104001) claim the same run on f99r. F084 has an uncertain left tip. [F177](index.html#i179104001) has competing neighbours. [F234](index.html#i182101001) has a tail absent from the next label, as [earlier readers also observed](../../visualize-roots/across/README.md). Treating its opening as G54 removes both local prefixed matches. With the book’s G87, the six-position sequence has 78 indexed occurrences, and 45 further indexed runs add a triangle. [On f66r](index.html#i119005009) those seven positions repeat immediately.
* [No pair](pairs.tsv) supplies two different local labels in the predicted order or after a repeated governing group in one row. [On f77r](index.html#i139017008) a striking repeated four-position group precedes two different prefixed runs resembling F177 and F019. Neither drawing is there. That shorter opening through the ring occurs 305 times over all rows.
* [Exploratory control](coordination.tsv) asks whether another distinct clear label more often precedes a prefixed match. It precedes 21 of 923 against 52 of 978 bare matches. Shuffling the prefix within scan, preceding final sign and first sign after the ring gives 19–31 in the central 95% of 999 draws. Keeping variants separate gives six against six. Only 15 sites can then change the count. The comparison gives no positive support for “and”.

A persuasive next case would predict two **different** rare labels from one new illustrated list and the position of the triangle from their order or shared governing expression, while keeping shaft tips fixed. A repeated ordering after different preceding endings would help separate grammar from writing habit. No name or connective has been recovered.

## Reproduction

Run `python3 -B test.py`, `python3 -B control.py`, `python3 -B follow.py`, `python3 -B crops.py`, `python3 -B gallery.py` and `python3 -B check.py` here. See [methods and files](methods.md).
