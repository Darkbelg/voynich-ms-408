/goal Run the optional Irish control after the regional study. Test whether local context can recover the Irish word for oil and a sign for a unit of weight across two medical works. Use the two editions below and no new images or downloads. Stop after reporting the cross-book test.

## What to use

Read [AGENTS.md](AGENTS.md), the [claim register and decisions](HYPOTHESES.md), [section questions](analysis/section-questions/README.md), [session audit](analysis/session-audit/README.md) and [edition limitations](analysis/translation/word-positions/README.md#which-text-to-count). Reuse the scoring rule frozen in the [regional study](VOYNICH-WORD-POSITIONS-GOAL.md#order-of-comparisons). Report any necessary changes separately. The [Venetian batch](VOYNICH-WORD-POSITIONS-GOAL.md#current-batch) comes first.

| Work and role | Irish body in the local edition | Source | Paragraphs containing *ola* | Paragraphs containing ℥ |
|---|---|---|---:|---:|
| Learn patterns from Ó Cuinn’s *An Irish Materia Medica*, based on Trinity College Dublin MS 1343 | [Lines 1079–2666](analysis/recipe-parallels/targeted/originals/G600005.html#L1079) | [CELT](https://celt.ucc.ie/published/G600005.html#p64) | 44 | 11 |
| Test the frozen rule in the Irish *Rosa Anglica*, based on Royal Irish Academy MS 457, 23 P 20 | [Lines 757–2667](analysis/translation/word-positions/originals/G600008.html#L757) | [CELT](https://celt.ucc.ie/published/G600008.html#p1) | 21 | 16 |

These are edited historical texts. *Rosa* is a medieval translation. The test concerns Irish usage. It assumes no language for MS 408. Both books featured in the previous pilot. This is a feasibility test. Save any genuinely untouched work from a different textual family for later confirmation.

## What to do

1. Reuse the [source manifest](analysis/translation/word-positions/sources.tsv). Run `python3 analysis/translation/word-positions/check_notation.py`. Check the new extraction with its `check` function before filtering. Keep editorial flags, numeral forms and signs. Exclude modern English. Check for shared passages and group copies before scoring. The table counts paragraphs in the edited HTML, which can include several doses or pieces of a single recipe.
2. Freeze the scoring rule before running it on *Rosa*. Replace forms with arbitrary IDs separately in each text. Hide spelling, script, punctuation, typography, dictionary labels and cross-book identities from the scoring method. Keep the answer key separate. Compare the patterns of neighbours on both sides, interchangeable terms and local repetition against frequency alone and paragraph position alone. Use the same candidate pool for all methods.
3. Rank all forms in the second work with at least ten occurrences in at least five paragraphs. Use that threshold for this pilot only. Score the exact form *ola* against other frequent forms including *mil* (honey). Score ℥ (ounce) against ʒ (dram) and other terms. Report finding a class such as a unit separately from identifying the exact member. Report counts and the distribution of quantities on each side of the units. Do not equate any fixed word or stroke count with a specific number.
4. Report each target's rank, ties, denominator, closest rivals, baseline ranks and sensitivity to removing repeated recipes and the most influential paragraph. Check whether a top-five result still beats both baselines and its named rival. Two successes would justify a fresh test on a third work. A failure should show which distinction was lost. Keep each result separate. Neither confirms a Voynich reading.

Save reproducible code, scores and a short decision in `analysis/translation/word-positions/small-pilot/`. Keep previous outputs intact. Follow project checks for edited files. End the session here. Leave the wider vocabulary, other languages, MS 408 scoring and visual verification for subsequent work.
