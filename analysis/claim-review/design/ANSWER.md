# How to answer a question set

For every question number there is a picture `packets/questions/<set>/<n>.jpg` with the frames and points named in the question (blue, with letters), and the same view without marks, `<n>-plain.jpg`. The question and its options are in `packets/questions/<set>.tsv`, in the columns `question` and `options`; `scan` and `view` say which part of which photograph you see (x0,y0,x1,y1 in pixels of the original).

1. Open the marked picture, then the plain one. When a detail is small, enlarge it from the original photograph: `python3 tools/look.py ms SCAN x0 y0 x1 y1 <your file name>.jpg` (it is written to packets/work/), with coordinates in pixels of the original. Do this for every count and for every question about a line, an edge or a join.
2. Choose exactly one of the options, copied word for word, or one from each part when the options are in parts (write the parts one after another, separated by ` || `). "cannot tell" and "cut off or hidden" are good answers when they are true.
3. For a count or a list, give the list as asked and end with `total LOW-HIGH`: the smallest number you are sure of and the largest it could be. Count only what you can see. Count twice, in a different order the second time.
4. Say only what is drawn. The questions come from people who disagree; you do not know which answer anybody hopes for, and several questions have no interesting answer at all.
5. Marks that look like writing are shapes here: never read, transcribe or interpret them.

Your answer file has four tab-separated columns: `n`, `answer`, `sure` (`clear` or `doubtful`), `note` (what you see that decides it, 30 words at most, or `-`). No tabs or line breaks inside a cell.
