# Does one cup count predict the next?

**Keep both one and two open when a repeat is damaged.** In the [eleventh edition on f75r, line 71](../../../../../analysis/reading-book/index.html#135/135078001/0), five consecutive forms with G1 have counts 2, 2, 1, 1, 2. Each count both repeats and changes. This is a book lookup at ink 135078001–033, x411–1595 y2660–2777, without a new visual reading. [Local photograph](../../../../../images/135_75r_1006208.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006208)

Count G296 between G87 followed by G3 and the ending G64 followed by G75. Strict requires an immediately preceding G1 on each form. Pooled includes that G1 when present and counts each G87 once. All forms use one firm site per group, pooled variants, G13 expanded with multi-part sites ineligible. Require one straight, non-bad row and segment, scans 3–206 excluding PARTS and 129–130. Ignore gaps and divisions. No site may intervene between paired forms.

| Sample | Zero | One | Two | Three | Four | Equal counts | Within-scan expectation | Central 95% under exchange |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Strict | 4 | 339 | 360 | 10 | 0 | 42/85 | 43.26 | 36–51 |
| Strict reserve | 0 | 31 | 28 | 2 | 0 | 1/3 | 1 | 1–1 |
| Pooled | 7 | 604 | 540 | 20 | 0 | 105/188 | 99.54 | 89–110 |
| Pooled reserve | 0 | 53 | 47 | 3 | 0 | 3/8 | 3 | 3–3 |

Always guessing two gives 47/85 strict. Always guessing one gives 97/188 pooled. These development majorities score 1/3 and 4/8 respectively on the included reserve subset. No within-scan exchange can change either reserve score for copying. The reserve offers no independent test of the excess.

Exchange second counts within scans, fixing each side’s frequencies. Some consecutive pairs share a form. The table treats their roles separately. Keeping alternating pairs from the left removes that overlap. The exact upper-tail probabilities are .186 for strict (35/69 vs 31.95 expected) and .111 for pooled (86/154 vs 79.73). Fixing both G1 statuses in pooled disjoint pairs gives a possible lead (86 vs 75.58, .0045). Also matching ten-row blocks gives 86 vs 84.83 (.393), with only 23 pairs in blocks whose scores can change. Local usage remains a rival. Row order is only a proxy for proximity in time. These exploratory comparisons do not settle whether the count carries meaning.

Run `python3 -B analysis/reading-book/evidence/cupnumber/independent/check.py` from the root. [Code](../../../../../analysis/reading-book/evidence/cupnumber/independent/check.py) reads [book data](../../../../../analysis/reading-book/readings.js) via [model](../../../../../analysis/reading-book/evidence/model.py). [Sites with original records](../../../../../analysis/reading-book/evidence/cupnumber/independent/hits.tsv) · [All pairs](../../../../../analysis/reading-book/evidence/cupnumber/independent/pairs.tsv) · [Counts and transitions](../../../../../analysis/reading-book/evidence/cupnumber/independent/totals.tsv) · [Exact tests](../../../../../analysis/reading-book/evidence/cupnumber/independent/tests.tsv). The nodes control permutes participating forms once each within scan, preserving shared middle forms. First uses one pair per chain. Local uses rows 1–10, 11–20 and so on. Tail probabilities include ties and are unadjusted.
