# Can the 17 herbal faces support a label exchange?

**No exchange is available for either recorded picture trait under this whole-group rule.** We lack even the pair of differently rated leaves needed to fit the proposed contrast. Nothing here identifies a referent or rules out a formula elsewhere. This is a retrospective feasibility check of the [historical proposal, line 33](../../04-historical/report.md), using editorial strings throughout. No new visual reading, masked test or comparison against neighbouring margins took place.

## Before looking for a formula

The 18 [s128 assignments](../../../plant-precedents/jon/record/tools/s128_p72_label_partner.py) ([thisisntjon, lines 106–125](https://github.com/thisisntjon/voynich/blob/50bf29c733a31eb5b6d17c064131e3479c9060ed/record/tools/s128_p72_label_partner.py#L106-L125)) give [17 targets on 15 numbered leaves](faces.csv). P26/P31 share f96v, P23/P24 use both sides of f87, and f90v1/v2 share f90. P28/P29 reuse the same source inscription on separate targets. If each source locus is itself a subject class, only f99v.28 gets two destination leaves. No second class can support the same split. Even those two destinations could be rivals.

For a real alternative I used Bouchard's previously recorded **target** picture ratings, independent of this string search. These are proxies for classes, without evidence that the source inscriptions refer to these traits. Study 138 had two AI readers for each region. Only their definite agreements count, retaining all available faces and counting support once per leaf. This extends beyond Bouchard's primary one-face sample. See [protocol](../../../bouchard-overlap/originals/research/2026-12-15-feuilles-et-ombelles/PROTOCOLE.md) ([original, lines 19–21 and 28](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/research/2026-12-15-feuilles-et-ombelles/PROTOCOLE.md#L19-L28)) and [votes](../../../bouchard-overlap/originals/research/2026-12-15-feuilles-et-ombelles/resultats/yale_lectures.csv) ([original](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/research/2026-12-15-feuilles-et-ombelles/resultats/yale_lectures.csv), rows in faces.csv).

* Repeated fine foliage divisions (D) occur on f36 alone against nine leaves without them (S). A new D leaf for testing is impossible here.
* Fan of distinct terminals (U) has f23 and f87, against seven other visible tips (N), only three N in the same 1A hand and variety group. Even with perfect attachments and text coverage, fitting one U and one N leaves at most **one disjoint U/N exchange**. Unknowns stay unknown, including both unrated f90 panels.

## Count the opportunities

Take a complete group X, predict the immediately following Y, then predict a different later group for each class. A fit needs X Y on two distinct leaves of opposite classes with different later answers at a common offset. A test needs X and room for both answers on two other leaves, one per class, even if Y fails there. [Exchanges](exchanges.csv) is empty apart from its header. The [counts](results.csv) show where this stops.

| Edition, doubtful gaps | Distinct X on ≥4 leaves anywhere | X Y on ≥2 leaves | Also a third group on ≥2 leaves | Fits for either trait |
|---|---:|---:|---:|---:|
| ZL split | 46 | 7 | 3 | 0 |
| ZL joined | 39 | 5 | 2 | 0 |
| IT either | 45 | 7 | 3 | 0 |

No line or paragraph starts with an X Y recurring at that position on another leaf. Anywhere in the line, **two leaves is the maximum per X Y**, even without requiring a third group or any picture ratings. Longer adjacent whole-group formulas inherit this ceiling. That excludes perfect repetition on two fit and two test leaves. An imperfect rule could in principle succeed with fewer repeats.

For example, ZL f18v.9 and f44r.9 have `qotchy.qokchy` followed by `ytol` and `qokyd`. But f18v lacks a tip rating and f44r a foliage rating. The same lead-in already continues with `qokay` on f18v.4. See [all ten triggers, rows 39–48](candidates.csv) and ZL lines 780, 785, 1894. IT lines 465, 470, 1163 give another division at the f44r ending.

## What if the gaps are wrong?

Allow starts anywhere, delete every dot and comma, and count common strings regardless of the split between X and Y. The [longest run on four leaves](joined.csv) is nine transcription characters in ZL and eight in IT. Even cherry-picking occurrences, no string of seven or more admits two different **immediate next characters** twice each on four leaves according to either trait. This bound concerns that single next position.

At six, both editions offer one seductive exception. After `daiinc`, choose `t` for U and `h` for N. The U cases f23r.3 and f87r.5 work, but f23r.2 has `h` and f87v.1 has `p`. The rated N occurrences all come from 2B or 5B, the U occurrences from 1A. No exchange within the same hand and variety is possible. The split also cuts through proposed groups such as `ctheey`. See [all cases, rows 1911–1928 and 4316–4337](joined-cases.csv), [raw lines](lines.csv) ZL 964–965, 5647, 5668 and IT 582–583, 3661, 3674. These are two encodings of the same writing.

## Reproduction

Run `python3 census.py` here. [Code](census.py) reads the archived assignment list as text and takes 215 P0 rows per edition on the specified faces from [ZL3b](../../../../handoff/sources/ZL3b-n.txt) ([original](https://www.voynich.nu/data/ZL3b-n.txt)) and [IT2a](../../../../handoff/sources/IT2a-n.txt) ([original](https://www.voynich.nu/data/IT2a-n.txt)). [Source register](../../03-plants/sources.csv) rows 58, 79–80 and [Bouchard register](../../../bouchard-overlap/sources.csv) rows 7258, 7275 record versions and hashes. No archived code ran.

Whole groups allow lowercase letters and apostrophes. Dots divide groups. Commas always divide or always join within a run. Interruptions, other markup, uncertain groups and line breaks break runs. Joined character searches retain legible flanks of damaged groups. Original markup stays in lines.csv. Positions give locus, edition line, then numbered segment and group or joined character, all one-based. Candidate rows include alternative continuations for every recurring pair. Offsets count from X, with Y at 1. Free allows any later position to favour a match. Columns ending in 2 or 4 count types reaching that many leaves. Different and fit count possible training pairs. Perfect counts possible four-leaf exact matches, granting arbitrary classes unless a trait is specified. These ceilings assume no margin, hand, uniqueness or attachment restrictions.
