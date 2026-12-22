# Can an exact match identify a plant?

**In this Latin herbal, an exact search misses half the plant names at the opening and can pick the wrong referent when given more text.** The deciding evidence is the syntax of a readable passage. Similarity of signs alone cannot resolve the same question in MS 408.

## A consecutive check beyond Bouchard’s sample

Bouchard reports a form of each heading name within eleven words in chapters 1–40, with 15 first mentions matching the heading literally ([local report](../../../bouchard-overlap/originals/research/2026-11-18-noms-dans-les-notices/historique/README.md), lines 3–12 · [original](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/research/2026-11-18-noms-dans-les-notices/historique/README.md#L3-L12)). I read the next ten consecutive chapters directly from the [archived Latin text](../../../bouchard-overlap/originals/research/2026-11-18-noms-dans-les-notices/historique/source.wiki.gz) · [Wikisource revision 272959](https://la.wikisource.org/w/index.php?title=De_viribus_herbarum&oldid=272959). This is an exploratory extension within one poem. I saw the openings before tabulating them. It supplies neither a blind prediction nor an independent tradition.

I counted alphabetic runs from one in each poem body, excluding the heading, markup and verse numbers. Exact means the whole word ignoring case, keeping endings and spelling. The last column checks the first 100 words or the entire body if shorter, as in [Bouchard’s protocol](../../../bouchard-overlap/originals/research/2026-11-18-noms-dans-les-notices/historique/PROTOCOLE.md), lines 3–5 · [original](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/research/2026-11-18-noms-dans-les-notices/historique/PROTOCOLE.md#L3-L5). No archived code was run.

| Heading | Decompressed lines | First form naming plant | Word | Exact heading word within 100 |
|---|---|---|---:|---|
| XLI Aristolochia | 1566–68 | Aristolochiae | 1 | absent |
| XLII Marrubium | 1612–14 | Marrubium | 1 | 1 |
| XLIII Iris | 1635–38 | Iri | 1 | 13, rainbow |
| XLIV Enula | 1672–74 | Enula | 1 | 1 |
| XLV Ysopum | 1690–92 | ysopum | 2 | 2 |
| XLVI Asarum | 1723–25 | asarum | 2 | 2 |
| XLVII Mentha | 1764–66 | mentha | 6 | 6 |
| XLVIII Cyperus | 1784–87 | Cypero | 2 | absent |
| XLIX Paeonia | 1808–10 | Paeoniam | 1 | absent |
| L Barrocus | 1848–51 | barrocum | 6 | absent |

All ten name the plant within six words. Five reproduce the heading in the first eleven. Extending to 100 adds just one exact hit, and it refers to something else.

- **Meaning reverses the search result.** At 1637–38 the colour of the flowers gives the plant its name (*Iri*, dative). The flowers resemble the colours of the heavenly rainbow (*coelestis … iris*). At 1665–66, well beyond 100 words, *iris* does refer to roots of the plant. In the preceding *Marrubium* chapter, *iris* at 1619 is a plant added to the preparation. The same spelling can identify an ingredient, the subject or neither.
- **Changed form versus actual omission.** *Paeoniam* at 1810 is accusative in the doctors’ statement about the plant. *Paeoniae semen* at 1821 and *paeoniae … radicem* at 1826 refer to its seed and root. By contrast *Enula* at 1674 is followed by other names, then the whole remaining passage at 1676–87 discusses the plant through expressions such as *ejus foliis* (“its leaves”) without repeating *Enula* in another case. A passage beginning there would genuinely lack the name. Bouchard’s own spelling example, *Atriplex* versus *attriplicem* at 1066–69 and 1074, combines an oblique stem and ending with a doubled **t** in this transcription ([local report](../../../bouchard-overlap/originals/research/2026-11-18-noms-dans-les-notices/historique/README.md), line 20 · [original](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/research/2026-11-18-noms-dans-les-notices/historique/README.md#L20)). Its origin in the transmission is uncertain.
- **A deliberately selected counterexample to an eleven-word limit.** Under *Piper* a transition delays *piperis* to word 22 and *piper* to word 35 (2327–34). Under *Gingiber*, *piper* is already word 3 in a comparison (2388–91). Searching early words alone could assign pepper to the wrong chapter.

## What this permits in MS 408

An edition’s heading already identifies the following chapter. A separate inscription by a drawing might name a part, a variety or something else. Even this edition distinguishes long and round forms under a single *Aristolochia* heading (1568–72, 1599–1603). The text supplies no paired picture labels and no estimate of how often a label recurs. It also cannot recover scribal abbreviations from the printed edition.

A literal miss weakens a prediction of unchanged copying at a specified place. It cannot decide whether a name is missing, inflected or differently written. A useful next test would fix the picture–passage pairs independently of any text match and ask whether a **previously specified** change of form predicts fresh openings more often than neighbouring mismatched openings. Without such evidence, these examples provide no plant reading or sign value for MS 408.

## Source and location

Macer Floridus, *De viribus herbarum*, Panckoucke edition (1845) via Corpus Corporum and Latin Wikisource, revision 272959. All line numbers count blank lines from 1 after gzip decompression, independent of printed verse numbering. The [local gzip](../../../bouchard-overlap/originals/research/2026-11-18-noms-dans-les-notices/historique/source.wiki.gz) · [archived version upstream](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/research/2026-11-18-noms-dans-les-notices/historique/source.wiki.gz) belongs to [the local archive](../../../bouchard-overlap/source.tar.gz) · [GitHub download](https://codeload.github.com/alxbouchard/voynich-research/tar.gz/816e49d80f5451d258511b551060feb070ea9d41), member `voynich-research-816e49d80f5451d258511b551060feb070ea9d41/research/2026-11-18-noms-dans-les-notices/historique/source.wiki.gz`. The two cited reports are siblings in that directory. The [existing source register](../../../bouchard-overlap/sources.csv), lines 2, 1828–29 and 1837, records URLs, publisher, retrieval on 2026-12-17, commit and file checksums. Decompressed SHA-256 verified as `41ca63622e4fbcc4f52c40d7c9261541c5b6d24ee59ebb2964ece69cee480e26`.
