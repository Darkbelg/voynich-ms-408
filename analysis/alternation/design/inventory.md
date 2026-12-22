Work from your one supplied ordinary Yale colour photograph in analysis/alternation/plates. It is an unscaled crop of the full width from the top of the original and uses original coordinates. Inspect the continuous passage, including lines above and below. For an enlargement use vips crop from this photograph and save any working files only under /tmp. No prior studies, transcriptions, guide, other readers or earlier opinions.

Count manuscript body rows from the top. On illustrated pages start with the first substantial horizontal body paragraph between drawings. Do not include isolated labels or go beyond that first paragraph. Work left to right on up to its first six rows. On pages without drawings use all first six body rows. Include faint or uncertain cases.

Inventory every conspicuous high paired or returning construction made with one or more long upright strokes under a high arm, including those crossed by low writing. Describe what you see first, especially which strokes touch, the arm's return, loops or free tips and any contact with neighbouring forms. Also record what immediately follows at body height on the right, and any space or unclear join. Leave pen order, character and word boundaries open. No letter names or translations.

Save a UTF-8 TSV with one row per construction in physical row and x order. Use exactly these tab-separated headers:

    row   x   y   observation   shafts   cross   following   gap

x is the approximate horizontal position of the leftmost long shaft at body height, y the approximate centre height of neighbouring small marks, both integers in original pixels. The observation field is concise free text. For shafts record how many uprights reach the small writing level, 1, 2, other or ?. For cross record yes if an additional low bar bridging two small cups crosses the upright(s), no or ?. For following describe the nearest low ink to the right of the construction using one of these codes. A cup opens to the right.

* linked = two low cups linked across their tops, no extra mark above
* raised = as linked with an extra mark above
* separate = two or more consecutive low cups with no top bridge
* single = one cup without another immediately following
* oval = a closed round body at writing height
* other = another construction or no more writing
* ? = too uncertain

If the upright(s) cross a low pair, report the crossing under cross and describe the next ink to the right beyond that pair. For gap use tight, wide or ? compared to other gaps on the same row. Mark uncertainty willingly. Preserve ambiguities and empty-row information in brief notes after the table in a separate .md file if needed. Do not force any category to get a neat count. Only save your assigned files. Send results when complete.
