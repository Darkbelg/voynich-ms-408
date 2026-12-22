# A single bramble entry with eight remedies

**On facing pages the same herbal shows three vessels twice. One passage names three plants and the other names one plant plus water.** The herb portrait for both comes earlier. This is a reason to test whether a Voynich group indexes several uses of a plant before treating it as one formula. It gives us no identification of a Voynich ingredient, diagnosis or word.

The witness is [Florence, Biblioteca Medicea Laurenziana, Plut.73.16](https://tecabml.contentdm.oclc.org/digital/collection/plutei/id/1227159/rec/1), a Latin medical miscellany containing the *Herbarium* of Pseudo-Apuleius. The [library manifest](https://tecabml.contentdm.oclc.org/iiif/2/plutei:1227159/manifest.json) ([offline](originals/florence.json)) dates the manuscript to 1201–1300 and says the date is unstated in the book. This is a catalogue estimate for this copy. The women's remedies below occur within a general herbal.

## The facing pages

| [111v, original](https://cdm21059.contentdm.oclc.org/iiif/2/plutei:1226904/full/full/0/default.jpg) · [offline](originals/florence/227.jpg) | [112r, original](https://cdm21059.contentdm.oclc.org/iiif/2/plutei:1226905/full/full/0/default.jpg) · [offline](originals/florence/228.jpg) |
|---|---|
| ![A sprig, narrow-necked flask and two bowls beside a patient](details/111v.jpg) | ![Two cups and a deeper bowl beside a seated woman](details/112r.jpg) |

**111v, item II.** The first red heading concerns ear pain. The second concerns haemorrhoids. The seated patient's gesture and pose fit the second heading. I read three ingredient phrases in the first two lines below II. The repeated *cimas* marks shoots, first of the entry plant and then of what I read as myrtle (*murte*). The third phrase *mali granati sicci cortices* points to dried pomegranate rind. These are provisional readings of this copy. The central figure holds one sprig and what looks like a flask. At right is a footed bowl with a pestle, at left a second bowl. The single sprig could stand for either shoot, or for the chapter plant generally. There is no separate, clear image of rind.

**112r, item III.** The heading *ad profluuium mulieris* concerns a woman's flux. The text names tender shoots (*cimas teneras*) of the same plant and water (*aqua*). Two shallow cups are held up and a larger bowl is below. No separate sprig appears. Item IV starts below the picture. The heading gives no clear indication of pregnancy or fertility, and the cups' colours cannot tell us their contents.

| [111r, original](https://cdm21059.contentdm.oclc.org/iiif/2/plutei:1226903/full/full/0/default.jpg) · [offline](originals/florence/226.jpg) | [112v, original](https://cdm21059.contentdm.oclc.org/iiif/2/plutei:1226906/full/full/0/default.jpg) · [offline](originals/florence/229.jpg) |
|---|---|
| ![The thorny plant at the start of the entry](details/111r.jpg) | ![A figure with a sword faces a snake, after the last rubric](details/112v.jpg) |

**Why group the pages?** The thorny fruiting plant on 111r has a name list that continues onto 111v with *rubus* and *mora siluatica*. These support bramble at a broad level. The same plant name recurs in the numbered items. On 112v the sequence reaches VIII. One picture picks out the snake in the last heading. Neither the number of pictures nor their placement alone recovers the eight divisions. The red numbers and repeated words make that possible here.

## Another entry in the same copy

| [55r, original](https://cdm21059.contentdm.oclc.org/iiif/2/plutei:1226791/full/full/0/default.jpg) · [offline](originals/florence/114.jpg) | [55v, original](https://cdm21059.contentdm.oclc.org/iiif/2/plutei:1226792/full/full/0/default.jpg) · [offline](originals/florence/115.jpg) |
|---|---|
| ![A bulb and a scene with two people, a goat and a plant](details/55r.jpg) | ![A basin and a separate mortar beneath the figures](details/55v.jpg) |

On 55r the plant picture and the goat could convey two ingredient sources for item I on joint pain. Oil is also named. On 55v the second heading concerns a woman's freckles. A basin and mortar are visible. Loren MacKinney renders the ingredients as lily root and lupin meal, and leaves the object in the standing figure's hand open between a tool and a plant part. This gives a second example of two named plants without two distinct portraits. The lily identification is MacKinney's interpretation. I would not infer a species from the red bulb alone.

I located 55r–v via [MacKinney, *Medical Illustrations in Medieval Manuscripts*, 1965, pp. 39–40](https://www.eb-j.org/pdfViewer/articles/ODc3#page=62) ([offline](originals/illustrations.pdf#page=62), figs. 30–31). I found 111v and 112r while browsing a later section of the digitised herbal and then followed the entry in both directions. The reading of 111r–112v is mine. The two examples share a manuscript and illustration tradition. They provide no independent support for the subject of MS 408.

## Offline materials

[Six folio records](folios.tsv) and [checksums](sources.tsv) include every cited page and the full MacKinney volume, courtesy of Wellcome Collection, CC BY-NC. Crops give x, y, width and height in original pixels.

| Leaf | Crop |
|---|---|
|111r|35, 40, 1300, 2010|
|111v|495, 205, 1300, 1840|
|112r|45, 165, 1285, 1670|
|112v|405, 170, 1370, 1870|
|55r|30, 299, 1330, 1760|
|55v|520, 200, 1120, 1910|

The Florence catalogue HTML and [alternate catalogue API](https://tecabml.contentdm.oclc.org/digital/api/singleitem/collection/plutei/id/1227159) returned HTTP 403. The IIIF manifest is complete. I retained 43 of 470 manuscript scans including both full sequences above. Repeated timeouts and an HTTP 502 interrupted the larger transfer. The [gap list](missing.tsv) identifies each unsaved canvas, its URL and intended path. To retrieve an individual missing scan later, replace the index in this example. The ledger records the file date for new images.

```sh
awk -F '\t' '$1 == 63 {print $3, $5}' missing.tsv | while read -r url path
do
  curl -fL --max-time 120 --output "$path" "$url"
done
python3 inventory.py
```
