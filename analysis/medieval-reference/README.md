# Medicine in manuscript, 1350–1500

[Open the offline reader](index.html) · [Moon, zodiac and fertility](MOON.md) · [Fertility and timing](FERTILITY.md) · [Two copies of the zodiac verses](COLLATION.md) · [Method and corrections](METHODOLOGY.md) · [Research log](PROGRESS.md) · [SQLite library](corpus.sqlite)

**Ten manuscripts, six languages, 37 selected folio faces, 62 passage records and 517 transcription rows.** The unit is a block on one image. A whole poem, a one-word label and the top two lines of a continued entry each count as one record. Several records can belong to one work. The photographs cover substantially more than the transcribed sample.

**New study.** [The Moon and the zodiac](guide/MOON.html) puts eight photographic details beside the argument. [Read the twenty passages together](index.html?moon#ghent/lookup). Ghent MS 5 gives an example of a writer counting backwards from a birth to a proposed conception. Other sections forecast the children of a person born under Aries or describe suitable days for marriage. Even nine months under Aries appears to concern survival. Compare the [Ghent evidence](cases/ghent/notes.md) and [Heidelberg lunary](review/lunary/README.md).

For the first pilot, start with [Fertility & timing](index.html?fertility#obstetrics/conception). Two passages name women wishing to conceive, one in Latin and one in Occitan. A bath index points to two poems with essentially the same fertility clause. One develops it, the other immediately turns to head and stomach pain. The result gives us a practical distinction between a passing indication and a sustained subject. It also shows why the presence of fertility, bathing and the Moon in a collection leaves its overall purpose open.

**No word in MS 408 has been deciphered here.** The study is independent of the manuscript's transcription and does not infer a region or source language for it. The medical statements in the translations are historical claims with no assessment of efficacy or safety.

## Using the library

Open `index.html` in a browser on the local filesystem. Keep this directory together. No server, login or internet connection is needed. The page shows the selected writing and a full-page view with the selected region outlined. Use **1:1** and scroll for original pixels. Click **Open scan** for the whole photograph. Beneath the line table, **Evidence, readers and files** gives the checksum, initial readings, source register and TSVs. Links marked ↗ may open an institutional site. The study pages are also available as [rendered HTML](guide/README.html).

Try these searches in **Flexible** mode. In **Literal** mode the exact spelling, capitalization and marks matter. Choose a reading list to see examples in comparative order. Reset clears that list and the filters.

| Search | Field | What to inspect |
|---|---|---|
| `dies conceptionis` | Expanded | The date of conception in the prose below the Ghent table. |
| `mater appellabitur` | Expanded | A female Aries forecast changes from having sons to being called a mother. |
| `fortunata dies` | Expanded | Three openings in the new selection. The two Venus entries give different judgments on marriage. |
| `kranck wirt` | Expanded | The event that starts the clock in the German lunary. |
| `impregnat steriles` | Diplomatic | Both baths appear despite the capital M in one and the long s in both. Look immediately after the phrase. |
| `alas donas` | Diplomatic | Two different predicates in one Occitan hand, one about desire, the other about an obstruction. |
| `♡` | Diplomatic | Two outlines in different syntactic positions on 28v. Look up `cor` in the expansions to see the inferred reading among other matches. |
| `complexio` | Expanded | The four Vienna captions and Ghent’s Aries description of a person. In Diplomatic try `ꝯpl’o`. |
| `in dem monat soltu` | Diplomatic | Six months in one German regimen. Compare the change to *Du solt auch* within the entries. |
| `so der mon newe ist` | Expanded | One German clause split over two rows. A word split over a line, as in *con / cebre*, must be searched in parts. |

## Witnesses

The dates below belong to the copies, irrespective of how much earlier the works were composed. Click the case name for shelfmark details, selection history, direct source links, variant readings and the limits of attribution. Every individual image URL and local filename is paired in the register for its case.

| Case and record | Copy and selection | Blocks / rows | Image collection and register |
|---|---|---:|---|
| [Vienna, ÖNB Cod. Ser. n. 2644](cases/latin/notes.md) | 1380–99, northern Italy. Latin *Tacuinum*, fruit captions 4v–6r | 4 / 20 | [224 canvases](cases/latin/originals/vmanifest.json) · [ÖNB](https://api.onb.ac.at/iiif/presentation/v3/manifest/DTL_3506830) · [files](cases/latin/sources.tsv) |
| [London, Wellcome MS.336](cases/italian/notes.md) | Late 15th c. Italian herbal, possibly northern, 1r–v. Undated labels retained | 5 / 20 | [220 scans](cases/italian/originals/b18763571.pdf) · [Wellcome](https://iiif.wellcomecollection.org/pdf/b18763571) · [files](cases/italian/sources.tsv) |
| [London, Wellcome MS.418](cases/occitan/notes.md) | Mid-15th c. Occitan, [27r supplement](FERTILITY.md) and complete main column of 28v, two works | 9 / 42 | [74 scans](cases/occitan/originals/MS418.pdf) · [Wellcome](https://iiif.wellcomecollection.org/pdf/b19295121) · [files](cases/occitan/sources.tsv) |
| [London, Wellcome MS.626](cases/french/notes.md) | c. 1470, northern France. Middle French, starch and opening of *antimonium*, 10r | 2 / 52 | [646 scans](cases/french/originals/MS626.pdf) · [Wellcome](https://iiif.wellcomecollection.org/pdf/b32892366) · [files](cases/french/sources.tsv) |
| [Cambridge, University Library Add. 9309](cases/english/notes.md) | 15th c., England. Middle English remedies under two headings, 4r | 1 / 16 | [77 views](cases/english/originals/manifest.json) · [Cambridge](https://cudl.lib.cam.ac.uk/iiif/MS-ADD-09309) · [files](cases/english/sources.tsv) |
| [Heidelberg, Cod. Pal. germ. 5](cases/german/notes.md) | First quarter 15th c., Bavarian writing. Body lookup, lunar timing and monthly regimen, 13v, 14r, 15v, 16r, 17r–v | 13 / 118 | [166 canvases](cases/german/originals/manifest.json) · [Heidelberg](https://digi.ub.uni-heidelberg.de/diglit/iiif/cpg5/manifest) · [files](cases/german/sources.tsv) |
| [València, BH Ms. 838](cases/baths/notes.md) | 15th c., before 1494, probably Naples. Latin bath poems and index, 1v, 2v, 3v, 20v | 4 / 52 | [86 views listed](cases/baths/sources.tsv) · [Somni](https://weblioteca.uv.es/cgi/view.pl?source=uv_ms_0838&div=8) |
| [London, Wellcome MS.49](cases/obstetrics/notes.md) | c. 1420–30, Central Europe. Latin childbirth captions, conception, zodiac and lunar wheel, 38r–v, 43v, 45r | 5 / 44 | [154 scans](cases/obstetrics/originals/MS49.pdf) · [Wellcome](https://iiif.wellcomecollection.org/pdf/b19684915) · [files](cases/obstetrics/sources.tsv) |
| [Heidelberg, Cod. Pal. germ. 644](cases/paired/notes.md) | 1450–70, southern Germany. German illness lunary, 9r and 10r, and Latin parallel of the London zodiac verses, 114v–115r | 4 / 28 | [386 canvases](cases/paired/originals/manifest.json) · [Heidelberg](https://digi.ub.uni-heidelberg.de/diglit/iiif/cpg644/manifest) · [files](cases/paired/sources.tsv) |
| [Ghent, MS 5 (416)](cases/ghent/notes.md) | 1471–79, probably Bruges. Latin. Moon and birth, Aries and Taurus, choosing days, planetary verses and a worked chart, 12r, 145r–146r, 153r–154r, 214v–215r | 15 / 125 | [219 canvases](cases/ghent/originals/ghent.json) · [UGent](https://adore.ugent.be/IIIF/manifests/archive.ugent.be:5370355C-E414-11E2-B312-68C997481370) · [files](cases/ghent/sources.tsv) |

## What changes from one passage to the next?

**Naming and description.** In [Vienna 4v](index.html#latin/t04v) a name above the picture returns under it with *recentes*, “fresh”. The first two captions use *meliores* to introduce a preference. [5v](index.html#latin/t05v) switches to *Electio* and *odorifera sunt meliora*, “the fragrant ones are better”. The neuter plurals agree with *Persica*. One line later the same descriptive stem in *cum uino odorifero* goes with wine in the ablative. A stem might describe two different ingredients on one page. In the [Italian opening](index.html#italian/camomila) a tiny detached c may finish the name *Camomila*, also written below the stem. In Occitan *autramēt* on [28v.9](index.html#occitan/mayre) probably links alternative names. A list of names alone loses these distinctions.

**Qualities and degrees.** On [4v.2](index.html#latin/t04v) *ca: ⁊ hu. in pº* has one visible ordinal. Both qualities may share it. [5r.2](index.html#latin/t05r) supplies each with its own degree. The contraction *friā* on 5v contrasts with *frigida* on [6r](index.html#latin/t06r). On [French 10r, col. a, 1–3](index.html#french/a) a qualifier split over a line describes intensity without an ordinal. In [col. b, 2–3](index.html#french/b) *chault et ſec · ou / quart degre* puts the ordinal in letters. On [Italian 1v.1](index.html#italian/camomila) a descending stroke with a small circle stands before *grado*. The faded degree on 1r cannot be recovered by carrying that value backwards.

**Instructions and measures.** In [English 4r](index.html#english/four-r), lines 4 and 7 introduce complaints with *ffor*. *Take* starts the next row in both cases. Line 12 has a probable *Anoþ(er)* and a fresh *take* after a completed instruction. In 13, repeated *gᵒte wyȝte* makes a one-to-two relation more secure than the expansion of the unit or the material names. The same verb on 14 and 17 continues the process. French *on met* and *y remet on* at a4 and a12 alternate subject position. German [January](index.html#german/january) starts with the time, then *soltu*, “you should”, with the infinitive following later. These contrasts concern particular genres and constructions. English also has a modal ending, *þow ſhalt*, and the [German guide](index.html#german/guide) also has imperatives.

**Paragraphs, pictures and leaves.** The German [March](index.html#german/march_a) splits *Du / solt* across columns. [June](index.html#german/june_r) needs the infinitive at the top of the verso. A French picture on a preceding page may anticipate the next entry, though the assignment is uncertain. [London 38r](index.html#obstetrics/birth) has three horizontal captions above four frames. Some regularities have stronger controls. The German diagram's lettered locations lead to corresponding entries, while the paired Latin [zodiac texts](COLLATION.md) put the same lines in different page layouts.

**Who is responsible?** One German copying hand has both the nearly fixed monthly opening and the differently organized body lookup. The catalogue distinguishes two hands elsewhere in MS.418, yet the same second hand writes both *Item* on 27r and *Ayga* on 28v. Local variation can therefore follow a change of text. The change between *Pruna* in the Vienna index and *Brugna* on 6r could reflect an exemplar or a writer. The differences between the zodiac copies cannot identify which scribe introduced a variant. Bavarian spelling has catalogue support, while an exact Veneto origin has weaker support. There is too little independent replication to assign a formula exclusively to a language, region, individual author or individual scribe.

See the [method and review decisions](METHODOLOGY.md) before treating a spelling or expansion as a countable observation.
