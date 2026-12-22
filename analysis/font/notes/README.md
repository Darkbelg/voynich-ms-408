# Reading the research notes

Open [Research notes](index.html) directly in a modern browser. It works offline with JavaScript enabled, without a web server or an installed font. Search the text of the notes, including filenames and sign sequences. The sample beside a title is the longest unspaced run in that note, counting a tip modifier as a character. A specimen can be an editorial example. Check the context before treating it as an inscription.

For example, open [the two G3 tips](index.html#analysis/interchange/heads/README.md) or [the account of Group 13](index.html#analysis/parallel/README.md#reading-group-13). Use the Markdown link above the title to check the original text. Links between indexed notes stay in the reader. A source line reference goes to the closest preceding paragraph, list item, heading or table row. Other links point to the existing material, including the photographs restored with the [repository archive](../../../README.md#restore-a-fresh-clone).

## Rebuilding

Run `python3 analysis/font/notes/build.py` from the repository root with `markdown-it-py` (tested with 3.0.0). Run it again after changing the Markdown or the Unicode ranges in [forms.css](../forms.css). The only generated file is [notes.js](notes.js), a single local bundle of rendered notes. Images and linked pages are never copied. The reader applies the shared font to text, including code, without substituting characters or changing source files.

The builder looks for dictionary keys in Markdown at the root and under `analysis` and `inventory`. It skips imported originals, this reader's own instructions and six listed comparisons where similar marks indicate numerals, abbreviations or missing text. Review new matches for similar cases. Subscript digits alone do not qualify a note, and the reader leaves coordinate subscripts in the surrounding type.
