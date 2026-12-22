# Comparing pictures in the offline index

The [picture builder](pictures.py) gives readers a short list of pictures to inspect. A high rank only means the crops resemble each other under a coarse measurement. For example, the upper half of H001 contains several separated leaves. A drawing with a single mass of paint in the same part of the page can still rank highly. Check leaf attachment, branching, roots and the boundaries of each plant against the linked originals before carrying a name across. These rankings alone do not identify a plant or translate a word.

## Image preparation

The [input loader](sources.py) takes the MS 408 regions from the project’s [herbal](../plant-label-index/herbal.csv) and [fragment](../plant-label-index/fragment.csv) indexes and the other drawings from [the witness tables](inputs/FORMAT.md). Each record points to its local original or page image. All calculations run offline. The inputs can include whole pages, individual plants, parts, groups and scenes. Rows without images stay out of the picture comparisons.

`prepare(rows)` checks integer pixel bounds in the given source, with right and bottom exclusive. An empty box selects the entire page. It keeps proportions and never enlarges a crop. For each imaged ID it makes two JPEGs, one in `views/` up to 1120 × 1390 pixels and one in `thumbs/` up to 216 × 244. The display files preserve the full selected region. Masking and stretching only affect the numerical comparison. The function returns a dictionary mapping each imaged ID to its feature vector.

The builder groups crops by source and uses up to six workers. A local `.cache/{id}.npz` holds each vector and a tag derived from the source path, modification time in nanoseconds, file size, box and algorithm version. A missing JPEG, missing cache or changed tag triggers a rebuild. Bump `VERSION` in the script when changing the display or feature algorithm. Deleting a record omits it from comparisons. Older generated files can remain on disk.

## How a crop is measured

The builder samples the view before JPEG compression on a 128 × 128 grid. Bright pixels in the top fifth of the brightness range by rank estimate the paper colour. Relative colour differences, darkness and local brightness gradients give a soft estimate of ink and paint. The outer tenth of each edge gets progressively less weight to reduce the effect of gutters. Very dark areas near edges receive an additional discount.

The comparison uses a rectangle spanning roughly the middle 96% of the estimated ink in each direction, padded by two samples on each side. The original proportions of this region enter separately. The following weights are fixed choices for browsing. Each component is scaled to unit length and multiplied by the square root of its weight before the whole vector is normalized.

| Measurement | Weight |
| --- | ---: |
| Foreground distribution at 8 × 8 and 16 × 16 | 25% and 11% |
| Ink totals by row and column | 12% and 7% |
| Horizontal spread about the centre in 16 bands | 8% |
| Edge detail in 8 × 8 cells | 10% |
| Log width-to-height ratio | 9% |
| Square root of mean foreground density | 6% |
| Mean edge detail relative to foreground density | 5% |
| Paper-relative colour and neutral ink in four horizontal bands | 7% |

The three scalar measurements use overlapping Gaussian bins. Text, stains, borders, neighbouring illustrations and differences in photographic colour can all influence the result. The builder neither segments individual organs nor checks their connections. It does not rotate or mirror pictures. Entries from related books can reflect copies of a common model.

## Ranking and retention

`ranks(voy, refs, vs)` computes the complete cosine similarity matrix by multiplying the two sets of normalized vectors. The following two selections are combined under the key `(voynich_id, reference_id)`. Both ranks start at 1. Equal scores follow input order.

- For each MS 408 crop, keep the first 15 reference pictures overall plus the first six from each book. All retained `v_rank` values use the global order across the full set of imaged references. A small book can contribute its entire contents even when every picture ranks poorly.
- For each reference picture, keep its first five MS 408 crops, with `r_rank` giving their order among all imaged MS 408 crops.

A pair can have one rank or both. An absent field means the pair fell outside that direction’s retained set. The ranking never uses plant names, dates, catalogue descriptions, prior proposals or manuscript transcriptions. Adding or removing reference pictures can change forward ranks. The weights have no calibration as probabilities or confidence scores.
