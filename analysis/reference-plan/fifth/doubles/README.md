# Can the rams predict a longer ending on the bulls?

24 December 2026 UTC · [Claim register](../../../../HYPOTHESES.md#ranked-assumptions) · [Zodiac questions](../../../section-questions/zodiac.md) · [Yale photographs and checksums](sources.tsv)

**The ram pair deserves a photograph check. The same replacement does not transfer to the inner bull bands.** The pictures give a reason independent of spelling to compare the two pairs. They do not tell us that a particular inscription names the animal. Both pairs also repeat later month annotations. I tested whether a single final G75 could correspond to the same longer ending on a different opening, in the same direction from first to second wheel. A transferable ending specific to the two pairs would help restrict D33 and D75. Ordinary variable endings could match across unrelated pictures just as readily.

## The lead in the book

[The four-position comparison](all-four.tsv#L13) uses the **innermost surviving** continuous band of each wheel. On the dark ram this is farther from the animal, since the comparable close band is missing. Compare all twelve wheels in pairs. A short run has at least four positions before a final G75. The other begins with those same positions, then has at least two more, ending outside G75. Of 26 occurrence pairs just one has the proposed G57 and G63 from [D66–67](../../../../analysis/reference-plan/fourth/README.md). It pairs the rams. The other 25 all use a single different opening. Four was chosen **after** seeing the leads. Neither the 26 nor the limits are independent trials.

| Source in the working book | Original x and y | End after G2, G296, G3, G296 |
|---|---|---|
| [Dark ram, f70v1](../../../../images/128_70v_part_1006201.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006201) · 128016007–011 | 1311–1463, 2192–2310 | G75 |
| [Pale ram, f71r](../../../../images/129_71r_1006202.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006202) · 129025006–011 | 932–1050, 1773–1964 | G57 G63 |
| Dark ram again, 128015009–014 | 1782–1990, 2244–2355 | G57 G54 |

These are [the only three runs with this opening on these innermost bands](variants.tsv#L2). A third ending appears on the dark ram itself. A possible break follows the pale example. Restriction to firm gaps loses it. Other bands have the opening on the red bull and Scorpio too. Compare G75 at 130059004–008 and 133005007–011. These are leads from the index. The earlier and later openings may differ in the ink.

On [both bulls](../../../../images/130_71v_and_72r_1006203.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006203)) the only [such inner exchange](pairs.tsv#L9) uses G87 G3 G296 G296. Compare 130032001–005 x1332–1445 y1134–1194 or 130035009–013 x1165–1256 y1246–1347 against 130073004–010 x3125–3281 y1116–1172. The longer ending is G87 G54 G63. This differs even from the G87 G63 in D65.

## Comparison against different animals

[Counts](counts.tsv) · [Eligible positions](sizes.tsv) · [All matches in the two pairs](pairs.tsv)

* Keeping at least two shared initial positions, the inner bands give five distinct exchanges for the rams and one for the bulls. No longer ending crosses both pairs on different openings, even reversing direction. The separately registered inscriptions beside figures yield three for the rams, none for the bulls.
* Allowing every band gives seven common choices of ending and direction on different openings. Of 1,485 ways to select two disjoint pairs from twelve wheels, 324 give as many. Keeping at least three initial positions gives three common choices, matched or exceeded by 658 comparisons. The counts include physically related pages, reuse and pairs of unequal lengths. They describe the search, not significance.
* The [upper-position test](../../../sky/README.md#do-the-zodiac-names-transfer), [full-pair and neighbouring tests](../../../grounding/bull-test/name.md), [prior corrections](../../../session-audit/context.md#taurus-may-planting-or-a-planet), [lunar comparison](../../../germanic/README.md#the-lunar-wording-test) and [earlier bull detail](../../../translation/blades/README.md#a-different-connection-on-the-zodiac) did not establish a sign name. [Bouchard’s different pair](../../../grounding/centres/README.md#a-possible-phrase-in-the-main-hand) crosses Taurus and Gemini. Do not equate any of these with the ram exchange. Z5 and Z7 remain separate.

Run `python3 -B analysis/reference-plan/fifth/doubles/check.py` from the root. [Code](check.py) uses the [shared inventory check](../../../handmer/book.py) with [band limits](../../../grounding/centres/rings.py) and [figure assignments](../../../grounding/lunar-actions/label_test.tsv) used only for selection. It requires every indexed position to be comparable, counts joined locations once, retains splits, and concatenates runs only within each registered figure inscription. Strict keeps G13 whole with slant count and return and retains assigned variants. Broad pools variants but keeps the count. Parts expands G13. A blank tip is unclassified. G numbers identify book positions. No independent ink judgment or translation is made here.
