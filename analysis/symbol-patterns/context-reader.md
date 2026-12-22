# Distinguishing △ and ■ within a segment

I used only [reader.txt](reader.txt). Of 510 segments containing both labels, 235 begin with △, 113 with ■ and 162 with another mark. Elsewhere the counts are 711 △ and 1,711 ■. I kept gaps and unknowns in place and ignored ^. Retaining ^ gives the same paired counts.

**Prediction.** Find the first ▲{△ or ■}◆ and the first ▲{△ or ■}● in each segment with both contexts. If their middle labels differ, predict △ before ◆ and ■ before ●. The preceding ▲ is fixed and neither target can start the segment. Count each segment once.

| Document numbers | Predicted | Reversed | Both ■ | Both △ |
|---|---:|---:|---:|---:|
| Other than multiples of three, used to identify the pattern | 41 | 2 | 33 | 3 |
| Multiples of three, checked separately | 15 | 0 | 12 | 1 |

In the check set the ◆ frame came first in five of the 15 predicted pairs and second in ten. See 141.003, `◇▲△◆●★✚ ◇▲■●★✚`. At 196.048 the sequence `▲■◆●★✚·▲△●●★✦□·▲△◆✚` reverses the prediction and shows both choices before ◆. The pairing tests a relative preference. It cannot reliably restore a single missing label before ◆. Longer recurring sequences could explain the association. The transcription alone cannot establish how the ink divides into signs or what they mean.
