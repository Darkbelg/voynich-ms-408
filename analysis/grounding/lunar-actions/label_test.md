# Do the same short inscriptions return around different signs?

## Prediction set before counting

If short inscriptions by figures are a reusable list of day names or numbers, the same whole sequences should return across signs, even when the start, direction or division between rings changes. A small repeated set of favourable or unfavourable verdicts should also produce numerous identical inscriptions within a sign. Test the simplest literal versions, in which at least half the readable instances have an exact partner on another sign (days) or within their own sign (verdicts). The half threshold is a generous screening rule for a regularly reused vocabulary. No comparison depends on a particular list length. Combine the two ram wheels and the two bull wheels separately by animal, then check whether treating each wheel as distinct changes the result. Inspect the continuous ring writing separately as a comparison for ordinary recurrence. Use whole physical inscriptions when available, and distinguish them from proposed divisions in the visual index. Include a sensitivity check for differences of one sign. An exact match does not establish a meaning, and a failure cannot rule out a code within longer inscriptions.

## Result

I would set aside both literal readings. **54 of 230** fully classified figure inscriptions have an exact partner on another subject. **15 of 230** have another in their own subject. These counts can overlap. The 230 yield 192 sequences. Counting all twelve wheels separately gives the same two totals. The 69 unresolved inscriptions leave room for more repeats.

| Subject | Candidate inscriptions with writing | Fully classified | Recur across subjects | Recur within subject |
|---|---:|---:|---:|---:|
| Pisces | 29 | 26 | 9 | 4 |
| Aries | 30 | 28 | 4 | 0 |
| Taurus | 30 | 29 | 5 | 0 |
| Gemini | 29 | 26 | 11 | 5 |
| Cancer | 30 | 21 | 0 | 0 |
| Leo | 31 | 11 | 4 | 0 |
| Virgo | 30 | 23 | 1 | 0 |
| Libra | 30 | 21 | 6 | 0 |
| Scorpio | 30 | 24 | 7 | 2 |
| Sagittarius | 30 | 21 | 7 | 4 |

The strongest counterexample is visible above the rim of [f73v](../../../images/134_73v_1006207.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006207)), x1455–1588 y511–596 and x1733–1866 y499–600. Two adjacent inscriptions have a small round, two tall strokes, a low cup, a round, a looped upright and a descending curve. The first tall loop is narrower at left. The book groups both as ▲■●▲★✚. The same sequence occurs at two more positions on this wheel. Another sequence ▲■✦□✚ reaches six subjects, including [f73r](../../../images/133_73r_1006206.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006206)), x896–997 y556–652. These are credible repetitions. Neither supplies a value.

**How much does the match rule matter?** One component substitution, insertion or deletion per pair raises cross-subject coverage to 137/230, within to 96/230. The first clears the screen. As a follow-up I allowed any order but required one-to-one partners between two lists, maximizing the number of matches. Of 45 subject pairs, 19 have no exact partner at all. The most exact pairs are five for Pisces and Gemini, each with 26 classified inscriptions. Even allowing one edit, just Leo and Scorpio reach half the shorter list (6/11), with 20 Leo candidates unresolved. Pooling every other sign gives a short expression many chances for a near match. A better case would show the same series in order on fresh wheels with independently justified variants. A shorter marker inside variable text or a separate function for each celestial position remains possible. Nothing here identifies an action, lunar date or medical instruction.

## Units and coverage

[Reproduce with Python 3](label_test.py) · [All locations and classifications](label_test.tsv) · [Yale image records, checksums and URLs](../sources.tsv) · [Layout and local TIFFs](../centres/layout.md)

The [visual inventory](../bull-test/inventory.tsv) supplies group codes and the [band map](../centres/rings.tsv) separates circular text. I excluded unknown, tentative or flagged runs from matches and ignored internal spaces for the main test. These are editorial visual groups. One component change need not equal one different written sign. The [scan 130 physical intervals](../zodiac130/spaces.tsv) use the earlier [independent counts and subsequent joins](../zodiac130/README.md). Their 89 written intervals give 76 classified, six recurring across these three subjects and five within. One blank in Gemini stays in the file. Other wheels use index segments as proxies, without a new independent census. In particular 31 Leo candidates do not establish 31 people. No slots are supplied for missing subjects.

On [Pisces](../../../images/127_70v_part_1006200.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006200)), x1876–2149 y542–700, I joined stacked lines 34+35 and 36+37 by gap, excluding the inscription beside the central star (31). On [Libra](../../../images/132_72v_part_1006205.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006205)), x1026–1213 y2386–2546, I kept overlapping sections 56 and 156 together. Projecting arcs on Gemini, Scorpio and Sagittarius are included. Month notes, margins, frames and writing through holes are excluded.

Splitting every segment apart gives 59/237 across and 20/237 within. Keeping only figure inscriptions with a single run gives 48/191 and 15/191. Comparing individual indexed runs gives 94/293 and 43/293 beside figures versus 516/883 and 301/883 in circular writing. These unequal pools have different lengths and opportunities for matches. The band figures are descriptive only. This is a new screen on earlier classifications, without independent verification of every match.

