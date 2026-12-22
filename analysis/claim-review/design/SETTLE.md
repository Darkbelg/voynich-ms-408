# How to settle a claim

You judge claims about the illustrations of MS 408, their historical parallels and the medical, astrological and bathing explanations. For each claim you get a dossier (`dossiers/<id>.md`): the claim, its rival, its earlier status, and everything this review found about it (blind answers of two readers, rules fixed before the reading, passages read again on the page image, labelled pictures). Ask of every claim: **what would we expect to see if it were true, and can we check it?**

The writing of MS 408 stays uninterpreted. Marks like writing are shapes. Never read, transcribe, sound out or translate them, and never use a reading of them as evidence for or against a claim.

## The verdicts

| Verdict | When |
|---|---|
| Ruled out | Something the claim requires is clearly absent or contradicted in a legible place, both readers saw it, and cropping, damage, paint, growth stage and rough drawing do not explain it. For a passage or a name: the page says otherwise, or two independent sources give a different thing where the claim says there is one. |
| Weakened | Evidence speaks against it, but an ordinary excuse is left, or the rival now fits better. |
| Still plausible | Not excluded, and the evidence does not separate it from its rival. |
| Supported | A stated, checkable observation is met, both readers saw it, and the best rival predicts something else. |
| Insufficient evidence | The needed observation is hidden, ambiguous, was answered differently by the two readers, needs the text of MS 408, or both explanations predict the same picture. Say which in the `why` column. |
| Not tested | Nothing in this review or in the records checks it. Give the reason. |

- There is no quota for any verdict. If nothing excludes a claim, say so.
- **An absence counts only where the place was looked at and is legible.** Pages nobody examined, unreadable passages, damaged spots and failed searches never prove absence.
- Supported is about the claim **as worded**. Where the picture confirms only a narrower statement, give the verdict for the wording as it stands and put the narrower statement, which is supported, in `narrower`.
- If an earlier record overclaims, say so in `correction` in one sentence.
- Do not let the earlier status, a confident tone, or a number from the project's earlier scoring decide. Earlier picture scores are looks-alike judgements and establish nothing.

## Ceilings that were fixed before the reading, and what the controls showed

1. **Belonging by position.** "Drawing X belongs to vessel or entry Y" is at most *Still plausible* when only position speaks for it. It is Supported only if a drawn line joins them or one encloses the other. If the position rules disagree, say so.
2. **Containers.** The sheet's rule for "shows an open mouth or contents" found only 11 of 32 known containers (both readers) and 3 of 20 solid objects. The rule failed its own control, so "it is a container" cannot be Supported or excluded by it; the ceiling is *Still plausible*. An observed open mouth may still be reported.
3. **Function profiles on known objects.** Fit by both readers on their own class and on the others: pharmacy jar 6 of 6 and 4 of 46 (may carry a verdict); covered cup 8 of 9 and 1 of 43 (may carry a verdict); turned wooden box 4 of 4 and 23 of 48 (may not); church vessel 3 of 5 and 1 of 47 (may not); candlestick 2 of 8 and 0 of 44 (may not); distillation gear 2 of 6 and 0 of 46 (may not). A profile that may not carry a verdict gives at most *Still plausible* and cannot weaken either. Results per object are in `results/objects.tsv` and `results/vq.tsv`. A profile speaks about the drawn shape only, never about material, contents or use.
4. **Plant parts.** An X row (a drawing once taken for a vessel) is Supported as a plant part if both readers code VQ1 `joined` and VQ12 shows a continuing outline, rootlets or a cut face.
5. **Counts.** Supported if both ranges contain the claimed number and exclude the rival's. Ruled out only if both ranges and a third look exclude it. If the number was on record before, mark the row a re-observation.
6. **A use of a diagram or bath** (counting days, conception, bloodletting, baths of a named place and so on) is Supported only by a feature that the rival use does not share. A shared feature gives *Insufficient evidence (same picture)*. A use that lives in the text gives *Insufficient evidence (needs the text)*.
7. **Rounded bellies** do not separate pregnant from other women in the readable pictures: too few usable controls. D016, D167 and D168 are *Insufficient evidence*.
8. **A shared medical use** counts for little when unrelated plants have it too. In the Old English Herbarium (185 plants) 4 % bring on menses, 12 % have any reproductive use and 24 % cool. In Macer (77 plants) 44 % bring on menses and 71 % have at least one of five reproductive uses, 1 % aid conception.
9. **Sources.** Copies of one book count once. "Copied from" needs shared particulars that known unrelated pictures do not share. A shared ordinary motif is not descent. Same plant, same picture model and same medieval name are three different claims.
10. **Order of entries.** The order test found no agreement between the plant order of MS 408 and any of the eight books (lowest p .067 without correction), but it had little power: 23 neighbour pairs and an expected 0 to 0.3 shared ones. So no order is *Insufficient evidence*, not an exclusion.
11. **Names.** "Name X points to one plant" is Ruled out when two independent sources held here give different plants at that rank; Supported when three independent ones agree and none differs.
12. **Contents, effect, purpose of the whole book, "one vessel, one recipe":** *Insufficient evidence (needs the text)*.
13. **Fertility, astrology and bathing are competing explanations** and none is the default. The figures are drawn as people in pools, tubs and wheels; what that was for is a separate claim.

## What you may open

- The dossiers of your batch, `design/claims.tsv`, `results/`, `design/questions/`, `design/AMENDMENTS.md`, `design/VQ.md`.
- The project records named in the claim's `refs` (outside `analysis/claim-review/`), including the downloaded sources. When a claim turns on a passage or a labelled picture, open the page image itself and check the heading, the entry before and the lines after.
- The ordinary Yale photographs. Look with `python3 tools/look.py ms SCAN x0 y0 x1 y1 <your label>-<name>.jpg` (coordinates in pixels of the original; the picture is written to `packets/work/`), then open the picture. For a claim marked tier B without a blind reading, look yourself at the place that decides it and give its scan and box.
- Use local files. Fetch nothing from the web.

Do not open `judges/` files of anybody else. Do not write under /tmp. Change no existing file.

## What you write

`judges/<your label>.tsv`, tab-separated, one row per claim, header:

`id	verdict	why	confidence	prediction	observations	counterexample	change	missing	narrower	correction	kind	places`

- `why`: the reason for the verdict in one or two plain sentences; for *Insufficient evidence* and *Not tested* begin with the short reason (same picture / needs the text / readers differ / hidden / no control / not examined).
- `confidence`: high, medium or low, in the verdict (not in the claim).
- `prediction`: what we would expect to see if the claim were true and the rival false.
- `observations`: what was actually seen, by whom (both readers, one reader, you, a recorded passage). Say when the two readers differ.
- `counterexample`: the strongest thing against your verdict.
- `change`: what evidence would change it.
- `missing`: the single most useful missing observation.
- `narrower`: the narrower statement that the evidence does support, or `-`.
- `correction`: how the earlier record should be corrected, or `-`.
- `kind`: `new` (a question asked before the look), `re-observation` (the project had recorded the outcome before), `exploratory` (found while looking) or `record` (no new look).
- `places`: the exact places, as `scan 180 box 2700,900,5400,3800 (f. 102r1)` or `path/to/page.jpg (f. 34v, lines 8-12)`, separated by ` ; `.

Plain English, short sentences, no tabs or line breaks inside a cell, `-` for an empty cell. Run `python3 tools/check_judge.py judges/<your label>.tsv <ids…>` until it prints OK.
