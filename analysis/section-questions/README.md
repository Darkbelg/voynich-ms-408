# What would a reader look up in MS 408?

Start with **[Ingredients and preparations](ingredients.md)**. The first question there is what a practitioner would need to know once the pictures have shown the materials. Look under each question for the proposed answers, then follow a rank to its evidence and strongest objection.

| Section | Pages in the [panel register](../../inventory/panels.csv) | A question to start with |
|---|---|---|
| [Ingredients and preparations](ingredients.md) | ff. 88r–89v and 99r–102v · scans 161–163, 164 left, 175–182 | What is done with the materials beside a vessel? |
| [Whole plants](plants.md) | ff. 1v–57r, 65r–v, 66v, 87r–v, 90r–v, 93r–96v · scans 004–113, 117–118, 120, 159–160, 164 right, 165–174 | Which part should I recognise or use? |
| [Sky and circular diagrams](wheels.md) | f57v and ff. 67r–70r · scans 114, 121–126 | Does an inscription label a star or a group? |
| [Zodiac](zodiac.md) | ff. 70v–73v · scans 127–134 | What does one of the thirty positions measure? |
| [Figures and pools](pools.md) | ff. 75r–84v · scans 135–154 | What are people doing with the liquid? |
| [Nine-circle foldout and reverse](foldout.md) | ff. 85–86 · scans 155–158 | Where should a reader go next? |
| [Starred passages](stars.md) | ff. 58r–v and 103r–116r · scans 115–116, 183–205 | Do adjacent entries give alternatives for one complaint? |
| [Opening, separate prose and notes](notes.md) | f1r, f66r, f116v · scans 003, 119, 206, with marginal comparisons elsewhere | Does a note explain a passage? |

These are reading groups, based on the [earlier overview](../session-review/README.md#L21). They cover the surviving manuscript photographs in [Yale order](../../index.csv), including the different panels on [scan 164](../../inventory/panels.csv#L187). The ranges skip [missing leaves](../session-review/book-and-place.md#L15). Grouping f58 with late starred writing or f57v with the other wheels allows comparison without assuming common authorship or purpose. The final file collects material outside the main illustrated groups.

## How to read the ranks

Each answer gives the **rank** of the claim and its **research status**. Follow the [full definitions](../../AGENTS.md#maintain-one-ranked-list-of-assumptions) when updating a claim.

| Rank | What warrants it |
|---|---|
| 6 · Established | Multiple independent tests distinguish and verify the claim. |
| 5 · Highly probable | Strong evidence converges and few credible alternatives remain. |
| 4 · Probable | The claim best explains the evidence among credible alternatives. |
| 3 · Plausible | Positive grounds support considering the claim. |
| 2 · Possible | It fits, but direct grounds for the specific proposal are lacking. |
| 1 · Improbable | Significant evidence weighs against it. |
| 0 · Ruled out | Decisive evidence contradicts a necessary feature. |

**Untested** means no direct check is recorded. **Inconclusive** means a check could not decide. **Tested** means a check supplied evidence for or against. **Withdrawn** means the proposal has been retired. A claim can be probable on historical and visual grounds while a specific test remains inconclusive. A retired rule can remain possible.

For example, the V38 picture matches, their placement, the species and the purpose of the preparation have separate entries. The [ingredient file](ingredients.md#which-drawings-belong-together) shows how the ranks differ. An ID in the rank link refers to a claim. Vessel numbers in prose refer to [drawings](../translation/vessels/vessels.tsv).

## Keeping the questions current

Edit questions and comparison notes in these files. Each question has a Markdown comment listing the claim IDs to display. Edit claims, ranks, statuses and the decision history only in [HYPOTHESES.md](../../HYPOTHESES.md#keeping-the-list-current). The ranked lists below questions are generated from that table. From the project root run `python3 analysis/section-questions/refresh.py` and then `python3 analysis/section-questions/refresh.py --check`.

The examples use the [ordinary Yale photographs and source records](../dictionary/10-review/corpus/sources.csv). Coordinates are original pixels from the upper left. The linked studies preserve the earlier readings and their limits. No new transcription or translation is implied.
