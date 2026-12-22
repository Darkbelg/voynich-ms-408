# How many short strokes can follow the two lobes?

**Three with a clear arch. Four in a related form without a clear arch.** There is also a version with the arch followed directly by the return. The [earlier answer about the maximum](../reask/README.md#a-longer-prescription-as-a-check) concerned whole G13 only. I would keep the count distinct from a proposed reading of “take three”.

[Rank register for N1, N2, N3, I5 and I12](../../../HYPOTHESES.md#ranked-assumptions) · [Counts](counts.tsv) · [All indexed and trial locations](runs.tsv) · [Longer rows of slants](long.tsv) · [Ordinary photographs, coordinates, dates and checksums](photos.tsv)

## The same opening with zero through three

Look for a bar across two cups, then a ring and a small crossed loop with a diagonal tail. A gap precedes two lobes with a narrow waist. Leave aside the leg of the little arch just after those lobes and the heavy left side of the final bowl. Count only the intervening short slants.

| Slants | Whole groups starting with the lobes | Of those, immediately after this opening | Compare |
|---|---:|---:|---|
| 0 | 7 | 2 | [f2r](f2r.png) 5016001–005 and 5023001–005 · [Local](../../../images/005_2r_1006078.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006078) |
| 1 | 187 | 4 | [f47r](f47r.png) 93003014–018 · [Local](../../../images/093_47r_1006166.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006166) |
| 2 | 821 | 31 | [f47r](f47r.png) 93004016–020 · [Local](../../../images/093_47r_1006166.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006166) |
| 3 | 22 | 2 | [f17r](f17r.png) 33015012–016 · [Local](../../../images/033_17r_1006106.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006106) and [f27r](f27r.png) 53011001–005 · [Local](../../../images/053_27r_1006126.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006126) |

![Three slants on f27r in the middle line and a likely single one below](f27r.png)

The three at **53011005** follow a low arch with its own leg. There is a faint trace over the first barred pair at 53011001. I would allow uncertainty there. Immediately below at **53012002** the arch link is paler and I favour a single free slant. [Reader A](../slant-check-a/README.md) and [reader B](../slant-check-b/README.md) both saw the three, and both saw no extra slant after the arch at all three selected f2r locations. The [earlier pair](../reask-sequence-a/README.md) of [readers on f47r](../reask-sequence-b/README.md) saw one then two. This table sorts occurrences from different leaves. They do not form a written sequence of instructions.

## What about four?

![f19r. The group in the middle row has four short strokes immediately to the right of two lobes.](f19r.png)

The [earlier f19r comparison](../../reading-book/evidence/grouptransfer/README.md#two-consecutive-matches-on-f19r) and [distance study](../../reading-book/evidence/distances/README.md#L45) already recorded this counterexample. At **37006007–012**, x685–832 y839–887, I see four short bodies from the waist to the returning bowl. I cannot trace a small arch like the one on f27r. [Local f19r](../../../images/037_19r_1006110.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006110).

The two other direct matches are [f4v](f4v.png) 10016020–025 ([local](../../../images/010_4v_1006083.tif), [Yale](https://collections.library.yale.edu/download/tiff/1006083)) and [f23r](f23r.png) 45003012–017 ([local](../../../images/045_23r_1006118.tif), [Yale](https://collections.library.yale.edu/download/tiff/1006118)). The f4v example is inside a longer group. [Reader A](../slant-direct-a/README.md) and [reader B](../slant-direct-b/README.md) both see four short bodies. They leave the first links in doubt and both question the last return on f23r. A small lost arch could make the first slant its leg. Four directly after the lobes and three plus the leg of an arch have the same number of descending strokes. Treating the first as “four” and the second as “three” already assumes a way of counting.

**N1** concerns the graphic distinction. **N2** asks if the slants count units. A zero-slant example after the same opening makes a literal stroke-for-unit rule harder to explain. It could also be an unmarked form, with the marked forms beginning at a different value. A different ending of the same word is a serious alternative. A count fixed by an independent object or measure would distinguish those readings. **N3** asks if any fixed part means “take”. The [earlier test of a different opening](../../session-audit/tests.md#L47) and the [failure to identify “or”](../reask/README.md#can-the-middle-mean-or) do not settle that. An independently identified action repeated with different objects would help. No sign here establishes a maximum dose. The broader questions of an ingredient quantity and administration, **I5** and **I12**, remain separate.

## Reproduction

Run `python3 -B analysis/translation/slant-count/check.py` from the root. The [program](check.py) uses the visual book via [corpus.py](../corpus.py), keeps G13 whole with its slant count and counts only complete non-tentative G64 plus G13 runs on ordinary lines. The preceding group must be the whole G2, G87, G54 group on that same row. The trial divisions yield 7, 178, 802 and 22 runs and the same four counts after that opening. Joined locations count once. Unspecified spaces and alternative readings remain open. The earlier [exchange comparison](../reask/README.md#does-the-one-slant-form-replace-the-two-slant-form) records some disputed slant counts.

Separately, expand G13 from its component boxes and inspect every row of every kind without imposing word breaks, retaining original locations and variants. There are 13 runs of four consecutive G8 strokes, none longer in the current inventory, including three between G64 and G9 without an indexed G57. None has a G57 immediately between the lobes and four strokes. This is a limit of the current readings. Faint or unclassified marks could alter the maximum. No book assignments were changed.
