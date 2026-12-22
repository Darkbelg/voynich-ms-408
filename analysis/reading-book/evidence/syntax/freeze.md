# Predictions before the reserved run

[Shared design](../../../../analysis/reading-book/evidence/design.md) · [Test code](../../../../analysis/reading-book/evidence/syntax/order.py) · [Development results](../../../../analysis/reading-book/evidence/syntax/development-scores.tsv)

These choices follow exploration on 543 proposed entries across 151 development scans. The held scans are fresh to this test only. Earlier studies of opening rows and linked cups already inspected related examples. No outcome from the reserved test has been inspected for this selection.

* Primary order test. On scans in the shared reserve, frequencies inside the first and second rows (physical locations 5–16 of each) should recover their order more than 60% of the time. This should persist below the top of a scan on unsplit rows, and with comparable widths. As a check, report the subset where the first is narrower too. Expect the first to contain more G7 and G6, the second more G3 and G4. Pooling G7 with G3, G6 with G4 and G5 with G2 should cost accuracy. No claim that these are equivalent signs.
* Primary pairing test. Pair the opening and closing samples (same positions) of neighbouring entries, matching changes learned on other scans. Development gave 128 wins, 1 tie, 96 losses. Tentatively expect more successes than failures. Also show direct matching without training. Neither case establishes a general dependency without replication across pages.
* Controls. Expect no reliable ordering by frequency when shifting the opening test down one line or fitting to the second and penultimate rows. Edge and later windows, pair order residuals against shuffled frequencies, raw width, identity and other role combinations are comparisons. Give ties half credit and show both pair-weighted and scan-weighted rates. Scores are descriptive. Cases share scans and neighbouring pairs overlap.

SHA-256 recorded before the check

```text
956765131347fb044d5fe4e70766b6060f968c530db475054a2e7feca78f8158  order.py
4e8566d76d8ba2153c4ce8e268f65d95a388aea8ee20b1351561687d1d3977fa  ../../readings.js
```
