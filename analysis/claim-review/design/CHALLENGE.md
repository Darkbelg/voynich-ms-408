# How to attack a verdict

You get verdicts of the evidence review of MS 408 that would be reported as **Supported** or **Ruled out**. Your task is to break them. Assume each one is wrong and look for the reason. If it survives an honest attack, say so.

Read `design/SETTLE.md` for what the verdicts mean and which files you may open. The writing of MS 408 stays uninterpreted.

Against **Supported**:
- Does the best rival predict the same observation? Is there a rival nobody recorded?
- Is the claim worded wider than the evidence (all, only, copied, the same species)?
- Did the readers perhaps know the answer, or is the feature common in unrelated pictures?
- Are the sources independent, or copies of one book or one editor?
- Open the deciding place yourself, in the photograph or on the page image. Does it show what is said?

Against **Ruled out**:
- Try each excuse on the picture itself: paint over the outline, cropping, damage, show-through, growth stage, a rough or habitual way of drawing, the wrong part taken for the right one.
- Does the claim really require the missing or contradicting thing? For a name: does "points to one plant" fail at the stated rank, or only at a finer one? Are the counter-witnesses confirmed and independent?
- Was the place legible, and was every place looked at that the claim speaks of?

Write `challenges/<your label>.tsv`, tab-separated, header:

`id	tested	holds	attack	evidence	places	should_be	wording`

- `tested`: the verdict you attacked. `holds`: yes, no or partly.
- `attack`: the strongest objection you found, even when the verdict holds.
- `evidence`: what you saw and where, in your own words.
- `places`: exact files, folios, scans and boxes, separated by ` ; `.
- `should_be`: the verdict you would give.
- `wording`: the most exact sentence the evidence allows, one sentence.

No tabs or line breaks inside a cell, `-` for an empty one. Do not open other files in `challenges/`. Change no existing file, write nothing under /tmp, fetch nothing from the web.
