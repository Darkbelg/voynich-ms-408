# Independent reading of the colour photographs

Work in analysis/cup-audit/. Read only this assignment, your own packet and sheets, the specified dictionary, and originals if necessary. Do not consult transcriptions, other readers, results or outside sources. No delegation. Your packet number P is a three-digit number. For side a or b, save readers/Pa.tsv or readers/Pb.tsv respectively.

**Start with the illustrated dictionary.** Read these definitions and actually view both labelled reference images before the targets. All paths below are relative to analysis/cup-audit/.

- Through packet 132 use ../dictionary/10-review/visual/reader-guide/definitions.tsv, ../dictionary/10-review/visual/reader-guide/key.png and ../dictionary/10-review/visual/reader-guide/variants.png.
- For packets 133–227 use ../parallel/review/late-guide/definitions.tsv, ../parallel/review/late-guide/key.png and ../dictionary/10-review/visual/reader-guide/variants.png. For packets 215–221 use design/key.png and design/variants.png in place of the two images, to exclude the test items.

Use tasks/P.tsv to find the required plates. Open each plates/NNNN.png, where NNNN is the **four-digit sheet number** from column 1. Each sheet has 4 columns and 6 rows, read left to right then top to bottom. Include all 24 tiles except the final blank cells of sheet 0906. The dark red ticks **closest to the photograph** mark the requested interval horizontally and vertically. A second red line across the gutter belongs to the next picture. These ticks locate the ink, they can cut through a stroke. Source coordinates and angle in the packet are in original pixels and degrees, relative to each TIFF. Photographs are rotated to near horizontal where necessary.

Read the target span between these ticks only. A span may include any number of outlines. Use the dictionary immediately. A shared stroke across two tops gives G2, two upper tips separated even when touching below give G296+G296. Count those already under a raised mark, the feet of crossed forms, shaft feet and the lower portions of following loops with their own construction, without duplicating them. Do include those forms if themselves targeted. Look for an extra little curve inside a wider span. For stray, damaged, faint or misaligned ink, record uncertainty. Do not infer word, letter or meaning.

Write a UTF-8 TSV with a header and exactly these columns:
site	reading	confidence	observation
Use the unique numeric site from column 3 of tasks/P.tsv. Give each reading as a G code or + sequence (G296, G2, G296+G296, G2+G296, G5, G57 etc). Use NONE if entirely part of a neighbour, ? if you cannot give a reading. Confidence clear, likely or unsure. Give a brief visual reason, e.g. 'tips apart, low join before oval', 'bar ends before third scoop', 'right foot of crossing'. Keep the evidence specific, especially where uncertain. Do not use any code to infer readings. You may use code to format, transcribe and validate your own readings. Run python3 check_reader.py readers/Pa.tsv (or Pb.tsv) from this directory. Only write your assigned file. Final reply should be very brief with file, number and issues. No progress notes needed.
