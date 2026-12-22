# How we revisit the question marks

**Coordinator’s instructions.** Continue from the existing [visual book](../index.html). Our first question is whether the ink at each unresolved location supports a reproducible outline. A clearer outline lets us compare a longer sequence across pages. It does not tell us how many letters it contains, where a word ends or what it means.

The current key uses the dictionary’s G3 tip descriptions. The [definitions used during the original review](late-guide/record/definitions.tsv) and [checksums](late-guide/record/guide.sha256) are preserved separately. The comparison photographs and reader decisions are unchanged.

## Current state

All 7,746 original question marks have been reviewed. The [book](../index.html) shows 4,315 new outline readings and 2,841 remaining questions. The [scope inventory](scope/README.md) gives reasons for setting aside 590 original questions and the separate, previously labelled G87 visible through the hole on f116v. Run `python3 review/audit.py --complete` from the visual book directory to check the original IDs against all three outcomes. No reader agreement is a translation.

The [pilot on f1v through f2v](pilot/README.md) is complete. Its [comparison](pilot/compare.tsv) retains all 49 locations, including controls. Four decisions are in the book. Keep the 25 remaining questions for a follow-up with new evidence. The separate [f114v](../114v/README.md) and [f115r](../115r/README.md) studies also have their own decisions. Do not feed any of those results to a fresh reader.

See the [batch log](progress.md), [unreadable ink](unreadable.md) and [current queue](queue.tsv). The queue counts each visible question mark once in the default view. Use the reviewed and condition columns together. A completed review can leave a question open.

**Starting counts on 19 December 2026** · Before the pilot, 7,746 question marks were visible across 203 scans. Of those, 7,079 were held in the leaf register. The pilot left 7,742 in 5,125 runs, comprising 7,075 held locations, 56 signs or combinations already in the wider dictionary, 38 features and 573 locations outside the leaf register. At that point 25 had pilot observations and eight had page-specific reviews, leaving 7,709 to examine. Of 818 locations meeting the first-pass rule, eight were already reviewed in the pilot. This filter favours less ambiguous surroundings. Check continuous passages with multiple gaps separately before generalizing from it.

## Reviewing the 112 single gaps

[Open the review](index.html) or select **Review the single gaps** in the book’s folio menu. These cases come from the [450 shared proposals](shortlist.tsv). The [selection rules](progress.md#single-gaps-worth-revisiting) designate the first 112 for inspection. Each could complete one indexed sequence. Only one proposal has two firm votes. The reader opinions remain separate from any decision you make.

The enlarged detail uses the original orientation. The small page locates the ink. For curved text, the lower strip follows the estimated baseline. Use **Turn 180°** to check the opposite direction. **View in book** pins the mark with its existing notes. To make an independent judgment, look at the ink before opening those notes.

The row under the strip shows the visual book’s signs and G numbers for the same indexed line. Each sits below the centre of its ink box. Crowded signs stagger vertically. Select one to inspect it in the book. The orange **?** labelled **Gap** is the current target. Other question marks can belong to nearby sequences. Turning the photograph reverses the positions of the labels. The row preserves the book’s default display, including separate G13 slants.

The **Sign key** shows all 21 entries from the [review guide](late-guide/examples.tsv), including the two G9 tip variants. Hover or focus for an outline. Pick a photograph to enter a group. Check **Add parts** or hold Shift while selecting to append signs in order. The larger examples under **Your reading** show your draft, including repeated parts. Click a draft image to remove that part. The gap stays visible in the book’s row while you try different readings.

Press **R** or **Show readings** to reveal the proposal and the reason it stayed open. Brackets preserve a reader’s reservations. The comparison images come from the [guide](late-guide/examples.tsv). The first example represents the proposed group. The others show other components or comparison groups from the notes or guide. They do not represent additional votes. Select a thumbnail for its definition. The 112 targets are excluded from the guide examples. At [ink 194](index.html#194) compare the way the curve meets the foot with G63, G296 and G9. At [158014008](index.html#158014008) check the position on the first ring before comparing the upright.

Use the proposed group or enter a different one. A plus sign separates distinct visible parts. To keep the location open, mark damage or flag a duplicate, select the appropriate decision and put any alternatives in the note. **Save and next** records one choice in this browser under the ink number. **Skip** and the arrow keys move without saving. **Next unreviewed** finds the next location without a saved choice. **Export choices** downloads a JSON copy for comparison with the book. Browser storage for local files can be lost when moving the project or changing profiles. The review does not modify the transcription.

After an independent reading, [compare repeated sequences on other leaves](gap-test/index.html). The [masked test and location tables](gap-test/README.md) show how often a single matching group reproduces a known label, and what changes when the gap can contain several signs.

Run `python3 review/shortlist.py --write --photos` from the visual book directory to refresh the list, browser records and lossless 440 × 300 pixel windows. The script checks the source hashes before cropping with libvips. It records the original coordinates and uses the existing colour plates for the page and context. If a lossless close-up is missing, the page displays the plate with a warning. Without flags the script checks the list and the browser records. Run `python3 review/check_shortlist.py google-chrome-stable` to test navigation, examples, saved choices and links in disposable profiles.

## What a question mark means

The original index category stays in `kind` and `original`. The current assessment goes in `condition`. A question mark need not stand for a single missing sign. Click the mark in the book for the assessment and inspect the [editorial notes](open.tsv) or the relevant line edition.

| Condition | When to use it |
| --- | --- |
| Unreviewed | No recorded second look. Legibility is unknown. |
| Pending decision | Readers have finished. The coordinator still needs to decide or rebuild. |
| Unreadable | Too little survives to trace the outline reliably. Keep the location and any clues. |
| Partly unreadable | Some contour can be followed, but a missing or obscured part matters. Record which part. A tentative group can coexist with damage in a line edition. |
| Unclassified | Visible form, undecided group or division. Record the closest candidates and what would distinguish them. |
| Uncertain mark | The trace may be a stain, hole, illustration or a mark on another sheet. Even its status as writing is open. |
| Outside main text | A distinct marginal or other separate entry. Preserve it for comparison in its own context. |
| Diagram feature | Part of a figure whose relation to the writing must be studied in context. |

![Examples showing different reasons to accept or withhold a reading](examples.png)

The orange line indicates the indexed width. In the top row compare the gap between the cups, a doubtful bridge and a shared bar. Below, compare lost joins, a missing right edge and a visible hook with an unusual foot. [Sources and locations](progress.md#examples) give the original pixels.

## Before grouping a mark

Check its position on the full leaf. Does the writing continue along a line or an arc? Is the ink on an exposed adjacent leaf, a drawing, binding, separate inscription or a discoloured patch? Compare the nearby full lines and, where useful, the facing photograph. The [edge screen](scope/README.md) demonstrates why distance alone is insufficient. Give readers the location and surrounding image together with the illustrated dictionary. Check the [independent edge reports](scope/edgesa.tsv) and [second report](scope/edgesb.tsv) after both readings.

Use [scope/locations.tsv](scope/locations.tsv) for documented exclusions by ink number. The builder checks the original box, group, run and prior assessment. Never infer an exclusion from the whole page, a particular group number, proximity to a drawing or a language guess. Retain the original notes and checks for prior reviews. Inspect the twelve central month labels independently of the circular writing. On f116v preserve the two body-like groups at the start of the final line. Check whether a hole exposes the next leaf, as on [f82r](scope/hole.png). A box can also duplicate a high loop already numbered in the next row. Set it aside only when there is no separate trace. Record the owner in both the review note and the separate inventory. Recheck with `python3 review/scope/check.py` from the book directory.

## 1. Freeze the selection before interpreting it

1. Rebuild the [queue](queue.tsv) from the current display. Run `python3 review/make_queue.py` from `analysis/parallel`. Retain the selected rows, the mixed reader list and a private answer key in a new batch directory. Record the date, guide version or file hashes, selection rule, controls and any exceptions. The queue is regenerated. Keep decisions and observations elsewhere.
2. Count each visible question mark once. A display question mark can mean a group outside the short key, a feature, a location outside the leaf register or ink the index held aside. Keep those categories separate. A second photograph can show the same ink. Check the original before treating examples as independent.
3. Start with held ink where one answer might complete a run. Require the original status `unresolved sign`, exactly one visible `?`, at least one other indexed member, all members present on the page and neither boundary marked `possible`. Exclude features, spans and tentative neighbours. Line starts and ends qualify. Preserve the gap flags, including `^`. An indexed run is a convenient location, never a presumed word.
4. Return to uncertain boundaries, multiple gaps and isolated marks in later passes. Revisit the other categories on their own terms. Check a rare group against the wider dictionary before adding a new one. Do not force ornaments, foliation or lost ink into the short key.
5. Mix in previously labelled neighbours from the same runs, sampled without replacement using seed 408 plus the scan number. Set the sample size before reading. Keep their identities and labels hidden. Check the [guide examples](../../dictionary/10-review/visual/reader-guide/examples.tsv) for reused ink, including duplicate photographs. Remove any revealing guide panels and references from the copy for this batch.

**Scans 159–206.** From the first reading, supply the [revised key](late-guide/key.png) and [definitions](late-guide/definitions.tsv) with the original [variants](../../dictionary/10-review/visual/reader-guide/variants.png). The four G10 photographs were targets and a G799 was a control. The alternate key uses earlier examples of the same shapes and omits the original group column, which identified one G10 target. The original guide stays intact. The [example list](late-guide/examples.tsv) and [digests](late-guide/guide.sha256) document the substitution. Use `python3 review/late_guide.py` to check the whole crop of each photograph against every target and control on these scans. Add `--write` to regenerate the key.

From `analysis/parallel`, the command below produced the f1r packet. Use a new directory under `review/` for each later packet. Choose a control count that fits the eligible pool. The script refuses to overwrite a batch. It reads the live viewer data and leaves the photographs untouched.

```sh
python3 review/make_queue.py --packet 3 --controls 12 --out review/f1r
python3 review/make_queue.py --packet 7 8 9 10 11 12 --scope all --controls 2 4 3 3 2 2 --out review/f3r-5v
```

Keep `selection.tsv` and `private.tsv` with the coordinator. Give each reader `locations.tsv` together with the definitions and example sheets. The default filter on [queue.tsv](queue.tsv) is `first_pass = 1` with a blank `reviewed` field. Use `--scope all` for every outstanding location on the selected scans, including those outside the register. Use `other` for non-priority main lines and `margin` for segments above 900. Specify one control count per scan. Zero is allowed only when the selected runs have no eligible control. Do not mix the same target into overlapping active packets.

For a foldout, keep the full colour scan available. Select by the view containing the centre of each box. The [nine rings](../rings/README.md) include overlapping context. Record each mark in just one list. For scan 158 the option `--ring 1` through `--ring 9` restricts a packet to one view. Ask both readers to estimate direction from the surrounding inscription before they see the angle in the index. Check the reverse when uncertain. Record changes to the strip separately from the original rotation and order. The [ring check](ring_views.py) reconstructs the frozen mixed lists and verifies all nine views.

## 2. Get two independent readings

Use two fresh contexts per passage. From the start, give both readers the mixed list of local TIFF paths, ink numbers and original pixel rectangles together with [definitions.tsv](../../dictionary/10-review/visual/reader-guide/definitions.tsv), [key.png](../../dictionary/10-review/visual/reader-guide/key.png) and [variants.png](../../dictionary/10-review/visual/reader-guide/variants.png). For scans 159–206 substitute the revised key and definitions described above. Keep the private answer key, queue, prior readings of the targets and the other reader’s files out of the assignment.

**Instruction to each reader**

> Open the supplied definitions and both labelled photographic sheets. Use them as you inspect each ordinary Yale colour scan. Look at the continuous passage with neighbouring rows and illustrations visible, then compare each target with the examples. The box can cut through a stroke or contain the end of another. Identify which strokes belong to the target and which belong to its neighbours.
>
> In the same pass, record every ID in order in two tab-separated files. In the first, use `ink` and `observation` for curves, slants, feet, contacts, gaps, raised marks, damage and uncertain joins. Mention a possible stroke from the row above or below. In the second, use `ink`, `reading` and `note`. Give the closest outline and the feature that separates it from its nearest rival. Use `G2` for a supported reading, `[G2]` for a tentative one, `+` between visible parts and `?` for an open case. State when two numbers may cover the same stroke.

The two files preserve the existing comparison format. Record a missing classification separately from an observed `?`.

## 3. Decide from the photograph

As in the [f1r packet](f1r/compare.tsv), save the two readers’ files as `1-raw.tsv`, `1-read.tsv`, `2-raw.tsv` and `2-read.tsv` in the batch directory. Once both readers have saved their files, run `python3 review/compare.py review/f1r` from `analysis/parallel`, substituting the new folder. The resulting `compare.tsv` keeps the control key and each reader’s exact answer. Regenerating the queue marks those targets as reviewed even when they remain open.

- Check both files for duplicate or omitted IDs. Compare the descriptions before the group names. Unblind only after both readings have been saved. Separate exact agreement, agreement with reservations, different shapes or divisions, and cases where both left the ink open. Retain the brackets and the order of parts. For the comparison of group names only, ignore square brackets and spaces around `+`. The saved answers retain both. Keep a later correction in a separate file as in the [f8r recheck](f8r-27/2-recheck.tsv).
- Score controls separately against the prior display. Inspect disagreements even if the old label looks familiar. A recurring problem with one join or group warrants a targeted check of assigned examples on fresh pages. A single disagreement does not warrant replacing the whole transcription. Shared guide images can produce shared mistakes.
- A shape missing from the guide can leave both readers unsure. Once their files are saved, compare with the wider dictionary and examples on other pages. Mix likely matches with counterexamples and give new readers the illustrated guide alongside the photographs and locations. Keep these tests separate from the packet totals. See the [G63 comparison](controls/curves/README.md), including the [earlier assessment](controls/curves/earlier.tsv), and the [G57 and G87 controls](controls/feet/README.md).
- The coordinator reopens the ordinary scan in context. Record the strongest alternative and the visible detail that decides it or would settle it later. Check whether a line continues into the neighbour, crosses a bar, belongs to an illustration or has been counted twice. Test variants on other pages. Keep tip observations such as G9a and G9b under the parent when the distinction remains open.
- Publish a firm reading only when the photograph supports it. Agreement alone is insufficient. Preserve tentative proposals with brackets in the comparison. Leave a genuine tie as `?`. Distinguish unreadable ink from a visible shape without a group. If a repeat suggested a reading, check the ink again before adopting it. Never fill a gap solely to complete a familiar sequence.

## 4. Publish and hand over

Keep the mixed list, private key, individual descriptions, independent classifications, comparison and editorial reasoning together. Include the source record with original coordinates, local file, Yale URL, retrieval date and checksum. Use the [pilot](pilot/README.md) as a worked example. Keep the original index intact.

For each target, record exactly one outcome. Add confirmed readings from held locations to [decisions.tsv](decisions.tsv) with the batch, scan, ink, previous token, short code and visible reason. Use G9a or G9b when the tip is clear. Use [G63a](controls/descents/README.md) when a high hook meets the side of a nearly vertical shaft projecting well below the adjacent low bodies. Keep short uprights and long slants under G63. For two or more outlines in one box, join the codes with `+` and add a rectangle per part to [parts.tsv](parts.tsv) in the same order, in absolute TIFF pixels within the original box. Keep the original ink ID. A suffix on a part applies to that part alone, as in G8+G8+G8+G9a at 68004025 on [f34v](../index.html#68). Record unresolved targets in [open.tsv](open.tsv) with their condition, surviving evidence and reason for withholding a group. Keep controls in the comparison. Preserve earlier versions and aliases when revisiting a decision. Joined numbers, tentative display readings and the two line editions have separate [page decisions](../README.md).

Check the neighbouring numbers before counting multiple parts. The oval in the box for 32004017 already has number 32004016. Only G54 belongs to 32004017. In the opposite case, two held numbers can cover a single outline. Record the same decision and note for each, then enter their scan, primary number and second number in [joins.tsv](joins.tsv). The book combines the rectangles and offers both copy buttons, as on [f11v](../index.html#24) at 24005014 and 24005015. Count the two resolved locations and the single displayed outline separately.

When three numbers cover one outline, enter two rows in [joins.tsv](joins.tsv) with the same primary number. Check both partners against it separately. The two lower portions of 201024024 on [f114r](../index.html#201) have their own numbers 201024023 and 201024025. The book displays one G6 and offers all three numbers for search and copying. The upper and lower pockets at 201009021 share a waist. The earlier G8 at 201009020 traces the left rim of the lower pocket. It contributes no separate slant.

If a held box overlaps an already classified outline at the same angle in the same run, check where the visible ink goes.

- If the held box contains only part of that outline, retain the existing group once. Use the held number as primary and the existing number as its partner. Compare 78002039 and 78002038 on [f39v](../index.html#78).
- If the existing number supplies a foot of the larger outline and no separate stroke remains, record the earlier code and number in the decision note. The builder allows G296 within G2 at 134018008–009 on [f73v](../index.html#134), G296 within G5 at 95001024–025 on [f48r](../index.html#95) and G8 within G799 at 121092005–006, 122021007–008, 196008046–047, 196016047–048 and 196021048–049. At 196016048 the bar spans a one-pixel gap between indexed rectangles. Check the [other slants near high eyes](controls/eyes/README.md) for counterexamples. The index retains the old label. Either number opens the shared outline. A low cup can also complete G64 at 142019004–005 on [f78v](../index.html#142). The descending part of G799 at 143043022–023 on [f79r](../index.html#143) previously had G75. On [f85r](../index.html#155) G2 at 155019014 supplies the lower bar of G6 at 155019013. On [f112r](../index.html#197) the low bar passes through both stems at 197022037 and 197025035. The former G2 at 197022038 and G296 at 197025036 supply parts of those two G4. On f79r the high eye feeds the descent directly. A separate low pocket would support the previous division.
- If another row enters the box, trace the ink to that row. A single rectangle in [parts.tsv](parts.tsv) can narrow the display within the original box. At 99004020 on [f50r](../index.html#99) only G1 remains after excluding G3 at 99005019. Keep the two lines separate.

At [204037002](../index.html#204) the old G1 at 204037001 supplies the left post of a tall pair followed by a marked pair. Use the combined rectangle for G3 + G5. At [205047034](../index.html#205) the G1 at 205047033 supplies the left post of G3. At 205023049 the cup at 205023048 supplies the left curl of G799. A neighbouring outline that merely touches the box must keep its own identity.

When a possible bar crosses two boxes, inspect both together. Keep the original readers’ notes. Mix combined rectangles with earlier joined and separate examples, asking fresh readers to compare the contact with the illustrated definitions. The [f38r example](controls/bridges/README.md) includes one clear join, a gap and an unresolved pair.

If the boundary cuts across two distinct outlines, one already labelled, use the held number as `primary` and put its labelled neighbour in `also`. Record the full sequence and part rectangles inside their combined area. Retain the earlier group exactly once unless the numbered stroke supplies part of a larger outline. At 143004016 the former G296 at 143004015 completes the first outline of G64 + G63. Both the earlier code and number must appear in the note, and the original boxes must overlap in the same run. At [40002018 and 40002019](comparisons.md) the second box contains a foot of the crossing and the first also includes a separate cup. The two outlines read G296 + G4. Only one question was resolved.

For a sign or combination outside the short key, inspect the original group and the photograph together after the independent readings. A confirmed wider entry can use its existing code and symbol in the page key. See G24 at 27008005 on [f14r](../index.html#27). The builder checks the original group, dictionary symbol and cover. Leave an uncertain division open. Keep the existing display and the reader proposals in the record even when both readers disagree with a control.

When a recurring outline has no entry, mix it with plausible alternatives and ask new readers to compare the photographs with the nearest illustrated groups and describe any unmatched features. The [peak comparison](controls/forks/README.md) led to the provisional code G26. Keep review examples separate from dictionary covers and leave the original held entries intact. Run `python3 review/forks.py` to check the comparison or add `--write` to rebuild its plates. The same options work for `review/descents.py` and `review/frames.py`.

From `analysis/parallel` run the following after a change.

```sh
python3 build.py
python3 review/make_queue.py
python3 review/pilot/check.py --guide
python3 review/audit.py --write --complete
python3 review/scope/check.py
python3 review/ring_views.py
python3 check.py --browser google-chrome-stable
```

For the follow-up comparisons, run `python3 review/feet.py` to check the separate control sample. Rebuild the comparison sheets from the local originals with `python3 review/comparisons.py` and `python3 review/arms.py`.

The [audit](audit.py) replays the packet and comparison files, checks the Yale originals and reconciles each reviewed target with one outcome. A packet awaiting editorial review must have every target still visible as a pending decision. A partially published packet fails the audit. Use `--write` to refresh the damage list, `--plate` to regenerate the example sheet with libvips and no flags to verify without writing. Check symbols, notes, counts, coordinates and original entries. If a line edition is affected, regenerate and check it too. Update the [batch log](progress.md) and handoff. Report how many sequences can now be compared, which readings are still uncertain and whether any interpretation of the text actually changed.
