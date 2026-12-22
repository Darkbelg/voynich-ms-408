# Independent visual records

Use only the original local Yale TIFFs (see index.csv), whole sheets and contiguous rows before details, including adjacent rows, figures, labels and turns. Use sips crops for temporary viewing in a unique directory under /tmp. No counts to identify matches, no transcription, project conclusions, invented meanings or automated shape matching. No subagents. Write ONLY your assigned JSON file here, other readers share this workspace. Make no changes elsewhere.

Find 4 to 6 distinct recurring stretches or constructions worth indexing by eye. Prioritize distinctive longer sequences and matches across different leaves or distant passages. Include shorter motifs where neighbours help distinguish readings. Never join separate labels into a line or call a repeated exposure independent. Prefer fewer good entries over weak fillers. Lead with visible differences. No required sign inventory or word size. For each entry supply at least two genuine visual parallels and a challenging comparison. Give tight boxes around the actual ink of interest (including ascenders and descenders), within broader surrounding windows. Anchor the first box on an especially legible example. The interface will display these boxes as the headwords, so box just the proposed repeated ink with ~5 pixels clearance, not a row, not multiple choices. Record uncertainty, plausible attachments and affected adjacent ink. If turned, give original coordinates and clockwise rotation to read. Inspect the chosen boxes visually. Preserve disagreement.

Return a JSON array, no surrounding text. Each object has these fields.

- title (short descriptive English name, specific enough to distinguish, no codes or folio)
- type (one of "Opening", "Ending", "Group", "Sequence", "Label", "Band")
- visible (concise plain English on how to recognize the form)
- comparison (what the surrounding groups suggest, what changes with what and where it fails)
- alternative (a concrete rival division or explanation, including what might decide it)
- examples (array of objects each with scan as index integer, box [x0,y0,x1,y1] for the tight detail, context [x0,y0,x1,y1] larger window with neighbours and surrounding lines, turn integer 0/90/180/270, role "Example" for first, "Parallel" for another, "Contrast" for a near miss, "Unclear" for uncertain alternatives, and note describing what comes before and after and differences in this instance). Original pixels upper left, far edge excluded, boxes within original and context. Aim for 3–5 examples per entry. Never move a boundary to force a match. Keep text readable and specific. No semicolons or explanatory colons. Don't supply source URLs, those will be attached from the index. Use unique titles. No other fields necessary.

Final reply should flag your strongest case and any important limitation.
