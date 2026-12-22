# Picture line-up: what to do

For every trial number there are two pictures: `packets/trials/<tid>-target.jpg` (one drawing) and `packets/trials/<tid>-options.jpg` (six panels, A to F). A panel holds one drawing, or two drawings of one kind of plant from different books. All are old hand drawings of plants or parts of plants. Blank grey patches hide writing.

**The right plant may well be missing from the six.** Drawings of one plant by different hands can look rather different, and drawings of different plants can look alike. Weigh the build of the plant: the underground part, how stems branch, how leaves are placed and divided, how the flowers or fruits are built and where they sit. Give no weight to paper, shading, drawing skill, page layout or colour. Say nothing about what you suppose the test is for.

One tab-separated line per trial, with a header:

| Column | Content |
|---|---|
| tid | trial number |
| A B C D E F | 0–100 points: how likely it is that the panel shows the same kind of plant as the target |
| none | 0–100 points: how likely it is that none of the six does. All seven numbers add up to 100 |
| model | the letter of a panel with a drawing that must have been copied from the target, or from the same model picture as the target, else `none`. Being the same plant is not enough: there must be shared particulars of the drawing (the same bend, the same number and order of parts, the same odd detail) that nature does not dictate |
| shared | up to three such particulars, or `-` |
| known | the plant, book or manuscript that came to mind for the target, or `-` |
| reason | the deciding feature, 20 words at most |
