# Predicting the third symbol from the following run

Development only, using the [indexed runs](../data/development.tsv) and [guide](../data/guide.md). Run `python3 analysis/sign-families/text/forecast.py` from the project root to reproduce the counts.

**Frozen prediction.** Select whole runs exactly equal to ◇▲■◆●★✚ or ◇▲△◆●★✚ and mask all such runs simultaneously. Take just the next indexed run if scan and segment match. From its left edge stop at the first ■, △ or ?. Predict ■ only if that first hit is ■. Predict △ in every other case, including no hit, missing neighbour, masked neighbour or ?. Never skip to another run. I expect the balanced accuracy (mean recall across the two forms) to exceed both 50% and the gap rule below on unseen blocks. Report both recalls, the cue table and results by block. The strongest directional prediction is that a right ■ cue is commoner for ■ targets than for △ targets.

| Target | Previous ■ | Previous △ | Neither | Next ■ | Next △ | Neither |
|---|---:|---:|---:|---:|---:|---:|
| ■ | 8 | 2 | 11 | 13 | 2 | 6 |
| △ | 1 | 4 | 11 | 0 | 5 | 11 |

Read the previous run from its right edge for the comparison. The following cue agrees in 18/20 explicit cases, the preceding cue in 12/15. Twelve of the 13 following ■ cues begin ▲■ or ◇▲■. The preceding ending ★✚ occurs with both (11/21 and 7/16 after masking). The full prediction gets 13/21 ■ and 16/16 △, or 29/37 and 81% balanced accuracy. These are exploratory scores after comparing several patterns.

**Placement.** Each form starts a row once. Predicting △ when `before == clear` and ■ otherwise gets 15/21 ■ and 10/16 △, or 25/37 and 67% balanced accuracy. Five scan and preceding-gap combinations contain both forms. The following cue separates all cases in four (scans 188, 192, 195, 200) and predicts only △ in scan 199. On f107v compare runs 19202007 and 19202906, both after possible gaps. The next texts are △◆▲□■✦□ and ◇▲■✚. On f113r run 19904208 is a counterexample, ■ followed by △◆✦◈.

Local repetition or how runs were divided could produce this effect. Without the leading ◇, 13/25 ■ and 9/25 △ have a following ■ cue, masking both families as neighbours. The apparent distinction weakens substantially. Success on new blocks would help predict an obscured indexed form in this particular setting. It would leave the underlying sign boundaries, sounds and meaning unresolved. No ink was checked here.
