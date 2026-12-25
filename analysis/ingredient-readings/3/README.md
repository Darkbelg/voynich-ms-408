# What can a reader actually restore?

Each reader identified **14 of 16 roles** in the fresh comparison. Each supplied the wording in **3 of 16**. Their successes overlap. Neither identified the missing quantity in any of the three quantity prompts. These are counts from a deliberately chosen set of readable passages, with surrounding grammar available. They cannot be applied as probabilities to MS 408.

The best warning comes [after melon seed, lines 29029–31](../../rescan/distinct/retry/prior-work/plan/castilian/reader.html#L29029). Both readers expected another seed. The author says to take it with chickpea broth. Chickpea is indeed present. It belongs to the instruction for taking the preparation, and the next expression starts with a verb. Both readers supplied a direction as their second choice. Neither recovered the broth there.

| Disclosed role | Prompts | Correct roles, readers 1 and 2 | Correct wording, readers 1 and 2 |
|---|---|---|---|
| Further material | A F L N R | 5 and 5 | 1 and 0 |
| Shared amount | H K O | 3 and 3 | 0 and 0 |
| Preparation | E G I Q | 3 and 3 | 2 and 3 |
| Administration or application | B J M P | 3 and 3 | 0 and 0 |

Neither reader tied or abstained. Always predicting material would get 5 of 16 roles. A bare word count also understates some recoveries. At [29051–52](../../rescan/distinct/retry/prior-work/plan/castilian/reader.html#L29051) both understood violet oil, but each supplied the noun a second time. The text gives the noun once with rose, then just the adjective for violet. At [28981–82](../../rescan/distinct/retry/prior-work/plan/castilian/reader.html#L28981) both recovered the word for cooked, supported by the plural foods before and the liquid after. At [29081–83](../../rescan/distinct/retry/prior-work/plan/castilian/reader.html#L29081) both recovered the mixing instruction before a separate direction to give the result.

## How the check was made

A curator inventoried [the entire next chapter](curator.md), lines 28743–29202. I chose 18 gaps from the chapter. Two in related lists were kept out of the primary score [before opening the predictions](locked.md). The related items show the danger. In D both readers added cypress to the chestnut skins. The text [directs roasting them](../../rescan/distinct/retry/prior-work/plan/castilian/reader.html#L28939). In C the text uses a possessive for pomegranate flowers. The selection is small, passages in one chapter share wording, and some come from similar recipes. The two readers had the same packet and may share model biases.

Two independent agents saw only the [masked packet](packet.txt). They committed a role, a literal answer or abstention, a rival and a reason. [Reader 1](first.tsv) · [Reader 2](second.tsv) · [Answer key with lines](truth.tsv) · [All scores](scored.tsv). The [extraction](source.py) removes HTML tags and resolves entities. The [masker](mask.py) joins lines and removes printed word division hyphens, retaining supplied letters and spelling. Secondary gaps hide some repeated answers across prompts. The [scorer](score.py) ignores case, differences in repeated whitespace, outer punctuation and angle brackets around supplied letters. Word boundaries still count. Reproduce with `python3 mask.py` and `python3 score.py` in this directory.

## Worked comparisons kept separate

Both readers got the six roles right. Reader 1 recovered no exact phrase and reader 2 recovered the syrup instruction. Both understood the violet product in W6, writing two words where the edition has one.

* In the [four juices](../../rescan/distinct/retry/prior-work/plan/castilian/reader.html#L32227), another juice follows wormwood. In the [syrup](../../rescan/distinct/retry/prior-work/plan/castilian/reader.html#L18470) a preparation follows a measured material. Compare [cypress repeated](../../rescan/distinct/retry/prior-work/plan/castilian/reader.html#L19908) with [its leaves](../../rescan/distinct/retry/prior-work/plan/castilian/reader.html#L28626). The same reference can be expressed without repeating the name. The [GOR transcription](https://hispanicseminary.org/t%26c/med/docs/text-gor.htm) ([offline](../../rescan/distinct/retry/prior-work/plan/castilian/originals/docs/text-gor.htm)) is the 1495 edition as transcribed by Cull and Wasick. [The shelfmark is disputed](../../rescan/distinct/retry/prior-work/plan/castilian/README.md#text-and-attribution).
* In the *Ulmer Wundarznei* [F120 lines 1265–70](../../germanic/ref/data/ref_F120_diplomatic.txt#L1265), rose and violet each appear with oil and then with leaves. Both plant elements can be followed across products even with the spellings changing. In [lines 498–501](../../germanic/ref/data/ref_F120_diplomatic.txt#L498), rose oil takes two spoonfuls, rose water and turpentine one each. Product and amount can vary independently. [ReF 1.0.2](https://zenodo.org/records/5793616) ([archive](../../germanic/ref/originals/ReF-v1.0.2.tar.gz)) · [Extraction](../../germanic/ref/README.md) · [Checksums](../sources.tsv).

This is why I would demand a recurring operation with different materials and an independently recognized ingredient with different operations. Identifying a class of continuation is useful. It leaves the missing word open.

**Shared formula check.** H and O reuse rose sugar and triasandalos. Both readers got the role but missed the amount in both. Counting the first only leaves 13 of 15 roles and 3 of 15 expressions for each reader. The third related passage at 29091–94 was never scored.
