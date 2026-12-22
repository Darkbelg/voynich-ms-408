# Independent assignments for the statistical search

Follow the [current batch](../../../VOYNICH-WORD-POSITIONS-GOAL.md#current-batch). Use only the selected [Venetian sources](../../../VOYNICH-VENETO-PILOT-GOAL.md#why-these-texts) for historical statistics. Cover the full vocabulary and all applicable rows, including the comparison with MS 408. Record missing genres or insufficient data for later work. One coordinating session controls the split, budget, outputs and hypothesis register. The configured allowance is up to 50 concurrent subagents per session. Use only as many as are useful and available. Use high reasoning effort for new T3 work.

Each row contains a proposal and an independent challenge. A and B workers may prepare their methods concurrently. Start the input and control work first. Freeze predictions before workers see held-out outcomes. Keep those performing replication independent of the corresponding proposal. No worker should evaluate its own proposal.

Give B workers the data splits, exact question and frozen rule while withholding the winning candidates and other workers' judgments until their results are saved. The coordinator keeps the final answer key. No worker inspects images. Reuse shared computed tables. Skip duplicate runs and record a reason for any assignment without usable data.

| Row | Workstream | A · Develop | B · Challenge |
|---|---|---|---|
| 01 | sources | Extend the [Veneto register](veneto/sources.tsv) with the composition language, copy language, editorial interventions and permissible uses of each text. Prefer diplomatic transcriptions. | Find duplicate editions, reconstructed texts and mistaken witness relationships. Exclude modern translations from statistical inputs. |
| 02 | sources | Reuse historical edition markup. Check [Veneto coverage](veneto/coverage.py) and audit each edition’s notation before computing profiles. The [Irish check](check_notation.py) applies only to its two archived samples. Retain uncertainty, expansions and deletions. Skip new translation, transcription and OCR. | Reconcile numerals and units with the archived source text. Detect lost signs, false neighbours, supplied words and editorial numbering. |
| 03 | sources | Identify shared recipes, translations and textual families before splitting. | Search for copied phrases across splits and remove leaking cases. |
| 04 | sections | Export the current group sequences, joins, variants, unknowns and passage locations. | Reconcile totals with the shared inventory, including aliases, panels and whole G13. |
| 05 | validation | Establish frequency, position, spelling-blind and shuffled baselines. | Recover known labels on reserved texts and test the baselines against chance. |
| 06 | counts | Compare whole expressions for one through four, including oblique forms. | Separate quantities from names, grammatical articles, chapter numbers and ordinals. |
| 07 | counts | Test attached strokes, a zero or one starting value and mixed notation. | Compare ordinary suffixes, other repeating signs and expanded G13. |
| 08 | counts | Locate weights, volumes, shared measures and unit-first constructions. | Reverse the order, vary the unit and test a different amount. |
| 09 | counts | Locate fractions, alternatives, ranges, equal parts and multipliers. | Compare conjunctions and unquantified lists with the same pattern. |
| 10 | counts | Compare larger numbers, dates, days, durations, frequency and degrees. | Separate time, dosage, astrological position and humoral degree. |
| 11 | ingredients | Locate oil, oil of a source, preparation of oil and oil as a vehicle. | Force a choice among oil, water, wine, fat and an unrelated word of similar frequency. |
| 12 | ingredients | Compare water, wine, vinegar, milk, juice and other liquids. | Test substitution of a different liquid in the same grammatical frame. |
| 13 | ingredients | Profile honey, wax, fat, binders, powders and finished products. | Distinguish an added ingredient from a resulting preparation. |
| 14 | ingredients | Locate root, leaf, flower, seed, bark and plant terms. | Compare actions, conditions and general part words without assuming captions are names. |
| 15 | instructions | Model take, give, add, mix and equal contributions. | Compare entry introductions, connectors and omitted verbs. |
| 16 | instructions | Model cutting, grinding, boiling, soaking, straining and cooling. | Test reversed order and reference to an earlier product. |
| 17 | instructions | Model drinking, application, washing, bathing and other routes. | Distinguish mode, body site, amount and frequency. |
| 18 | instructions | Model body parts, patients, symptoms and complaints. | Test reproductive readings against general remedies and alternative anatomical sites. |
| 19 | instructions | Model conditions, negation, purpose, alternatives and intended effects. | Contrast remedy, warning, prognosis and general explanation. |
| 20 | vocabulary | Profile position and context for individual signs, sign sequences, possible prefixes and endings, and candidate words. | Measure frequency-matched confusion, high-scoring general words and rare-form instability. |
| 21 | vocabulary | Find repeated phrases, changing slots and long-range recurrence. | Test word splits, fused forms and overlapping windows. |
| 22 | vocabulary | Model competing word and phrase assignments jointly. | Remove proposed anchors one at a time and test circular dependencies. |
| 23 | sections | Compare plant pages, ingredient passages, labels, vessels and pools. | Match passage length and writing density and test section transfer. |
| 24 | sections | Compare stars, circular diagrams, zodiac, prose and other writing. | Test calendar and nonmedical interpretations, line effects and alternative boundaries. |
| 25 | validation | Specify the final scoring, multiple-testing correction and abstention rules. | Reproduce the final results from the frozen files and audit all proposed verification locations numerically. |

Each assignment supplies an input hash, runnable command or explicit reason none applies, denominator, result, strongest confound, and next discriminating prediction. Save under `study/<workstream>/<ID>/`. The coordinator reconciles disagreements and counts each piece of evidence once.
