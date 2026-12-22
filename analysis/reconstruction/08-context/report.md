# Does distant writing help? · Development v1 · 17 December 2026

**I found no reliable improvement from adding the farther ink.** The nearest three cells alone gave the lowest average prediction error in the primary comparison. Adding the next three to the layout model made its error slightly worse in both directions. This is a result for a short physical interval, an upper-band stroke and a particular visual summary. It leaves longer-range structure open.

## What the ink shows

On [f107r, scan 191](../../../images/191_107r_1006262.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006262)), two sites sit on the same row. The [continuous crop](example-10.png) covers x840–1400, y1490–1713. Blue ticks added after scoring mark the two widths. At 010 a near-vertical stroke reaches up into the scored band, beside another upright. At 104 the dark horizontal and rising strokes near the body leave the upper band clear. Both readers saw body ink at both sites. Distant reduced the estimated chance of upper ink from .452 to .305 at 010, making an error worse. At 104 it reduced .533 to .506, a small improvement.

![Two windows on the same row of f107r](example-10.png)

A useful counterexample is [f104r, scan 185](../../../images/185_104r_1006256.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006256)). At [013](example-13.png) a high curve returns toward the body. Distant raised Layout’s .671 to .773. At [015](example-15.png) low turns sit under a clear band, yet Distant raised .636 to .723. At [130](example-130.png) a small return at the right boundary drew opposite upper votes. It stays unresolved. Examples were chosen after scoring to show both outcomes. The [first blind sheet](blind/0.png) includes 010, 013 and 015. [Sheet 2](blind/2.png) includes 104 and [sheet 3](blind/3.png) includes 130.

| Site | TIFF centre x,y | Scored x interval | Left, right axis y | Upper votes |
|---|---|---|---|---|
|010|980,1596|970–990|1595,1598|Y Y|
|104|1260,1591|1250–1270|1594,1588|N N|
|013|980,1588|970–990|1587,1588|Y Y|
|015|980,569|970–990|572,566|N N|
|130|1540,3072|1530–1550|3072,3073|N Y|

Coordinates are half-open in original TIFF pixels. At these sites w = 20. Axis heights are at x centre ±20. The upper band lies 10–20 pixels above their linear interpolation. [Map](map.csv), [sources](sources.md), [votes A](roles/02.csv), [votes B](roles/06.csv), [joint labels](labels.csv) and [held-out probabilities](held-out.csv) trace all cases. These are two AI judgments of the same pixels. They provide no independent physical corroboration.

## Development comparison

One isolation group was held out at a time. Training used all concordant upper outcomes outside that group. Mean squared probability error weights groups equally, lower is better. These are development diagnostics with overlapping training sets. Exact sign tails describe the registered comparison and have limited inferential force under dependence.

| Comparison | Sites | Nearest | Layout | Distant | Copy | Shuffle |
|---|---:|---:|---:|---:|---:|---:|
|Increasing x|222|.23988|.24699|.24789|.25143|.25528|
|Decreasing x|222|.24615|.24616|.24681|.25474|.25286|
|Body present, increasing|171|.24265|.24942|.25093|.25334|.25791|
|Closest tenth excluded, increasing|198|.24041|.24726|.24859|.25016|.25511|
|Shifted cuts, increasing|222|.24394|.25268|.25382|.25441|.26182|
|Shifted cuts, decreasing|222|.24775|.24921|.24504|.25412|.26014|

The intercept alone scored .25316 on the main sites. Distant won 12 groups against Layout, lost 11 (p = .500), won 15 against Copy, lost 8 (p = .105), and won 14 against Shuffle, lost 9 (p = .202). No ties. Against Nearest it won just 9. [All contrasts and signs](summary.csv) · [group denominators and differences](groups.csv) · [site losses](losses.csv).

The strongest competing reading comes from the shifted reverse comparison. Distant beat Shuffle in 18 of 23 groups (p = .0053), while it beat Layout in 13 (p = .339). Replacing a distant patch also interrupts continuity of darkness, slope or illustration across the row. This effect could survive without extra information about the concealed stroke beyond local context. An isolated result beating all primary controls and the nearest-only predictor, stable on body-present sites and under changed cuts, would change my assessment.

## Coverage, exclusions and uncertainty

The [advance design](protocol.md) fixed the target and comparisons. I operationalized comparable horizontal coverage using two v1 formats with coarse continuous passage limits. [Survey boxes](../02-plants/coverage.csv) with zero known whole main rows unvisited gave 14 groups. [Dense-row envelopes](../06-text/coverage.csv) gave nine. I used the lower scan on simple two-view development groups only. Possible overlaps on 75, 77 and 93 were excluded, along with multi-view groups including 99–102 and 177–184. No 186, and x below 150 was excluded on 191. These coverage formats can contain gaps and do not certify every pixel was examined previously. Coarse envelope boundaries may inherit earlier choices. The selection narrows what can be generalized.

I did not treat rough opening bands, wheel paths, fold tiles or label survey bands as continuous horizontal passages. Their traversal, possible prior cues and excluded edges differ. [Release notes](../coordination/development-v1.md) and [source checks](sources.md) document why. The [opening](../01-opening/report.md) uses preceding gaps toward increasing x, with separate probes. [Plants](../02-plants/report.md) uses following gaps, including the [rejected strip on 97](../02-plants/gap-strips.csv) only in the audit. [Wheels](../03-wheels/gaps.md) uses following gaps even on vertical paths, with [navigation cues](../03-wheels/exposure.md). [Foldouts](../04-foldouts/gaps.md) uses preceding along the path and has [duplicate edges](../04-foldouts/folds.md). [Labels](../05-labels/gaps.csv) has preceding for 04/08 and following for others. [End matter](../06-text/handoff.md) uses preceding and includes reconstructed and disputed values. No reader gap, description, span geometry, mark label or traversal field entered any feature. No earlier transcription or later supplement was used.

From 1,143 [masked peak pairs](candidates.csv), 80 were rejected for unclear continuity, 40 for overlapping centre crops and 655 fell after the group cap. The [decisions](decisions.csv) and [map lock](localization.sha256) preceded centre access. The locator inspected paired near flanks with guides, vertically trimmed to ±1.5w. One development tile, candidate 1115 (174 on scan 205), fell beyond the displayed portion of the last contact sheet. It entered on the masked automatic rule alone. I checked its [masked flanks](loc/view20-1.png) after scoring and retained the frozen selection. Both sides show aligned strokes. The validator uses separate files per candidate to avoid sheet clipping. Manual continuity judgments and automatic peak preferences for darker, aligned rows limit repeatability. Original w was 20 or 22. Far cells therefore span 80–140 or 88–154 pixels from the centre. They could sample a neighbouring row or illustration on curved or interrupted passages. Neither the cell statistic nor the binary target identifies signs.

Of 368 sites, 111 had two upper yes votes, 111 two no votes, 143 at least one uncertain vote and three directly conflicting votes (069, 130, 132). No replacements. Every main site had donors in both directions. Two shifted sites lacked a donor on one side, both already unresolved. Scored counts ranged from 6 to 14 per group. Only 171 scored sites also had two body yes votes. Clearer cases can be systematically different. [Near-match flags](distances.csv) removed 36 recipients, 24 scored, leaving donors fixed. No exact feature duplicates appeared. Similarity of these coarse measurements cannot exclude copying.

## Reproducibility and boundaries

[Role ledger](ledger.md) · [locked evaluator handoff](predictions.md) · [input digests](inputs.sha256) · [frozen package](frozen.sha256). NumPy emitted divide-by-zero, overflow and invalid-value warnings in matrix products during fitting. An [independent direct-sum and Cholesky audit](arithmetic.py) checked all 19,602 probabilities and final coefficients. [Largest discrepancies](arithmetic.txt) were below 4 × 10⁻¹¹. The [workflow exercise](smoke.txt) used development scan 61 and synthetic votes with source authorization stubbed. No reserve site, judgment or test prediction was accessed. The independent evaluator must attest the register before test judging. This development result establishes neither absence of structure nor a language, a reading direction or a meaning.
