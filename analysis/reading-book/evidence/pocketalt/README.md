# Does the seventh location have to be G75?

**Read through G75 first at 146033001–007. Also search for the first six alone and with G13.** That last form is the strongest recurring alternative. The data support a unit of spacing. They leave open a variable ending, two elements written close together, or a family of different words. The comparison supplies no translation.

The target comes from the [earlier comparison](../../../../analysis/reading-book/evidence/carry/README.md). These are numeric leads from the current book, without new photograph judgments. Distances are horizontal box gaps in original pixels. Negative values mean overlap.

## Paired checks

* **Same beginning and following pair, different ending.** On [f114r line 17](../../../../analysis/reading-book/index.html#201/201017007/0), 201017001–009, x246–625 y1191–1275, the first six include G3a. A one-slant G13 follows G64 by 6 px with 49 px after it. On [line 25](../../../../analysis/reading-book/index.html#201/201025015/0), 201025009–017, x499–776 y1709–1805, G75 takes that place with −15 and 41 px. G2 and G296 follow both. Line 8 gives both outside spaces at 201008015–023, x750–1132 y634–717, with 42 px before the six, 1 px before a two-slant G13 and 47 px after. [Photograph](../../../../images/201_114r_1006272.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006272)
* **Six can stand alone.** On [f76r line 3](../../../../analysis/reading-book/index.html#137/137003021/0), 137003016–024, x820–1116 y390–468, plain G3 occurs in the six, bounded by 36 and 30 px. G87 is 2 px from G3. On [line 13](../../../../analysis/reading-book/index.html#137/137013030/0), 137013024–032, x1356–1681 y972–1063, the same six continue into G75 at −5 px before 39 px of space and again G87 then G3. Here the ring looks like a new opening in both. [Photograph](../../../../images/137_76r_1006210.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006210)
* **A possible final ring.** On [f106r line 8](../../../../analysis/reading-book/index.html#189/189008037/0), 189008031–039, x1590–1886 y657–759, G87 has 0 px before and 39 px after. Compare G75 at 189002034, x1381–1694 y267–396, with 0 and 48 px. Both have G3b. Only one such ring meets the spacing test after the six. [Photograph](../../../../images/189_106r_1006260.tif) · [Yale](https://collections.library.yale.edu/download/tiff/1006260)

## How often does the alternative work?

Among [350 occurrences](../../../../analysis/reading-book/evidence/pocketalt/sites.tsv), none has a 20 px gap inside the first six. One ends a fragment and one has an unresolved successor. G75 follows in **316/348** assigned cases, including 56/60 retaining G3a. All four G3a exceptions occur on f114r.

* Require −25 to 6 px before the seventh site and 20–150 px after. Of 216 assigned sites, 212 are G75, three G13 and one G87. Requiring 20–150 px before the six as well leaves 131, two and one. For just the final four of the six, G13 accounts for 11 of the [14 alternatives](../../../../analysis/reading-book/evidence/pocketalt/analogues.tsv), all eleven on scans 195–204.
* Ten assigned successors have at least 20 px **before** them. Eight then have a close interval, three G2, two G1 and three G87. None is G75. Standalone G57 follows nine times but never has 20 px after it. Check longer continuations before treating it as an alternate ending.

Predict G75 versus any other assigned successor with one development band withheld at a time. Use the fraction following the matching suffix in the other bands, adding one example of each outcome, and hide distances. Using the last two locations already predicts G75 every time, as do all six. Six lower mean squared probability error from 0.10108 to 0.09270, only slightly below four at 0.09367. **No additional correct choices.** Two bands account for 329/348 targets. This retrospective comparison tests the next location, not the number of words.

## Reproduce

From `analysis/reading-book` run `python3 -B -m evidence.pocketalt.test > evidence/pocketalt/results.txt`. [Script](../../../../analysis/reading-book/evidence/pocketalt/test.py) · [Counts](../../../../analysis/reading-book/evidence/pocketalt/results.txt) · [Input](../../../../analysis/reading-book/readings.js) · [Source register](../../../../analysis/dictionary/10-review/corpus/sources.csv)

Use [model.py](../../../../analysis/reading-book/evidence/model.py) straight rows without bad joins, within fragments, ignoring dots. Exclude all reserve and partial scans plus 129, 130, 140 and 152. Match firm G1, G87, G3, two separate G296 and G64, pooling recorded variants. G13 stays expanded inside one physical site. Numeric columns list group identifiers. The box spans the matched suffix and up to three more sites. The table labels the first gap of at least 20 px before or after the seventh site. The stricter counts above also bound both widths.
