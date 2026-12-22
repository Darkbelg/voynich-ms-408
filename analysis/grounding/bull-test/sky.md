# Does the star on f69r identify the expression?

**No.** The extra match is in a paragraph. The page links it loosely to a diagram but gives no way to choose a star, a particular sign, a month or an instruction. One can pick an almost equally long recurrence on the *other* side of the same writing, beside roots and vessels.

I knew the bull comparison and the location on f69r before checking the scans. I use A for ▲■✦▼▼▷ and B for ▲■◆▲◈ in the [visual book](../../parallel/index.html#125/0/125004011). These are indexed shapes in display order. A alone expands three numbered ink entries into six components here. Spaces below mark indexed divisions. I found the control by searching those divisions after seeing the paragraph.

## A match in each direction

| Ordinary Yale scan | Location in original pixels | Displayed sequence |
|---|---|---|
| [f69r](../../../images/125_69r_1006198.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006198) | Last of four lines above the wheel, x862–1503 y603–726, 12500403–06 | ✚ ◆●✚ **▲■✦▼▼▷** ▲■◆▲◈ |
| [f88r](../../../images/161_88r_1037112.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1037112) | Last line of the middle paragraph, x638–1188 y2102–2200, [16101001–04](../../parallel/index.html#161/0/161010001) | ✚ ◆●✚ **▲■✦▼▼▷** ◆▲□ |

Both have a small form trailing down, two low cups with a high link, a further low curve and another descending form. Across a gap come a ring, two tall strokes, a low arch, two short slants and a low return. The tall pair on f88r has a clear right loop and a plain left tip. On f69r there is a projection on the left and the top right is faint. The last return looks continuous on f88r. I cannot follow it to the floating cap on f69r. On f88r the next group starts with linked cups. On f69r it begins with a ring and conspicuously dark uprights. The ten displayed components ending at A recur in just these two indexed segments. This is a counterexample to assuming the grouping from the rightward match alone. It does **not** put A followed by B on a plant page. Astrological timing could occur in medical writing too.

On f69r the horizontal distances between index boxes are 55 px before A, **75 px between A and B**, then 19 px after B. The middle distance is the largest of 35 within-line gaps in this paragraph, closely followed by 73 px on line 1. These are box separations, sensitive to slopes and faint tails. They give no special reason to bind A to B here. The other A on line 2 (x829–998 y484–552) also follows a group ending ●✚ but continues with ◉■●◆✚. Below the candidate, the actual top rim begins locally with ▲■●●✚ (x1152–1284 y708–771). Its two low curves are separate. A fine wavy divider rises toward A from the rim but stops short. I see no leader joining the pair to the central star or a single compartment.

## Other opportunities

The [adjacent sheet](../../../images/126_69v_and_70r_1006199.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006199) has both groups by a blue rayed face. A is at the left of the last horizontal line **beside** the wheel (x7451–7640 y1569–1644). B is on an upper arc **within** it (x6502–6687 y776–888), followed by an arch and slants. They belong to different stretches. On scans 121–124 neither occurs as an eligible complete run in 1,061 runs. Leaving aside f69r, the other five sky scans thus have no A–B in 889 eligible consecutive pairs. Scans 3–120 and 135–213 have 323 A and 33 B among 34,517 eligible runs, with no A–B in 28,538 such pairs. These are broad comparisons, with different layouts and no guarantee of different subject matter. Even B alone is scarce. Absence of the pair elsewhere provides little leverage on meaning.

The [bull arcs](../centres/README.md#which-writing-could-name-a-zodiac-sign) remain the best reason to investigate A–B. A third occurrence already selected by its resemblance cannot independently name it. An independently ordered set of signs placing the pair between known neighbours, or a repeated instruction with a varying sign in a fixed position, would discriminate the readings better. No reading follows yet.

Run `python3 analysis/grounding/bull-test/sky.py` on [inventory.tsv](inventory.tsv) from [census.py](census.py). [Code](sky.py) excludes segments numbered 900 and up, unknown, tentative or flagged runs, and blocks joins across missing numbers and segment boundaries. The ten-component search ignores gaps within a segment. Whole-run pair counts use the indexed gaps even when possible. This narrow comparison would miss the first bull across two arc segments. See [the broader audit](audit.md) and [Yale scan records and checksums](../sources.tsv), rows for scans 125, 126 and 161.
