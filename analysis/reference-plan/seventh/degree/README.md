# Does one part of a caption name the planet ruling that degree?

**The Mercury reading fails a prediction on the very next wheel.** This test of Z2 gives us no planet name to use in the rest of the book. It leaves degrees and schematic days (Z3) in contention. It makes no prediction about fertility or a medical action.

## A word we could have used

Take the [Egyptian terms](targets.tsv#L2). Mercury has eight degrees in Aries, six in Taurus, six in Gemini. Suppose the writer includes a fixed abbreviation or word for Mercury in every such caption and nowhere else beside the figures. The other writing can change. We need no first degree or direction.

Of 1,603 different continuous sequences of one or more groups in the comparable captions, [four fit Aries and one still fits Taurus](screen.tsv#L2). It is **G87 followed by G54**. Here is its [count by sign](detailed.tsv#L138). The candidate arose by screening the counts, so the first two fits helped select it.

| Subject | Required | Recorded | Unresolved slots | Possible total |
|---|---:|---:|---:|---:|
| Aries | 8 | 7 | 2 | 7–9 |
| Taurus | 6 | 4 | 2 | 4–6 |
| Gemini | 6 | 1 | 4 | 1–5 |
| Scorpio | 8 | 0 | 6 | 0–6 |

On f72r2 the one indexed match is in the [fifth position above Gemini](slots.tsv#L91). See [ink 130084004–005](../../../parallel/index.html#130/0/130084004), x5750–5791 y517–552 on [scan 130](../../../../images/130_71v_and_72r_1006203.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006203)). Even giving every unclear or blank position to Mercury falls one short. A correction at one place might repair that deficit. The [Scorpio intervals](slots.tsv#L182) on [f73r](../../../../images/133_73r_1006206.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006206)) fall two short as well. In the Ptolemaic alternatives, [none of the four candidates for Venus on Aries fits Taurus](screen.tsv#L11).

**The strongest objection is that the same letters could occur incidentally.** Grant this and the Egyptian counts permit Mercury to be G87 in one assignment and G57 in another, changing all four other readings too. The [two witnesses per terms table](witness.tsv) give no forced name. Their compatibility says nothing about whether neighbouring degrees run in the correct order. The different proposal of three ten-degree faces per sign fails even allowing incidental uses. No seven distinct stable markers cover every required slot in these tables. Variable spellings, omitted rulers and markers broken by other writing lie outside this test.

## Scope and reproduction

[Plan before counting](plan.md) · [Earlier review D026–027](../../../claim-review/register/claims.tsv#L1128) · [Prior study 110](prior/RAPPORT.md) ([original](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/research/2026-12-14-degres-et-astres/RAPPORT.md)). Bouchard asked whether repeated complete transcriptions always imply one ruler. Here every planet must supply its own stable piece of writing. Identical captions containing two such pieces may refer to different planets. The comparison uses [his published degree values](prior/resultats/01-tables/degrees.csv) ([original](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/research/2026-12-14-degres-et-astres/resultats/01-tables/degrees.csv)), including his two treatments of Libra. H denotes Mercury, O the Sun and L the Moon. [Source conventions](prior/METHODS.md#inputs-and-execution) and [checksums](sources.tsv) refer to the [existing offline archive](../../../bouchard-overlap/source.tar.gz). I used that tabulation without independently collating a historical edition or claiming a source for MS 408. [Yale image records](../../../dictionary/10-review/corpus/sources.csv#L129) include dates, addresses and hashes.

Run `python3 -B analysis/reference-plan/seventh/degree/check.py` from the repository root. [Code](check.py) uses the [book collector](../../../handmer/book.py) to check the shared inventory against the current tables, with joins counted once and split parts retained. [Earlier placement IDs](../../third/zodiac/labels.tsv) yield 240 positions across the eight subjects with 30 indexed slots, combining paired animals and skipping Pisces (29) and Leo (31). Of those, 191 are comparable. The 49 others are free choices. These are working positions, with [independent counts of people](../../../grounding/zodiac130/README.md#what-to-count) on scan 130. The exercise adds no new visual reading. The sequences ignore gaps within a caption, keep G13 whole and retain variants, slants and returns. [Pooling those details](pooled.tsv) gives the same conclusions.

The [screen](screen.tsv) first counts markers individually. The exclusive columns add signs cumulatively. For incidental uses the [joint test](solve.py) checks every subset of rulers for each sign. Their markers together must cover at least as many different slots as their combined demand. This suffices by Hall's marriage theorem applied to one copy of each ruler per degree. Every ruler needs some comparable slots somewhere, so a wholly unseen marker cannot help. Search stops after two solutions differing at every ruler or after exhaustion. A synthetic example of explicit captions passes for each table. Reopen with an independently identified position for a ruler within a caption or with corrected placements that change the failed counts.
