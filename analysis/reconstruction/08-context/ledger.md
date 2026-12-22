# Team 08 role ledger · 2026-12-17

Only 01 and 10 ran in advance. Separate fresh contexts received the schema and methods assignments without files, readings, prior proposals or each other’s answers. Reuse these roles at analysis. The effort column gives actual effort for completed roles and planned effort for reserved roles.

| Role | Assignment | Effort | Advance output or later responsibility |
|---|---|---|---|
| 01 | Concealed feature | High | Completed independently, proposal A below |
| 02 | Immediate context | High | Reserved for nearest-cell prediction |
| 03 | Page layout | High | Reserved for spacing, position, curvature and space |
| 04 | Distant context | High | Reserved for added outer cells |
| 05 | Uncertain divisions | High | Reserved for physical distances and changed cuts |
| 06 | Direction | High | Reserved for mirrored comparison |
| 07 | Copying | High | Reserved for copy and change |
| 08 | Shuffling | High | Reserved for matched distant donors |
| 09 | Repeated passages | High | Reserved for duplicate and similarity checks |
| 10 | Prediction register | High | Completed independently, proposal B below |

## A · 01

For each reader, order examined extents by horizontal midpoint within each line. For every consecutive L,M,R compare x0(M) − x1(L) with x0(R) − x1(M). Keep left wider, right wider and exact ties, retaining negative overlaps. Require valid distinct centres, certain line membership and continuous coverage. Keep doubtful readings and alternatives. Score readers separately. Reposition isolated extents with artificial equal spacing, stripping background, coordinates, descriptions, alternatives, gaps and identifiers. Fall back to dimensions if isolation fails. Group overlapping triples and duplicate views. Slant and overhang can change projected clearance without changing ink-to-ink distance.

## B · 10

Predict height greater than width from valid boxes including doubtful readings. Sort by horizontal centre, x0 then order. Hash-select one site per reader-line with five neighbours each way. Proposed seeded 70/30 leaf split, opaque IDs and context bits only. Compare offsets −1,−2 with −1 alone, −4,−5, +1,+2, exact −1 copy, permutation average of the local pair and marginal. Use per-reader counts with one pseudocount per class. Hash counts and predictions before release. Score squared error within reader and leaf, averaging readers then leaves. Require lower mean and one-sided exact sign p < .05 excluding ties against each non-reverse control. Keep later changes exploratory.

## Lead decision

Neither box proposal defines the ink outcome. A reader can turn one wide box into several tall ones over unchanged strokes. Exposed neighbours can also reveal the missing width. The [advance protocol](protocol.md) fixes the mask independently, withholds reader geometry entirely and uses the existing split. Retain the proposals as design history only. No analyses ran.

## Analysis · 2026-12-17

The [advance snapshot](advance/ledger.md) and [original checksum list](advance/2026-12-17.sha256) preserve the earlier version. Verify that list from `advance/`. The live [protocol](protocol.md) is unchanged. Ten named roles in total, each launched with a fresh context. Roles 01 and 10 resumed their own advance contexts. No recursive runs or provider overrides. The lead used High for masked location, implementation, all model runs, analysis and validation packaging.

| Role | Effort | Completed assignment and separate original output |
|---|---|---|
| 01 | High | [Scoring criteria and later audit of agreement counts](roles/01.md) |
| 02 | Low | [Blind visual assessment](roles/02.md), [votes](roles/02.csv), then [immediate predictions extracted from the lead’s register](roles/02-local.csv) |
| 03 | High | [Layout specification and effect](roles/03.md) |
| 04 | High | [Distant vs local in both directions](roles/04.md) |
| 05 | High | [Physical divisions and shifted cuts](roles/05.md) |
| 06 | Low | [Blind visual assessment](roles/06.md), [votes](roles/06.csv), then [mirrored predictions extracted from the lead’s register](roles/06-reverse.csv) |
| 07 | High | [Copy detector, changes and results](roles/07.md) |
| 08 | High | [Donor enumeration and comparison](roles/08.md) |
| 09 | High | [Nearest passage matches and exclusions](roles/09.md) |
| 10 | High | [Prediction register and code audit](roles/10.md) |

Roles 02 and 06 saw only the same coded cards in opposite sheet order before voting. They handled clerical extracts after votes were locked. Their appended links are preserved separately in [02](roles/02-extract.md) and [06](roles/06-extract.md) to retain byte-identical [vote and report hashes](before-score.sha256). High roles initially worked from the advance rules alone. The shared implementation lets the comparisons use identical held-out cases. Role 08 preferred removing close donors too. I retained frozen donors and removed recipients only, as proposed by 09, to isolate the effect of recipient selection. Role 10 flagged trust and locator bounds. The evaluator now verifies the supplied trusted digest and listed files, requires the lock digest again and exports individual ±1.5w locator tiles. External timing and independent judging remain evaluator duties.
