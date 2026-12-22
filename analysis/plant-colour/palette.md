# Colour in plant identifications

[Compare twelve details](index.html) · [Working names](../../PLANTS.md#L15) · [Purple](purple.md)

**Where the colour sits is the strongest clue.** On [f9v](index.html#s20) three upper petals have blue strokes and two lower ones have a pale golden wash. On [f43r](index.html#s85) the yellow repeats inside the centres of several heads. A plant with a yellow centre and pale rays predicts a different distribution from one with yellow petals.

- Compare light red with pink, especially on the fine stripes of [f44v](index.html#s88). On [f53r](index.html#s105) distinct red strokes look pink from a distance. A pink stripe on a cup need not specify the colour of the petals.
- Orange-brown scales on [f11v](index.html#s24) and peach root forms on [f99v](index.html#s176) establish an orange range in these photographs. They do not establish how a bright orange flower would be painted. I would allow a nearby shade as a weak match.
- Preserve green, blue-green and olive in descriptions. See [f23v](index.html#s46). Keep contrasting leaf colours on [f1v](index.html#s4) even if their meaning is unclear. The dark centres on [f1v](index.html#s4) and [f42v](index.html#s84) look brown. They are compatible with dark fruit but do not distinguish black berries from other dark structures.
- **Correction to H119.** The [old feature description](../herbal-index/voynich.tsv#L120) calls the head white with a yellow centre. In the [f87v detail](index.html#s160) the background colour continues through the outlined rays and the central dot is dark. I see no clear white or yellow fill. The [first generated image](../../output/imagegen/nine-plants/prompts.json) explicitly requested both colours. The daisy comparison still rests on the rays, bare stalk and basal leaves. The same caution applies to unfilled petals elsewhere. Check for an applied wash before assigning a colour.

## Evidence and limits

Earlier [discussion of the palette](https://www.voynich.ninja/thread-3217.html) ([archived text](../voynich-ninja/Voynich%20Ninja.txt#L509239), [register](../voynich-ninja/sources.tsv)) distinguishes amber and brick red from a vivid orange. The [two](../translation/flowers/README.md) [readers](../translation/petals/README.md) grouped pink with red and blue-violet with blue. Their tables led me to the yellow centres and striped heads. Their [test of a proposed expression for blue flowers](../translation/README.md#L178) did not separate the other pages. These observations add no translation.

A [screen](palette.py) of the 213 indexed ordinary Yale TIFFs ranked 16-pixel squares by colour contrast in broad hue ranges, plus near-neutral light and dark areas. [Results by scan](palette.tsv) are leads only. The edges of foldouts, ink, parchment and neighbouring colours can win a category. The outer 160 pixels were skipped. The pink search also picks out salmon and pale red. The photographs alone cannot establish a separate paint for every shade or the absence of white or black. [Details and pixel boxes](index.html) link to local and online originals. Run [examples.py](examples.py) to regenerate them. No colour adjustment was applied. Original Yale download dates are unknown. See the [index](../../index.csv) for paths, image IDs and checksums.

## Independent observations

**Reader of pale areas.** On f9v, two lower petals near (2420,2090) and (2628,2075) have golden tan washes. On f15r the centre at (1026,373) is ochre and the rays match parchment. On f1v the cap is dark brown above pale lobes. On f2v the trumpet near (1987,520) matches the support. On f87v the inside at (900,1350) closely resembles the outside at (910,1283). No definite white fill in those five examples.

**Reader of warm areas.** Peach or muted orange-brown in F023 (scan 162, 3240,605), ochre in F068 (175, 697,354), rust over peach in F085 (175, 1929,1298), salmon-orange in F107 (176, 1981,1164 and 2100,1155). H089 has fine light-red lines over pale ground. H004 has rusty roots and deeper red above. The reader would hesitate to call the broad root fills a separate pink category.

[Ageing and the laboratory samples](ageing.md) distinguishes documented fading from possible changes in plant colours.
