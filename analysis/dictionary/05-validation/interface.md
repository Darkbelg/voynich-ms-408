# Reserve exchange

Only this note and progress.md are public until scored.md releases the work. Do not consume private/ before then. The orientation release will mirror [01's schema](../01-orientation/interface.md), including path base and mapping conventions. For input notes we use [01's reader format](../01-orientation/readers.md) with the reserve allocation only.

Neutral example of input syntax, using a fictitious scan

    999 box 80 20 180 400 90 Projections point right. Half turn less consistent with height distribution.

Coordinates in original pixels from upper left, right and bottom exclusive. Angle turns the view counterclockwise. This says nothing about reading order. Scoring takes a frozen 04 handoff, hashes and offline instructions. Do not send model output for the reserve.

[Orientation interchange v1](../01-orientation/interface.md) applies verbatim to private/regions.csv and private/scans.csv, paths relative to 05-validation. IDs have the same sNNN-NNN form. private/geometry.py supplies to_source(row,u,v) and to_view(row,x,y) for CSV rows. Reader notes remain separate. Only regions.csv is the proposed map, overlaps are not new occurrences. No files under private/ are released until scored.md.
