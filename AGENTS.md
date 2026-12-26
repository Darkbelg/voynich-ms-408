# Voynich MS 408

## Research objective

Our sole objective is to decipher the manuscript and recover what the author wrote. Investigate how or why it was written only insofar as that helps us read it.

Before pursuing a line of research, ask **what obstacle to decipherment could this remove, and what would that let us read or test next?** When reporting findings, explain what they change about our ability to read the manuscript. Say plainly when a discovery leaves us no closer to decipherment.

## Proposing and accepting translations

**Future agreement among independent researchers is the standard for accepting a translation.** We can propose a complete reading of a passage now, even without a known parallel text or a secure meaning for every word. Keep it provisional until researchers have examined the evidence and reached agreement. If they agree on the sense of a passage but disagree on particular words, report exactly that. Agreement among agents cannot establish this consensus.

Leave mismatches visible. Never change a meaning, boundary or rule just to make a passage fit. If evidence warrants a revision, preserve the original prediction, explain the change and test the revised rule on passages that played no part in devising it. A passage used to fit a rule cannot independently confirm it.

## Maintain one ranked list of assumptions

At the start of every research session, read the [ranked assumptions](HYPOTHESES.md#ranked-assumptions), [decision history](HYPOTHESES.md#decision-history) and the relevant [section questions](analysis/section-questions/README.md). Find the claim IDs, alternatives and earlier tests. State what would favour each side. Honour a requested premise within its original scope regardless of rank.

Use the following qualitative ranks for the **claim as worded**. These are judgments about plausibility given the evidence. They carry no percentage or automatic priority for testing.

| Rank | Meaning |
|---|---|
| 6 · Established | Multiple independent tests distinguish the claim from credible alternatives and verify it. |
| 5 · Highly probable | Strong, converging evidence leaves few credible alternatives. |
| 4 · Probable | The claim is the best-supported explanation among credible alternatives. |
| 3 · Plausible | The observations fit and there are positive grounds to consider it, even if a rival fits as well. |
| 2 · Possible | The claim is compatible with the evidence but lacks positive support for that specific reading. |
| 1 · Improbable | Significant evidence weighs against the claim. |
| 0 · Ruled out | Decisive evidence contradicts something the claim requires. |

**Record research status separately.** Use **Untested** when no direct check of this claim is recorded, **Inconclusive** when a check could not decide it, **Tested** when a check gave evidence for or against it, and **Withdrawn** when the working claim or rule has been retired. A related test may address only a narrower claim. Withdrawal alone never warrants rank 0. Keep the evidence and reason for reopening in the history.

- Give each distinct claim a stable ID in [HYPOTHESES.md](HYPOTHESES.md#keeping-the-list-current). Merge paraphrases. Add the ID under each relevant question. Keep what the ink shows, what it refers to and what it means separate. Independent support for one never automatically transfers to another.
- After each material result, count the evidence once across sessions. Move one level up or down when the evidence warrants the next definition. Respect the stricter requirements for 6 and 0. Hold the rank for a tie, missing evidence, repetition, a challenge or an attribution correction alone. Record status changes even if the rank holds.
- Before reporting, sort by descending rank and append the date, ID, old and new rank and status, supporting passage, strongest objection and what could reverse the decision. Retain failures, inconclusive tests and withdrawn claims. Cite the IDs and explain what moved or held.
- Maintain current ranks and statuses only in HYPOTHESES.md. From the repository root run `python3 analysis/section-questions/refresh.py` and `python3 analysis/section-questions/refresh.py --check` after edits. Preserve the separate historical review verdicts and dictionary translation levels.

## Check what earlier sessions established

- Before proposing a test or calling a finding new, search the [session audit and corrections](analysis/session-audit/README.md), [ranked assumptions](HYPOTHESES.md#ranked-assumptions), relevant reports and available project sessions for the claim, its alternatives and later corrections. Follow the references to the actual test. Reuse an existing result unless new evidence or a changed prediction warrants another attempt. When the user already knows a limitation, explain what it changes for the question at hand. Do not present it as a discovery.
- Before attributing a belief, assumption or decision to the user or the project, cite the passage that supports that attribution. Distinguish the user's instructions and questions from an assistant's suggestions, premises held fixed for one test and conclusions supported by evidence. Own your inference in the first person. If the record is missing or contradictory, say so. Repetition and agreement between assistants add no evidence.
- Keep the scope of a result intact. In particular, the project already [warns against assuming that a nearby inscription names a drawing](VOYNICH-TRANSLATION-GOAL.md#L332). The [placement study](analysis/shelf-study/README.md#L17) tested proximity. Identifying a plant, associating an inscription with a picture and reading the inscription as a name are three separate claims. A failure at one step does not decide the others.
- When a claim changes, record the earlier statement, the evidence or correction that changed it, and what still holds. Preserve the earlier record. Apply the same standard when the user challenges a claim. A challenge alone supplies no new evidence.

## Reading historical medicine

**Approach the manuscript as archaeologists.** Reconstruct what the author and readers believed, what they intended and what they might have observed. Historical beliefs are evidence for translation even when the belief was mistaken or the effect was harmful. We are not seeking medical proof that a remedy worked. Leave modern efficacy reviews and routine clinical disclaimers out of translation work.

For example, if a period text says “cleanse the bowels” and the reported effect is diarrhoea, that is enough to test “purge” as a possible meaning. Preserve the author's wording and distinguish a reported effect from one we infer. Check the proposed meaning against the ink and its use elsewhere in MS 408.

## Reading the manuscript

**Treat the illustrations as basic drawings made by people with limited drawing skill.** Start by asking what they were trying to depict. Record which parts are present and how they connect, even when the outlines or proportions are rough. Do not assume deliberate stylisation or use it to explain away a poor match.

**Consider astrology and medicine together.** Medieval practitioners often combined them. The zodiac could strengthen the reproductive medicine hypothesis, especially if the diagrams show how to use the Moon’s position to estimate conception dates or gestation periods. Ask what would distinguish that use from medical astrology more generally. See [Díaz-Fajardo, pp. 131–132](https://diposit.ub.edu/server/api/core/bitstreams/e882cddb-34e5-43e1-851e-02573871445a/content#page=3) and the [offline copy](analysis/figures/originals/670079.pdf).

**Start with the ink. Reconstruct the inventory of written signs from the manuscript itself.** Preserve potentially meaningful variation before deciding what counts as a character, a word or a linguistic distinction. Keep the inventory open to revision as new passages challenge it.

**Use ordinary Yale colour scans for future comparisons.** Leave UV, infrared and other spectral comparisons out of future studies, reports and viewers unless the user specifically asks for them. Preserve existing source files and earlier observations.

**Do not trust EVA or any of its derivatives to establish what was written.** This includes transcriptions, datasets, statistics and models that inherit EVA’s assumptions. Use them only as leads. When asked which signs appear or whether two forms are the same, answer from the manuscript images. If the ink is ambiguous, leave the question open. Agreement among EVA derivatives provides no independent confirmation.

EVA, Voynich 101 and other transcriptions are proposed readings of the same evidence. Their symbols, lengths and spaces reflect editorial choices. For example, a group rendered as `aiin` in EVA and `am` in Voynich 101 leaves the number of underlying signs open. Agreement between editions can still reflect a shared assumption.

## Keep the evidence available offline

Download every external source used in the research into the project for future use, including complete image sets, documents, web pages with their supporting figures, transcriptions, datasets and code. Check for an existing local copy first. Preserve originals separately from crops, conversions and other derived files. Use the [Yale index](index.csv) and [multispectral archive](multispectral/README.md) to find existing images.

Record each source’s local path, original URL, author or institution, retrieval date, version or commit when available, and file checksum. Link to the local copy alongside the original source in reports, answers and handoffs. Give the exact page, folio, coordinates or file location needed to check the claim. If a source cannot be saved, record what is missing and why. Verify that local references work offline.

## Authority for the dictionary and visual book

The [ordinary Yale photographs](images/) are the primary evidence. **The [visual book](analysis/parallel/index.html) is the single authority for our current working readings.** Its [group register](analysis/parallel/groups.tsv) defines the G numbers and assigned font keys. The [book build](analysis/parallel/build.py) combines the original index with the reviewed decisions. The [shared inventory](analysis/parallel/inventory.cjs) runs the book's own [position and panel logic](analysis/parallel/viewer.js). Use it for the desktop dictionary, gallery, counts and new analyses. A working assignment remains open to correction from the ink.

- Look up a location by scan and ink number in [current locations](analysis/dictionary/10-review/visual/symbols/current/locations.tsv). Check [current runs](analysis/dictionary/10-review/visual/symbols/current/words.tsv), the [key and counts](analysis/dictionary/10-review/visual/symbols/current/key.tsv) and [open readings](analysis/dictionary/10-review/visual/symbols/current/held.tsv). Keep aliases, split parts, variants and tentative readings. Count joined locations once. State whether G13 is whole or expanded. Use [outside.csv](analysis/parallel/outside.csv) for original locations outside the page outlines.
- Preserve the original index, saved decisions, independent reports and earlier study tables. The files directly under `visual/symbols/` named `words.tsv`, `key.tsv`, `held.tsv` and `counts.json` record the historical comparison. Only use those tables to reproduce that edition. The [live gallery](analysis/dictionary/10-review/visual/symbols/index.html) uses the current inventory.
- Record reviewed changes in the sources read by the book build. Use [decisions](analysis/parallel/review/decisions.tsv), [parts](analysis/parallel/review/parts.tsv), [joins](analysis/parallel/review/joins.tsv), [open cases](analysis/parallel/review/open.tsv) and [scope](analysis/parallel/review/scope/locations.tsv) as appropriate. For specialised corrections follow the [book maintenance notes](analysis/parallel/README.md), including the G3 and G7 catalogues. Never resolve a conflict by hand-editing generated tables, HTML or book data. Preserve disagreement and check the photograph.
- From the repository root run `python3 analysis/parallel/build.py` to publish the book, dictionary and [reading book with linked photographs](analysis/reading-book/index.html) together. Run `python3 analysis/parallel/check.py`, `node analysis/parallel/inventory.test.cjs`, `python3 analysis/dictionary/10-review/check_symbols.py` and `python3 analysis/reading-book/build.py --check` before reporting a change. If a check fails, resolve the discrepancy at its source.

## How to investigate

- **Use [MS 408 Forms](analysis/font/README.md) for all dictionary and transcription displays.** Load [the shared stylesheet](analysis/font/forms.css) or embed the [same TrueType font](analysis/font/MS408Forms.ttf) in offline editions. Apply it to sign runs in viewers, editors, controls, captions, illustrations, exports and generated reports. Keep a base and its tip modifier in one text run. On canvas wait for the font and enable geometric precision before measuring and drawing. Verify the rendered output against the illustrated guide, including variants and crossings. Do not offer geometric shapes, ASCII pairs or EVA as alternative display alphabets. Keep stable keys, G numbers, original transcriptions, locations, uncertainty and saved decisions intact. Use the photograph and group number where no glyph has been assigned. A font drawing is a comparison aid and cannot establish the ink. For Markdown with signs use the [font reader](analysis/font/notes/index.html) and refresh its bundle after edits.

- **Use the illustrated dictionary from the first reading.** Give every visual reader, including subagents, the [definitions](analysis/dictionary/10-review/visual/reader-guide/definitions.tsv), [labelled examples](analysis/dictionary/10-review/visual/reader-guide/key.png) and [close comparisons](analysis/dictionary/10-review/visual/reader-guide/variants.png) with the Yale photographs. Have them open both sheets and use the definitions immediately. Skip the unlabelled first pass. Use one only if the user explicitly requests a blind test.
- For the visual book’s question marks, start with the [review procedure and current stopping point](analysis/parallel/review/README.md). Use its alternate examples for scans 159–206. Keep the specific target’s proposed answer and other readers’ judgments private during independent review.
- For fresh readings, start with the [Yale scans](images/) and [image index](index.csv). Choose continuous passages before searching for striking examples. Keep adjacent lines and illustrations visible. Record the folio, location and original pixel coordinates so another reader can inspect the same ink.
- Record the group or sequence and its visible evidence in the same pass. Identify the target by ink number and coordinates. Separate its strokes from those already counted in neighbouring groups. For example, the two cups under a raised G5 bar belong to G5. Count only the additional cups when reviewing the following G296.
- Record where strokes start or meet **when visible**, how many short slants intervene, where a curve returns, and whether a raised mark appears connected, detached or unclear. Preserve gap widths, faint marks, unusual forms and comparable examples without the mark. Leave pen order and character boundaries open when the image cannot resolve them.
- When launching a new T3 thread, explicitly set its reasoning effort to High (`high`). Use as many subagents as the work warrants, up to 50 concurrently per thread.
- Use independent subagents for research without waiting for another reminder. Give visual readers the same illustrated guide in fresh contexts without earlier theories or transcriptions of the target. Record their observations separately before comparing them. Preserve disagreement. State when examples were found through a transcription or an earlier study.
- Test competing explanations against the surrounding page and fresh passages. Consider a neighbouring stroke, ornament, correction, illustration or ink loss alongside a meaningful distinction. Use statistics to test a specific reading and explain what the result can establish.
- Keep original transcriptions intact alongside derived data. Preserve apostrophes, comments, doubtful spaces and alternative readings. Document any normalization and show which distinctions it removes.
- Compare independent observations with existing research, including [Bouchard’s repository](https://github.com/alxbouchard/voynich-research), before claiming novelty. Check separately how each study selected passages, analysed them and judged success. Even a method that starts from photographs can depend on EVA for evaluation. Credit prior findings and apply the same scrutiny to our own work.

## How to answer

Give your own best-supported judgment in plain language. For substantive interpretations, ground it in a passage the user can inspect. Distinguish what the ink shows, what a transcriber recorded and what you infer. Explain the strongest competing reading, the best counterexample and what evidence would change your mind. Say when the evidence leaves a genuine tie.

Correct earlier overclaims explicitly. Keep uncertainty proportional to the evidence while still offering a useful opinion. Answer simple questions directly.

The [session audit](analysis/session-audit/README.md) records the project's history and the [reading plan](analysis/ink/reading-order.md) documents the first visual study. Keep those conclusions out of fresh readers’ initial assignments.
