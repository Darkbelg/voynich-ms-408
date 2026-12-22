# Independent physical reading

Read AGENTS.md. Immediately read analysis/dictionary/10-review/visual/reader-guide/definitions.tsv and open both key.png and variants.png from that directory with view_image. Find your scan via index.csv. Use only its ordinary Yale colour original in images/, with the sheets. Work from the whole page then full-size neighbouring lines. Use your assigned geometry file in analysis/reading-book/evidence/ink/ as locator only. Do not look at transcriptions, reports, prior readings, other submissions or the viewer. Do not spawn. You may make temporary crops under /tmp with Pillow (use a unique prefix).

For all the assigned rows, record every appreciable physical interval between low bodies within a segment (after the ink number on the left in supplied order), clear or doubtful compared to nearby intervals. Allow protruding arms to overhang. Do not infer word status. An unlisted site will count as close. Mark unreadable areas as doubtful or state what is missing. Also note which rows appear to end a separate entry if any (check adjacent rows, stars, illustration, page geometry). For rings read the first 60 locations listed per row only, state direction and limits. Leave joins between segments and line wraps out of the gap lists. Confirm coverage and location IDs with the supplied file. Include specific stroke observations, illustrative measured gaps and coordinates in evidence per row. Preserve disagreements with the locator.

Write only YOUR assigned output in analysis/reading-book/evidence/ink/ as TSV with header
```
scan	row	clear	doubtful	entry	evidence
```
One line per sampled row. clear and doubtful fields are comma-separated ink IDs after which an interval appears, or '-' for none. entry yes/no/unsure. Avoid tabs or newlines inside evidence. Source links are already stored by scan in analysis/reading-book/layout/coverage.tsv. Send me a concise report. No external research. 
