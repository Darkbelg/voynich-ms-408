# When agreement is created by normalization

The two successful predictions at f49r.15 test one simplified spelling twice. They cannot establish that the final group and the ending immediately before it carry the same signs.

[Zandbergen–Landini 3b](../../../handoff/sources/ZL3b-n.txt) ([original](https://www.voynich.nu/data/ZL3b-n.txt)) identifies an EVMT update in Eva-. [Takahashi 2a](../../../handoff/sources/IT2a-n.txt) ([original](https://www.voynich.nu/data/IT2a-n.txt)) identifies an extraction from `LSI_ivtff_0d.txt` in EvaT (both headers, lines 1–3). Distinct editorial histories allow a check on spelling sensitivity. Both encode the same manuscript through EVA conventions. The headers establish neither copying between editors nor independent discovery of the sign boundaries.

| Locus | ZL ending and file line | IT ending and file line |
|---|---|---|
| f49r.14 | `otol.daiin` 2114 | `otol.daiin` 1297 |
| f49r.15 | `dchodaiin.da'iin` 2115 | `dchodaiin.daiin` 1298 |
| f2r.10 | `saiin.e'a'iin` 96 | `saiin.saiin` 55 |

[analysis/aiin/compare.py](../../aiin/compare.py), lines 18–22, 30–35 and 45–54, strips comments, braces and apostrophes before testing doubtful spaces. Bracketed alternatives become `?` and affected pairs drop out. Even “firm” mode therefore turns ZL’s final `da'iin` into the `daiin` predicted after final `n`. See [analysis/aiin/occurrences.csv](../../aiin/occurrences.csv), lines 322–323 and 1177–1178. Agreement on the previous row already existed. At f2r.10 the difference survives as `eaiin` versus `saiin`. Neither ending qualifies for this prediction test.

[Earlier observations](../../ink/observations.csv), lines 43–48, locate a possible extra arch at [f49r](https://collections.library.yale.edu/download/tiff/1006170) (1386,2445,159,84) and a clearer one at [f2r](https://collections.library.yale.edu/download/tiff/1006078) (2210,2563,160,81), in original pixels (x,y,width,height). These selected examples cannot make an apostrophe a reliable arch detector.

On fresh continuous passages, have readers blind to both editions record opening arches and terminal returns separately. Compare similar returns at matched line positions. If arch presence predicts different neighbours on held-out pages, retain it as a candidate reading distinction. If it tracks return shape alone, a variable flourish remains plausible. Neither outcome supplies a translation.
