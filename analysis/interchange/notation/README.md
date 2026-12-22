# A proposed key for the tall forms

[Open the illustrated comparison](index.html) · [Six examples on one sheet](key.png) · [Exact ink and crop boxes](panels.tsv)

Use a simple drawing in a close reading, and preserve the existing group as a search term. Apply the same visible change to the same part of each drawing. The green glyphs use [MS 408 Forms](../../font/index.html). The idealized curves do not fill gaps in the photographic evidence.

## Keep the observations separate

* Count the shafts reaching the level of the low writing. Follow each right turn and note where it crosses back. Record more than one turn if necessary.
* Record what is visible at each left tip. Use ₁ for a free tip and ₂ for an outward curve around a light centre. A solid spur, a faint line and conflicting judgments can all leave the presence of a loop unresolved. Preserve the reason. An unreviewed tip has no observation.
* A bar linking two cups can cross one shaft (◤) or two (◣), or sit to their right. Keep one location for a crossing, with the tall part and the low pair both searchable. Keep the two cups in that pair only once. The older [crossings study](../crossings/README.md) includes the adjacent control.
* Retain the right end, arm span and any breaks separately. Keep ▷ intact with any existing observations about its tip.

The [G3 guide](../../dictionary/10-review/visual/g3/forms.json) distinguishes the two left tips. The [G7 codes](../../dictionary/10-review/visual/g7/README.md) refer to the arm. For example, 203029001 has a compact arm [in the catalogue](../../dictionary/10-review/visual/g7/catalogue.tsv#L1798) but a disputed left loop [in the earlier notation](../crossings/labels.tsv#L23). I would retire the ambiguous shorthand △? in this comparison. I would write “compact arm, left spur, loop uncertain”. The long arm at 131008 occurs with a clear left loop and a filled right end. This is a reason to compare details separately without assuming that each has a different reading.

## The hardest case

![Two right turns at the start of f87v](tiers.png)

On [local f87v](../../../images/160_87v_1043429.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1043429)), 160001001, x771–1082 y371–541, a short right bend and a much longer arm appear on the same upright. The left return at about (818,438) curves into a second left loop. The longer arm reaches an eye near x1048 before coming back across the shaft near (824,484). The [existing entry](../../dictionary/10-review/visual/g7/catalogue.tsv#L1065) indexes the extended arm. Both earlier readers kept the upper bend in their notes. [Two fresh readers](readings.tsv) saw the two levels independently. I would retain both at a single ink location. This could be an elaborate single sign or a combination sharing a shaft. The distinction needs examples where the same surrounding strokes recur with the two parts separated.

The other ten locations come from [local f115r](../../../images/203_115r_1006274.tif) ([Yale](https://collections.library.yale.edu/download/tiff/1006274)). They illustrate prior [G3 examples](../../dictionary/10-review/visual/g3/examples.tsv) and the [whole-page comparison](../crossings/labels.tsv). The four further readings were chosen to test known difficult cases from those records. The readers had the same illustrated guide and ordinary colour scans. Their observations are recorded separately in summary form. This selection cannot estimate prevalence.

## Why preserve the search labels

The [earlier comparison](../../sign-families/occurrences.tsv) has 98 rows marked whole. Matching the third ink number in each to the G3 and G7 catalogues during this check gave 3 G3a, 2 G3b and 57 without G3 tags among the 62 ■ positions. The 36 △ positions had 35 G7a and one G7m arm labels. These counts describe the available tags at the time of the check. They do not measure tip frequencies. Additional annotations will change coverage. The [existing extraction](../../sign-families/make.py#L28-L36) checks for one character per displayed position. Inserting a literal subscript there would change the length. Keep subscripts as display details.

This helps distinguish close copies from exact visual matches. A shared loop in three families does not establish a shared sound, abbreviation or meaning. This comparison does not change any transcription.

[Source metadata and hashes](sources.tsv) · [Reader notes](readings.tsv) · [Build script](build.py)

Run `python3 build.py` here with libvips installed to check both originals, recount coverage and rebuild the offline page. The panel boxes give left, top, right, bottom in the original TIFF. Crop boxes use x, y, width, height. Photographs retain the original pixels and are scaled for display. The overview is a screenshot of the first 852 × 558 pixels at desktop width.
