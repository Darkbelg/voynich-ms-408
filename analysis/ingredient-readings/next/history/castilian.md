# Does the Castilian text supply independent examples?

**The clearest pair is mallow root and mallow seed.** At 22745–51 the writer has the root pounded and cooked with fruit for a plaster. At 22763–72 the seed enters a syrup. Both passages spell the name `maluas`. The words `rayz` and `Simiente` change. A reader who recognises the plant can still pick the wrong part. The hot and cold syrups at 22752–72 also share a preparation instruction. Count this comparison once.

## What survives a first search?

The [screen](castilian.py) uses the complete body of the [archived GOR transcription](../../../rescan/distinct/retry/prior-work/plan/castilian/originals/docs/text-gor.htm), lines 374–40300. Each block starts at a chapter rubric. The nested heading at 39567 stays with 39563. Counts below are **blocks worth checking**, before comparing related formulas, validating five plant references or making answer choices.

| Blocks omitted | Left | Two different parts | Part and another part or product | Repeated operation | Both preceding columns | Either |
|---|---:|---:|---:|---:|---:|---:|
| None | 164 | 5 | 32 | 38 | 17 | 53 |
| Five containing worked examples | 159 | 4 | 30 | 36 | 17 | 49 |
| Any with a recorded earlier search hit, including those five | 104 | 1 | 15 | 18 | 7 | 26 |

The five worked blocks span 18344–18605, 19821–20028, 28485–28742, 28743–29202 and 32118–32491. See the [earlier syrup, cypress, lozenges and juices](../../../rescan/distinct/retry/prior-work/plan/castilian/README.md) and [chapter XIV](../../3/curator.md). The last row is a sensitivity check. I matched distinctive full source lines in the project session ending `c61079`, 25 December 2026, 19:14–19:17 UTC, and included requested excerpts even where output was shortened. The script records one source locator per affected block. This drops even isolated index hits. It cannot certify the rest unseen.

The four anatomical comparisons outside the worked blocks are mallow, fennel branches and root (25814–19, 26216–19), elder middle bark and root (33054–58), and rue leaves and seed (39307–12). The earlier search returned 25814, 32989 and 39318. Only mallow survives the stricter rule. A result can be missed if one name covers two parts, as with hyssop leaves and tips at 21520.

## Contrasts to inspect

These are examples I picked with the text visible in twelve different blocks surviving the stricter screen. Use them for development. Each row gives two separate leads.

| Plant retained | Operation retained across changed materials |
|---|---|
| 5682–92, `borrazas` juice and flowers in one syrup | 2955–59 and 2976–80, cook lentils again, then cook `apio` and fennel with lentils in another preparation. The latter liquid soaks a sheet. |
| 22745–72, mallow root and seed | 17190–95 and 17269–73, powder two mixtures before adding honey or rose oil and egg whites. |
| 24281–86 and 24419–24, `mayorana` seed and juice | 30239–50 and 30256–69, make a decoction twice. The second explicitly adds to the first herb list. |
| 35093–95 and 35118–21, distilled radish water and seed | 36630–35 and 36660–65, mix before making a plaster or powders. Applying the powders comes later. |
| 38462–72 and 38483–88, rue seed and juice | 37731–34 and 37735–45, strain the wormwood and hyssop mixture or the cooked alternative to the ointment. Pouring in the filtrate follows. |
| 38747–62, drink leek juice, then use leek seed or another material for fumigation | 40212–16 and 40219–28, compound with oil or hydromel. The latter has a separate amount to take. |

Juice and seed need not come from different organs. An operation can survive a partial change of ingredients. Neither distinction proves independence. Keep 36660–65 and 37735–50 together pending review. They share `litargirio`, `aluayalde`, `cathimia` and `alquitira` or `alquitiria` in topical preparations for ulcers. That leaves at most eleven groups here.

At 21322–28 the writer explicitly refers back to the section containing 18470–77 and repeats mastic, frankincense and labdanum for fumigation. At 22190–22211 one set of lozenges goes on coals and another into milk. Keep the latter with the worked milk comparisons. Check translated overlap too. The [English control](../../../rescan/distinct/retry/prior-work/plan/control/README.md) used 367 list IDs in 116 heading groups from the same tradition.

**No families are certified for the reserved set by this screen.** A second independent inventory, reconciliation and the [packet checks](../README.md) are still needed. Under P7, L15 requires better predictions than local repetition and position alone. These examples supply no MS 408 reading.

## Reproduce the counts

Bernardo de Gordonio, *Lilio de medicina*, Seville 1495, transcription by John T. Cull and Cynthia Wasick, Hispanic Seminary of Medieval Studies. [Original](https://hispanicseminary.org/t%26c/med/docs/text-gor.htm) · [Local file, edition, retrieval and checksum](../../../rescan/distinct/retry/prior-work/plan/castilian/sources.tsv#L2). Use saved HTML line numbers. Run from the repository root.

```sh
python3 -B analysis/ingredient-readings/next/history/castilian.py
python3 -B analysis/ingredient-readings/next/history/castilian.py 22745-22772 39307-39312
```

Only the search lowercases, removes hyphens and angle brackets around supplied letters, and rejoins words across hyphenated lines. It looks for different listed heads followed by `de` or `del`, an optional article and the same next token, grouping singular and plural part terms. It also checks twelve action phrases for repetition at least three source lines apart. Variants can escape the search and a shared token can mislead. The line display preserves the [earlier extraction](../../3/source.py) without those search changes.
