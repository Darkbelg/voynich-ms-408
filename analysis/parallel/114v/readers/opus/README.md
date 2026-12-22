# Claude Opus 5.5 inspection of f114v

Claude returned one unlabelled description for each of the 140 selected locations. The selection was the set of visible question marks after the first row review. Its first observations were kept separate from the [editorial assignments](../../decisions.tsv). Neither those assignments nor other readers' answers were in Claude's input.

| Lines | Numbers | Observations before examples | After examples |
|---|---:|---|---|
| 1–6 | 20 | [Text](raw1.txt) · [Run record](raw1.json) | [Stop report](stop1.txt) |
| 7–13 | 27 | [Text](raw2.txt) · [Run record](raw2.json) | [Stop report](stop2.txt) |
| 14–22 | 31 | [Text](raw3.txt) · [Run record](raw3.json) | [Stop report](stop3.txt) |
| 23–31 | 30 | [Text](raw4.txt) · [Run record](raw4.json) | No response on either attempt |
| 32–41 | 32 | [Text](raw5.txt) · [Run record](raw5.json) | [Stop report](stop5.txt) |

The [first task](task.txt) asked for visible contours in the original colour bands, then detailed views of the selected boxes. The [comparison task](compare.txt) added the reader’s own observations and the [illustrated definitions](../../../../dictionary/10-review/visual/reader-guide/index.html). Each phase ran in a fresh restricted Claude Code session. The files are the returned text and selected usage data. Run metadata reporting successful completion of a request does not imply a usable table.

No group labels came back from the second pass. Four second-stage responses covering 110 locations reported a safety classifier stop. For the other 30, on lines 23–31, I ended the unresponsive request after ten minutes. An unchanged retry timed out after another two minutes. Neither returned any output. Of the four stop reports, three described seeing the examples. The last band reported opening only the assignment. The client gave no diagnostic identifying the trigger. These were responses from the service, with no reported local file permission denials. Missing labels cannot be scored as agreement, disagreement or a decision to leave a sign unclassified.

## Evidence independent of group names

On [line 21](../../index.html#20202103) the first descriptions of 202021010 and 202021011 explicitly identify the possible shared outline. On [line 26](../../index.html#20202605) the first description of 202026023 notes several short strokes and a final rise. It gives no exact count. The two-slant count in the book is the editor’s judgment after other readers compared the photograph. On [line 40](../../index.html#20204009) the first description of 202040033 notes a pale rim and possible loss below the stems.

## Inputs and provenance

The [ordinary Yale TIFF](../../../../../images/202_114v_1006273.tif) ([Yale 1006273](https://collections.library.yale.edu/download/tiff/1006273), [source record](../../../../dictionary/10-review/corpus/sources.csv#L203)) is 2671 × 3697 pixels. Each pair of full-scale bands has left edges at x0 and x1221, widths of 1450 pixels, and y limits of 100–765, 415–1220, 900–1860, 1520–2400 or 2110–3210. The detail sheets give the location number and an orange rule at its original width scaled twice. Earlier readers could take their own details from the continuous TIFF. The fixed views and fresh contexts in this trial limit comparisons between the readers.

Claude Code 2.1.353 on 19 December 2026 reported claude-opus-5-5 for the first five runs. The client was limited to the Read tool, with restricted mode, no browser or MCP tools, no session persistence, high effort and a two-dollar list-price ceiling per call. The launcher asked it to read TASK.md or COMPARE.md and perform only that inspection. The recorded estimates do not establish an invoice.

Run `python3 packet.py` here to reconstruct the first inputs offline, or add `--comparison` for the extra comparison files. The [checksums](inputs.sha256) cover both sets. The script does not invoke Claude. The project stores original photography and generated photographic files outside Git. To rebuild the photographic keys first, follow the [guide](../../../../dictionary/10-review/visual/reader-guide/README.md).
