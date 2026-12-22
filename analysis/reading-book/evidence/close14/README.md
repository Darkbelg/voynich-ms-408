# Does an entry end call for a second cup?

**Keep both endings open.** In the triangle six the second cup occurs at all four proposed stops. The double loop occurs at 14 of 17 ordinary turns. No scan has both kinds of turn for this six. The pages with these four stops already favour the cup inside lines. Assigning the stop at random among each stop and its matching interior copies gives four cups about 55% of the time. This pattern cannot yet restore a damaged sign or supply punctuation.

## One comparison that reverses the guess

On f103r three five-location groups share a ring, paired shafts, a cup and a final pocket. At [row 12](../../../../analysis/reading-book/index.html#183/183012035/0) (183012032–036, x1574–1710 y797–852) the book puts the double loop before a strong ¶. At [row 38](../../../../analysis/reading-book/index.html#183/183038040/0) (183038037–041, x2084–2226 y2228–2323) the extra cup comes before an ordinary turn. The final three box intervals are identical, −9, 0 and 1 px. At [row 39](../../../../analysis/reading-book/index.html#183/183039030/0) (183039027–031, x1350–1485 y2304–2375) the cup recurs at a tentative ¶. All three groups start after strong dots. These are book lookups, without new photograph judgments. [Local scan](../../../../images/183_103r_1006254.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006254) · [Source record](../../../../analysis/dictionary/10-review/corpus/sources.csv#L184)

Even with the triangle, [f84v row 6](../../../../analysis/reading-book/index.html#154/154006027/0) (154006023–028, x1441–1615 y722–823) has the extra cup at a turn. [Row 16](../../../../analysis/reading-book/index.html#154/154016048/0) (154016044–049, x2243–2413 y1311–1407) has the loop at the same kind of turn. The intervals from shafts to first cup are −19 and −16 px. [Local scan](../../../../images/154_84v_1006227.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006227) · [Source record](../../../../analysis/dictionary/10-review/corpus/sources.csv#L155)

## Matching the group

Hide just the penultimate site. Offer G296 (cup) and G64 (double loop) before G75 (pocket). In the [two sixes](../../../../analysis/reading-book/evidence/hidden/sixaudit/README.md) the first two sites are triangle and ring or ring and descending loop. Both then have paired shafts and one cup. For each turn require at least one group with the same preceding sites and final pocket at an interior trial cut on a different row of the same scan. Give each turn equal weight. The last column also requires the box interval leading into the site just left of the hidden one to agree within 5 px. Negative intervals mean overlap.

| Group and turn | Double loops at matched turns | Mean loop rate inside | After spacing match, turns vs inside |
|---|---:|---:|---:|
| Triangle six ¶ | 0/4 | 14.4% | 0/4 vs 16.1% |
| Triangle six wrap | 13/16 | 72.9% | 13/16 vs 61.2% |
| Ring six ¶ | 2/2 | 50.0% | 1/1 vs 100% |
| Ring six wrap | 3/3 | 55.6% | 2/2 vs 58.3% |
| Other groups after a cup ¶ | 38/47 | 72.9% | 36/44 vs 75.0% |
| Other groups after a cup wrap | 85/97 | 81.6% | 82/92 vs 81.2% |

The four triangle stops have 0/3, 6/28, 1/9 and 3/12 interior loops. Including the stop in each set gives a four-cup chance of (4/4)(23/29)(9/10)(10/13) under independent uniform assignment within each set. This checks how much page preferences can explain. The stops include both faces of one leaf and copies may be related. The sixes' matched counts survive using recorded spaces or dropping groups with open interior divisions.

Directly match a ¶ against a wrap on the same scan with the same preceding sites. Among [12 such pairs after a cup](../../../../analysis/reading-book/evidence/close14/pairs.tsv), nine have identical endings, one fits the guess and two reverse it. Some pairs share a turn. No pair after a cup occurs on the reused reserve. Finding the predicted difference repeatedly within matched pairs on further leaves would change the judgment.

## Testing transfer

The [initial count and plan](../../../../analysis/reading-book/evidence/close14/plan.md) already used the reserve. The proposed rule of cup at ¶ and loop at wrap fits 18/21 triangle sixes across all scans, including the sole reserve case, a stop. Outside both sixes, among **all** groups after a cup on the reserve, that guess gets 3/8 stops and 16/19 wraps. Guessing from interior frequencies learned on development scans gets 5/8 and 15/19. On development, holding out each scan band, the counts are 11/58 and 119/135 from turn type against 46/58 and 115/135 from interior frequencies. This leaves a possible preference for the loop near a margin. It gives little reason to choose the cup at an entry end.

Run `python3 -B analysis/reading-book/evidence/close14/turns.py` from the repository root. [Script](../../../../analysis/reading-book/evidence/close14/turns.py) · [Scores](../../../../analysis/reading-book/evidence/close14/scores.tsv) · [All sixes at turns and matching interior target IDs](../../../../analysis/reading-book/evidence/close14/sixes.tsv). Use [edition 13](../../../../analysis/reading-book/readings.js), [straight-row filters](../../../../analysis/reading-book/evidence/hidden/predict.py) and [six scan bands](../../../../analysis/reading-book/evidence/design.md). G13 is expanded inside a single location. Require firm groups of at least three locations in one fragment, bounded by dots or assumed line edges. Pool tags and both ¶ grades. Require a comparable following line. The internal frequency guess uses no reserve or held band for training. Estimate loop frequency overall, then for length and left neighbour, then full preceding sites. At each step add ten observations at the preceding rate, starting at one half. Guess loop above one half. Matches use held-page interiors only as descriptive controls. All conclusions depend on proposed cuts and assignments.
