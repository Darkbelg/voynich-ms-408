# Independent visual survey

The user wants every candidate inspected by eye, one by one. Stay independent. Do not look at inventory, previous analyses, transcription, or other votes. No nested agents. Work from this folder. Read the project AGENTS.md. Before viewing your packet, read ../reader-guide/definitions.tsv and open ../reader-guide/key.png and ../reader-guide/variants.png via view_image. For packets 06 to 10 also use ../../../../parallel/review/late-guide/key.png and definitions.tsv for scans 159–206. No target variants have been assigned.

Open all 16 packets/NN-01.png through NN-16.png, one sheet at a time or in small batches. Inspect each individual tile and log before moving on. These are colour crops from the original ordinary Yale TIFFs, centred and where relevant turned to the indexed orientation. The number top left is serial, top right is ink ID. The pointer indicates the target's centre, the orange line indicates the approximate horizontal extent of the old guide (centre only on angled crops). Guides may be wrong. Inspect the ink itself. For clipped, tangled or doubtful outlines recheck the larger context using vips crop from the root images/ paths in packets/NN.tsv, use /tmp with your unique reader name. Avoid interpreting neighbouring strokes as part of this sign.

Compare the following visually, using NO measurements, counts of pixels, proportions calculated from boxes, code classification, position rules or automatic guesses.
- C compact. One full shaft and a nearby high right turn, a short span out and back across the shaft. A long flourish to the LEFT alone does not make an extended right arm.
- E extended. One full shaft with a conspicuously drawn-out upper arm out to the RIGHT and back. Look for an elongated open space under that arm. It can reach over the next low forms. Do not require particular neighbours.
- M intermediate. A clear arm between these forms, possible either way.
- U unresolved. Obscured ink, uncertain outline or direction, cropped, or identity in doubt.
- X appears different. Give visible reason e.g. two full shafts, actual crossing low bridge, different outline. Don't assume G7.

Use one evidence note per serial in English, brief but specific. Mention a characteristic visual detail or obstacle (right turn, return, shaft, join, eye, nearby ink). Distinguish the right span from a left hook. Example input format to the helper below (invented, not readings)
1 C Close right loop, low hook turns left
2 U Stain hides where return meets shaft
No boilerplate notes, ranges, shorthand expansion or generated decisions. Log YOUR OWN readings by hand in consecutive order, updating your file after each sheet or small batch. From this directory use
python3 record.py NNa <<'END'
...manually written lines...
END
Substitute your actual reader name like 01b. It appends to readers/NNa.tsv and attaches IDs and coordinates. Run it with empty stdin at end to check totals. To fix a specific earlier misread, edit only your own TSV, keeping sequence, ink and coordinates. Keep final message brief with coverage and any cautions. Do not send routine progress to parent.
