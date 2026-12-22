# Describing a drawing: the coded sheet

Describe **what the eye sees on the drawing**, not what a plant of some kind ought to have. The drawings are simple; read lines literally. Do not try to identify the plant.

- *Terminal body*: each separate body at the end of a stalk (flower, bud, fruit or seed head). A composite head counts as one body.
- *Blade*: each separate flat green unit, whether a botanist would call it a leaf or a leaflet.
- *Ring of blades*: three or more blades from one level of an axis.

One line per drawing, tab-separated, one code per column. Append `?` to a code when you are not sure (for example `opp?`). Use `h` when the part is cut off, hidden or unreadable. Use `x` when the question does not apply because the part is not drawn.

| Column | Question | Codes |
|---|---|---|
| id | the drawing's number | |
| root, stem, leaf, flower, fruit | is that part drawn? | y / n / h |
| show | what the drawing shows | whole (underground and above-ground parts joined) / above (above ground only) / under (underground only) / organ (one detached part) / pieces (several separate parts) / notplant |
| rootform | underground part | tap (one tapering main root) / many (several equal thick roots from one point) / tuft (fine roots only) / horiz (horizontal body, with or without roots below) / round (one rounded body) / lumps (several swellings or finger-like bodies) / fork (thick body divided into 2–5 limbs) |
| stems | stems rising from the crown | 0 (leaves only) / 1 / 2 / 3 (three to five) / 6 (six or more) |
| join | where root and stem meet | plain (continuous) / line (drawn line, ring or collar) / step (abrupt shoulder or platform) / cut (flat cut surface from which shoots rise) / scales (scales or leaf bases) |
| runner | runners | none / plantlet (ends in a second small plant) / ext (sideways extension without plantlet) |
| habit | main stem | unb (unbranched to the top) / upper (branches only in the upper third) / lower (branches from the lower half) / fork (forks once into 2–3 equal arms) / basal (no leafy stem, everything from the base) / wind (winding or trailing) |
| branch | arrangement of branches | none / opp (opposite pairs) / alt (one at a time) / ring (several from one level) / repeat (repeated equal forking) / irr (irregular) |
| surface | stem surface | plain / hair / thorn / joint (rings or swollen joints) |
| where | where leaves sit | base / stem / both / top (only under the flowers) |
| insert | how blades sit on the axis | opp / alt / ring / mixed (pairs below, single above) / unclear |
| attach | how a leaf joins | stalk / sessile (no stalk) / clasp (surrounds the stem) / centre (stalk meets the middle of the blade) / mixed |
| divide | how a leaf is divided | undiv / lob (less than halfway) / cut (more than halfway, parts still joined) / f3 / f4 / f5 / f6 (six or seven) / f8 (eight or more) separate blades from one point / r3 (1–3 pairs) / r7 (4–7 pairs) / r8 (8 or more pairs) of separate blades in two rows / fine (repeatedly divided into fine segments) / two (two clearly different forms on one plant) |
| ringend | where blades form a ring, does the axis go on beyond it? | on / end / x (no ring) |
| outline | outline of one blade | thread / narrow (over 4 times as long as wide) / oval / round (or kidney) / heart (notch at the stalk) / arrow (backward pointing lobes) / wedge (or fan) |
| margin | edge of the blade | smooth / fine (small teeth) / coarse (large teeth) / scallop / spine |
| veins | veins drawn | none / mid (midline only) / par (parallel lengthwise) / side (side veins from a midline) / rad (from the stalk point) |
| change | leaves going up the stem | same / smaller / differ (other shape) |
| pos | where terminal bodies sit | one (one at the top) / ends (each ends its own branch) / cluster (dense group at the top) / spike (along an upright axis above the leaves) / axil (in leaf angles) / basal (on leafless stalks from the base) / side (hanging on one side of a curved axis) |
| count | number of terminal bodies | 1 / 3 (two or three) / 7 (four to seven) / 20 (eight to twenty) / 21 (more than 20) |
| form | main kind of terminal body | petals (3–7 separate broad petals) / rays (8 or more narrow rays round a centre) / tube (tube, bell or trumpet) / ball (closed ball or bud) / brush (tuft of threads) / lip (irregular, two-lipped or hooded) / dots (beads or dots) / cup (cup with something projecting) |
| petals | if separate petals, how many | number, or x |
| under | what sits under it | none / teeth (cup with pointed teeth) / tiles (scaled or tiled cup) / collar (leaf-like parts) / ball (swollen ball) |
| form2 | a second kind of terminal body | none / round (round, smooth) / crown (round with crown, disc or teeth on top) / pod (long pod or horn) / spiny (spiny or bristly ball) / rib (ribbed or segmented) / bunch (bunch of small round bodies) |
| climb | climbing organs | none / tendril / wind (the stem winds) / hook (hooks or clinging rootlets) |
| marks | marks on blades | none / one (one mark per blade) / dots / band (coloured band, tip or half) |
| extra | non-plant attachment | none / animal / face / vessel |
| crootleaf | colours, as root/leaf/flower/fruit | e.g. `brown/green/blue/x` |
| name | does readable writing on the picture name the plant, or did a plant, manuscript or published identification come to mind? | `-` or the words |
| note | anything that matters and has no column, 25 words at most, no plant names | text or `-` |
