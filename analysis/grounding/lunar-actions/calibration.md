# How often does a known Latin lunar rule repeat itself?

**The most dependable cue here is the sign slot.** In both paragraphs of §54, every entry has exactly one `in`, immediately followed by the sign name. Even a run of ten prohibitions has only six instances of `non`. Exact repetition can expose a recurring frame while missing the action or reversing its meaning if the surrounding clause is ignored.

## Passage and counts

David Juste, transcription of Pseudo-Ptolemy, *Iudicia*, PAL M106, §54, London BL Harley 5402, ff. 10v–11r. See the [online edition](https://ptolemaeus.badw.de/ms/60/106/text/1#I.54), [offline HTML](../../sky/aldebaran-medieval/calendar/originals/harley-text.html#I.54) lines 316–319 and [source record](../../sky/aldebaran-medieval/calendar/sources.csv) for the version of 25 May 2021 retrieved 18 December 2026. SHA-256 `7775306033697a57e1b8c9b3714a4c203ed343d16228a0b5f203afb135fd940b`.

Take the whole first paragraph from *Cum autem sciveris* through *ungues pedum* (line 317), then the whole second through *plantas pedum* (318). The first omits Gemini and Libra. The comparison set of ten signs excludes Capricorn and Aquarius, so only eight of those ten have a first entry. The table counts distinct entries containing each expression. A missing entry supplies no evidence about wording.

| Exact form | Advice, full /10 | Body, full /12 | Advice, retained /8 | Body, retained /10 |
|---|---:|---:|---:|---:|
| in | 10 | 12 | 8 | 10 |
| Luna | 8 | 10 | 6 | 8 |
| Luna in | 5 | 7 | 3 | 6 |
| bonum | 7 | 0 | 6 | 0 |
| bonum est | 4 | 0 | 3 | 0 |
| non | 6 | 8 | 4 | 6 |
| non medicines | 3 | 2 | 1 | 2 |
| medicamentum | 0 | 4 | 0 | 4 |

In the retained entries, 22 of 84 distinct single words and 8 of 120 distinct adjacent pairs occur under multiple signs in the advice. The body list has 7 of 49 words and 3 of 61 pairs. Its only repeated pairs across signs are *Luna in*, *extiterit in* and *non medicines*.

## What can be recovered?

- **Favourable advice.** On line 317, *bonum est* occurs twice each in Taurus, Cancer and Pisces. That finds three of six retained signs with a recommendation. Aries has *bonum tamen est*, Virgo *bonum erit* and Sagittarius *bonum ingredi*. The single word *bonum* finds all six. Aries and Taurus also give prohibitions. A single verdict per sign loses information.
- **Prohibitions.** On line 317, *non* occurs in all four retained entries with a prohibition, twice in Scorpio. On line 318, Leo uses *neque*, Libra *dimittas*, Scorpio *nec* and Sagittarius *nequaquam*. All four prohibit treatment without *non*. Even *non medicines* gives two different body targets, the head in Aries and the neck in Taurus.
- **Actions.** On line 317, *incipere iter* finds both recommendations to set out, Cancer and Pisces. Scorpio gives *non aliquid iter incipias*. The word *iter* finds all three, while *incipere* also finds Taurus, about building. *Potionem* recurs with opposite advice in Cancer and Leo, as does *capud* for shaving in Aries and Sagittarius. Even the two favourable bloodletting clauses reverse *minuere sanguinem* to *sanguinem minuere*.
- **Matching the two lists.** Among the retained signs, the eight shared names pair all eight available entries correctly. The eight pairs *in* plus name repeat the same evidence. Remove expressions containing sign names and require a form to occur under just one sign per list. Only *pedum* pairs the same sign (Pisces, toenails versus soles). *Collo* links Aries to Taurus, *cum* Aries to Sagittarius and *existente* Sagittarius to Aries. No such two-word expression remains. Including Capricorn and Aquarius also recovers *genibus* for Capricorn. Which signs survive changes the result.

This is a positive control on a readable edited Latin text with known spaces and entry boundaries. It suggests testing whether a recurring neighbour picks out a different, independently identifiable sign in each entry. Requiring a fixed action phrase in every entry would reject even this passage. The counts supply no reading of MS 408.

## Reproduction and limits

Run `python3 analysis/grounding/lunar-actions/calibration.py` from the project root. The [script](calibration.py) checks the source hash, regenerates [all counts by sign](calibration.tsv) and prints the distributions and cross-list matches. Filter the `scope` column to `ten` for the comparison set. Sign keys retain the Latin forms.

Use the edition's main text, dropping page anchors, the heading and note apparatus. Lowercase the letters, ignore punctuation within sentences and count adjacent words only within sentences. Keep spelling, inflection and order. The unlabelled *Si iugula patitur* sentence stays with preceding Taurus until the next sign. Treating it separately would remove the sole retained advice instance of *non medicines* and reduce *non* coverage to three of eight. Keep supplied *〈Lunam〉* as *lunam*, separate from *luna*. Dropping the supplement would leave the table unchanged.

The edition compares witnesses. Note 158 records a correction involving *tamen non*, 159 gives Harley *nos* for the second Scorpio *non*, and 160 gives Harley *non non* in the body entry for Aries. The last two alternatives alter totals without changing how many entries contain *non*. Notes 161–162 give variants of *medeas*. These counts describe the edited passage only.
