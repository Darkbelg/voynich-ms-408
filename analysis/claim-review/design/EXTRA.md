# Second sheet: what kind of drawing it is and whether it is complete

One tab-separated line per drawing, with a header. Judge from the lines, not from colour or from the outline alone.

| Column | Codes |
|---|---|
| id | drawing number |
| class | complete (underground part, stem or stalks, leaves, and flower or fruit) / shortened (underground part with leaves or shoots, something left out) / root (underground part alone) / leaf (leaf or leafy shoot alone) / flower (flower or fruit alone) / stem (piece of stem) / prepared (cut, tied or otherwise worked plant material) / object (thing that is not plainly plant) / vessel (container) |
| sure | yes / no |
| cutface | y / n: is a flat cut surface drawn, with rings, pith or a hollow? |
| binding | y / n: is anything tied or wrapped round it? |
| neighbour | none / touches (overlaps another drawing without a shared line) / joined (shares a drawn line with another drawing) |
| edge | whole / cut (runs off the leaf or panel) / fold (crosses a fold or gutter) / hidden (part lost to damage, a flap or shadow) |
| breaks | the place where parts that should join do not, or join in an unexpected way, 12 words at most, else `-` |
| deciding | the feature that decided the class, 12 words at most |
