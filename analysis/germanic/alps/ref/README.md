# German witnesses between the Alps and Bohemia

The [ReF headers](census.tsv#L190) assign **two texts to Bohemian–Moravian German**. Both leave the writing place blank. F329 is a late 14th-century manuscript of the *Hieronymusbriefe*. Prague is the publication place of the cited 1880 edition. F332 is the early 15th-century *Bergrecht*, ff. 43v,27–70v,11. Its date field gives both the second decade and 1400–1407. Kutná Hora is the archive location. Neither header supports calling its writing specifically Prague German.

F332 f. 44r, line 7, XML t106–115 [in row 14](data/ref_F332_diplomatic.txt#L14) has *vnſˢn getrewen ꝑkleuten*. The [marked version](data/ref_F332_marked.txt#L14) expands the first word to *vnsern* and leaves *ꝑkleuten*. The [broader conversion](data/ref_F332_expanded.txt#L14) gives *perkleuten*. F329 f. 1va, line 22 [in row 90](data/ref_F329_diplomatic.txt#L90) has *vorweyſet*. The XML header at `ref-mlu/F329.xml`, notes-transcription, identifies *vor-* for *ver-* at 001va,22. These examples show why regional spelling and the choice of marks expanded can affect a German comparison. They give no evidence that MS 408 drops a vowel from *ge-* or comes from this region.

## Selection

The [31 new witnesses](regions.tsv) include fourteen Bavarian, two Bohemian–Moravian and fifteen neighboring comparisons in East Franconian, Swabian and High Alemannic. The labels describe the written language. In the [190 CorA headers](census.tsv) I used language-area or, for a dash, language-region. I selected manuscripts in the ReF half-century bands 14,2 through 15,2. F094 has additions through 1530 and is excluded. F092's date conflicts with the later events in its title, both within the century. F133's date says 1447 despite its 14,2 band. F004, F005 and F309 have fewer than 5,000 diplomatic words.

For specific places use the text-place field. [F019, F022 and F025](census.tsv#L14) give Vienna, Vienna and Munich. [F040](census.tsv#L28) combines charters from Hall, Brixen, Meran, Innsbruck and Vienna. [F308](census.tsv#L177) gives Nuremberg. Western comparisons include [F089](census.tsv#L58) at Lucerne, [F113](census.tsv#L73) at Ulm, [F118](census.tsv#L76) at Constance and [F133](census.tsv#L85) at Augsburg. Keep question marks in other assignments.

Reuse eight [earlier selections](../../ref/works.tsv) without counting them again.

| Earlier IDs | Basis |
|---|---|
| [F001 and F007](census.tsv#L2) | Central and North Bavarian. F001 suggests Regensburg with a question mark. F007 gives no writing place. |
| [F116 and F120](census.tsv#L75), [F137](census.tsv#L86) | Swabian or East Swabian. F116 gives Buchau near Biberach, F137 Augsburg. F120 leaves the place blank despite *Ulmer* in its title. |
| [F088, F091 and F096](census.tsv#L57) | High Alemannic comparisons with no writing place given. |

Leave out F073 and F205 (prints), F219 (South Rhine Franconian) and F292 (Silesian, 1495–1505).

## Source and checks

Wegera, Solms, Demske and Dipper, *Referenzkorpus Frühneuhochdeutsch*, v1.0.2 (2021). [Zenodo](https://zenodo.org/records/5793616) ([offline record](../../ref/originals/record.html)), [XML](https://zenodo.org/records/5793616/files/ReF-v1.0.2.tar.gz) ([offline archive](../../ref/originals/ReF-v1.0.2.tar.gz)), [source ledger](../../ref/sources.tsv), [CC BY-SA 4.0](../../ref/LICENSE). The [witness table](witnesses.tsv) gives exact archive members.

Run `python3 -B census.py` and `python3 -B build.py` in this directory. The [four layers](works.tsv) use the [same extraction rules](../../ref/README.md#reproduction). Across 75,363 rows, removing spaces makes the diplomatic and editorial versions identical. All layers hold [230 residual differences](residual.tsv) to their diplomatic text. The marked and expanded versions retain editorial divisions and can change spelling as well as expand abbreviations.
