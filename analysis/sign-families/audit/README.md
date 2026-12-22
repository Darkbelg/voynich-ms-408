# Audit of two seven-symbol sequences

Run `node analysis/sign-families/audit/audit.cjs` from the project root (Node 22). [matches.tsv](matches.tsv) keeps every location with its original pixel rectangle, ink numbers, physical row, segment, run, boundary record and links to the local Yale photograph and its original URL. **Filter on `selection = index` for the recorded order.** See the [Yale manifest](../../dictionary/10-review/corpus/sources.csv) for image sizes, retrieval dates and checksums. The optional command `bash analysis/sign-families/audit/details.sh` reproduces the eight colour details with libvips.

| Recorded sequence | Whole runs | Clear on both sides | Clear and segment edge | One possible gap | Two possible gaps | Embedded | Split across runs or segments |
|---|---:|---:|---:|---:|---:|---:|---:|
| ◇▲■◆●★✚ | 62 | 14 | 2 | 21 | 25 | 0 | 0 |
| ◇▲△◆●★✚ | 36 | 16 | 0 | 8 | 12 | 1 | 0 |

The gap columns describe whole runs. A possible gap on one side and a segment edge on the other counts under one possible gap. The 99 indexed occurrences span 34 scans. None of their seven displayed symbols carries the viewer's tentative flag. This tests the book's annotations. The counts do not establish word boundaries, character counts or meanings.

- The extra **embedded** example on [f115r, row 29](details/203.png) starts at x1183 and has another ★ at x1379–1415. The register keeps all eight together in [run 20302906](../../parallel/115r/runs.tsv#L298). The immediately preceding run 20302905 has the seven-symbol sequence.
- One more **tentative, position-dependent** candidate occurs on [f114v, row 14](details/202.png) at x1353–1566 y1029–1143. The high return reaches left over a lower ring. [Run 20201405](../../parallel/114v/runs.tsv#L124) lists ◇△▲◆●[★]✚. Ordering the projected centres from left to right places the ring before the shaft, giving ◇▲△◆●[★]✚. The top of the stack looks filled. Keep this case separate from the 36. Neither sequence determines pen order.
- The horizontal alignment alone misses **two turned whole runs** on f86v, both with ■. [Run 15706003](../../dictionary/10-review/visual/readings/157.txt#L604) is turned −90° and [15707103](../../dictionary/10-review/visual/readings/157.txt#L717) is turned 180°. They are in different positions on scan 157.

## Search and repeated views

The script runs the [viewer](../../parallel/viewer.js) with its default separate slants, including local revisions, joined records and split parts. All 213 scans were included. The 162,162 location records in the book and 5,143 [outside the page outlines](../../parallel/outside.csv) account for the original 167,305 indexed locations. The latter have no symbols in the book. Set-aside marks have no projected symbol. Displayed question marks, features and digits stay in the search as literal symbols, never wildcards. The script checked 176,553 displayed tokens in 39,608 nonempty runs. All 41,461 source runs, 8,587 segments, 4,564 rows and 19,849 doubtful gaps reconcile with the [visual index](../../dictionary/10-review/visual/totals.json).

The search uses each run, then every physical row in [batch order](../../dictionary/10-review/visual/batches.json), including the closing seam of each ring. Segments without a row stay separate. The script also compares horizontal display centres, local axes of turned runs, and both recorded and displayed orders in [aligned rows](../../parallel/lines/layout.js). The `orders` column records which searches found a location. These use the same source annotations. The script merges hits with identical ordered ink numbers on the same scan. `boundaries` paths are relative to the [visual index directory](../../dictionary/10-review/visual/).

No second whole match was found among the [linked repeated views](../../dictionary/10-review/visual/overlaps.json). The `incoming` column flags intersections with comparison rectangles, which often include adjacent lines. It does not assert that every such rectangle depicts the same ink.

- [15101509](details/151.png) has a portion of its low curves visible in [14990401](details/149.png) through the opening by the star. The upper portion belongs to the line above.
- [15706003](details/157.png) reappears along the exposed edge in [16095203](details/160.png), also recorded at 16295203 and 16495203. Those guides fall outside the page outlines in the visual book.
- The [opening on scan 206](details/206.png) shows a ring and part of the neighbouring curves [on scan 204](details/204.png). The comparison rectangle only grazes the left edge of 20400302.

This audit checks the indexed sequence and selected ambiguous photographs. It cannot exclude unindexed ink or different readings of other forms. Input digest in script order (SHA-256) `0a40dae9e95feaf885d4dc868a26ca5c6d68c4e32592d6a092e41704efaff6e9`.
