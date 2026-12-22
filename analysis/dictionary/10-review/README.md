# Voynich Dictionary

[Read this guide with MS 408 Forms](../../font/notes/index.html#analysis/dictionary/10-review/README.md) · [Font and coverage](../../font/README.md)

In **Sign groups → Group 3**, choose **G3a ■₁** without a left loop, **G3b ■₂** with a left loop or **G3u ■?** for an unclear tip. [Compare the two photographs](visual/reader-guide/index.html#G3) · [Reviewed locations and method](visual/g3/README.md)

[Compare G7 forms](visual/g7/index.html) · [Evidence and exceptions](visual/g7/README.md) · [Runs with the forms distinguished](visual/g7/runs.tsv)

In **Sign groups → Group 7**, choose **G7a △** for a compact right arm or **G7b ◬** for an extended one. G7m keeps intermediate spans, G7u unclear ink and G7x challenged identifications. Select **Words containing this form** to see it in context. The comparison includes later additions from the visual book.

[Illustrated sign guide](visual/reader-guide/index.html) · [Reader instructions and examples](visual/reader-guide/README.md)

Open **Voynich Dictionary** on the virtual desktop. The same launcher runs from the project with `analysis/dictionary/10-review/launch.sh`. This opens a local editor in Chrome. It uses Python 3, Pillow, Node.js, a user systemd session and the ordinary Yale TIFFs in the project.

**Visual dictionary** and **Lines** default to the [visual book](../../parallel/index.html). The desktop service loads the book’s [current positions](../../parallel/inventory.cjs) through [current_inventory.py](current_inventory.py). It counts a joined outline once and counts each part of a split box separately. The [sign gallery](visual/symbols/index.html) and its [tables](visual/symbols/README.md) use the same positions. Treat these as proposed readings of the photographs.

Try **Sign or G-code → G26**. At [ink 114017005](../../parallel/index.html#114/0/114017005) the book shows G26 while the earlier proposal remains held aside. Compare the two parts of [195038015](../../parallel/index.html#195/0/195038015/1) and the three numbers for one G6 at [201024023](../../parallel/index.html#201/0/201024023). The **Sign groups** filters include reviewed G3, G7, G9 and G63 variants. G13 has separate filters for slant count and reviewed return tips. A question mark on a G13 with zero separate slants leaves the internal division open.

Use **Sign readings → Proposals and saved edits** to inspect the working index. The editor saves assignments against the original numbered boxes. A save changes the working index and preserves the published reading until the book is rebuilt. **Board**, **My dictionary**, word boundaries, word groups, page examples and the review ledger retain their original scope. Reload the editor after rebuilding the book.

All 213 photographs have a completed page review. See the [counts and worked example](visual/README.md), [scan ledger](visual/progress.csv) and [Claude Code handover](CLAUDE-HANDOVER.md). Run `python3 check_visual.py --complete` here to check the current files and links against the saved ledger. After changing decisions or releasing corrections use `python3 indexing.py` to regenerate the counts before checking.

- **Visual dictionary** opens the [two linked visual dictionaries](visual/README.md). Find a numbered location with **Ink number** or a whole candidate with **Word number**. Try 19901709 and open its word group. **Progress** lists the page reviews. **Page notes** shows the survey for each scan. The [old automated proposals](corpus/README.md) are retired. Do not use them to select, group or count signs.
- **Lines** shows the linked segments across the manuscript, including the [44 earlier hand-indexed lines](pages/README.md) on f1r and f1v. Each line stands on its own.
- **Board** opens on [unresolved dictionary comparisons](comparisons-63-71.md) (see also [53–62](dictionary-doubts.md)). Each saved group has a preview. Held aside is its own review group next to Group 1 and preserves the uncertainties in individual notes. Expand a group, then click a tile for neighbouring lines. **In order** restores every available [fixed number](board.json). **Windows** shows available scan regions, some of which include several forms. Group assignments take precedence over the review queue. Examples keep their numbers when their group or scan availability changes.
- **Compare** starts with the first open distinction. Next question skips answered questions, including Unsure, and reference examples. Choose a saved comparison or a reference manually from the menu. Together, Separate and Unsure save immediately. A choice includes any note in the box. Use Save note to keep a note on its own.
- **Folios 7–8** shows the [32 selected locations](../../opening-forms/loop-review/spots.tsv). Choose Assign group to see nearby lines and give the example a group name or observation. The optional preview applies only to unreviewed examples in this set and requires an explicit save. The [proposed split](../../opening-forms/loop-review/grouping.tsv) makes no decisions on other pages.
- **Earlier windows** opens with the Raised filter. Choose All forms for other windows. Rescan folder loads additional complete files that match the [Yale index](../../../index.csv) by size and SHA-256. It searches only the [existing 27,542 windows](../09-structures/crests/observations.csv). The [3,050 raised-mark candidates](../../opening-forms/loop-review/queue.csv) are earlier visual leads. A window may contain multiple forms or part of a sign. Where selected details already exist, use their individual buttons. In particular window 1349 links to two independent locations. Images retain their original orientation. The guide marks the earlier window, which can leave the raised stroke above its top edge. See the [earlier reader codes](../09-structures/crests/read.md).
- **My dictionary** lists saved comparisons and assignments. Filter by group, select a record to revise it, or use Undo last save to reverse the latest edit, including a batch.

For a grouping supplied in chat, use [board.json](board.json) for 1–71. Higher numbers use the key `ink-N` with the actual number in place of N. Verify the rectangle against [the lines](pages/) or [the visual index](visual/index.json) before saving. Use the existing editor save operation with those image IDs for group assignments and the pair ID for an explicit comparison choice. An optional variant field keeps distinct forms within a shared group, as for 13, 59 and 60. See the [small oval comparison](a-o/README.md) for 56–58. Group assignments do not erase pair decisions. Preserve prior notes and leave unmentioned numbers unchanged.

## What goes into Compare

The [question list](questions.json) groups the [first three pairs](../../opening-forms/loop-review/next-readers.md) and [eight further examples](more.md) by the distinction being tested. The bare and marked low bars follow the [earlier grouping](../../opening-forms/loop-review/grouping.tsv) for queue selection. More instances of that distinction belong under Reference only. No vote is inferred from this.

Keep related groups side by side. For a doubt about a saved group, set `compareGroup` in [doubts.json](doubts.json) to show its preview on the same row. Register paired saved groups together in `neighbours` in [app.js](app.js). For a new crop, check the question list first. Add its pair ID to the existing distinction if it repeats one. The editor offers one available pair per open distinction and skips the entire question if any of its pairs has a choice. Add a new question only for a specific difference that could change a lookup. Keep controls, ink-quality checks and supporting examples under reference. These Board comparisons are selected manually. Keep the earlier image search retired.

## Research data

The editor creates `decisions.json` here on the first save. Its `decisions` object holds the current decisions keyed by location or comparison. Each entry has a label, note, time, source and an evidence list with the original file, URL, checksum and rectangle. Coordinates are zero-based original pixels with exclusive right and bottom edges. Compare results apply to the particular pair. Neither matching labels nor a Together vote demonstrates character identity. Prior observations remain separate.

Every save replaces the file atomically and records the previous values under `history`. Refresh an older tab after another tab has saved. Export saves a snapshot without edit history. Import accepts these snapshots and the private viewer's JSON exports, including its separate comparison format. Imports skip existing entries and require confirmation. Legacy Group and Separate choices refer to the f7r hook. The private site and local editor have separate storage.

The service listens on loopback only. Reopen it with the desktop launcher after signing back in. To stop the service run `systemctl --user stop voynich-dictionary-inventory.service`. Run `python3 -m unittest -v` in this directory to test against temporary data. The pixel comparison test requires the original 38 example and pair images. The additional comparisons are checked directly against the local TIFFs.

## Earlier openings

Check [the illustrated study](../../opening-forms/index.html) and [the saved board](decisions.json) before selecting any new question. A high right loop returning across one long upright into a left hook belongs with [Group 7 for lookup](group-7.png). Preserve differences in width, the upper left and dots. Those alone do not reopen this question. The [reference list](openings.json) uses the study's detail letters and original Yale rectangles. The editor keeps close recrops out of new board questions when at least 75% of each rectangle overlaps on the same scan. This catches repeat locations only. A different location needs visual checking against the group.

See the [correction and decisions](comparisons-63-71.md#correction-and-decisions). The earlier screenshots record the board before review.

## Page by page

The Lines tab retains the earlier open comparisons. [Current page log](pages/README.md). Each pages/NNN-LL.json records one line. The editor extends the [original board numbers](board.json) in memory with the first field of each forms row. The next fields are the region number within the earlier map row (mapRow, default A plus the line number), original pixel rectangle, proposed group and observation. Keep 1068–130230 retired. Use fresh numbers after the current visual series. Never renumber earlier ink. Link a reused location to its original number. Check the original studies, saved decisions, held cases and prior page proposals before posing a question. Keep repeats as references. A close match gets a working group without a vote. Include only a new distinction the reader could reasonably resolve.

The line files preserve provisional assignments. The editor shows these under Working when a detail is opened. Explicit decisions in decisions.json override them in the working index. The review buttons save only the remaining unanswered targets. For chat replies use the editor save operation with the keys in the live catalog's board, which includes the page index. Export covers saved decisions. Keep the page files with the project when changing machines. Reopening the editor or rescanning loads added lines as their images become available.

Treat every line independently. Never join sequences across a line break. A tail from an adjacent row can obscure ink. Record that in the observation without assigning it to the obscured form. The strip keeps adjacent lines visible for checking those boundaries.

For questions about a detail within an established group, keep the parent proposal. A choice can carry a third array with a variant name for each target. The optional guides object in a question maps a target number to the small rectangle shown on its comparison card. The strip, full index and saved evidence retain the whole form.
