"""Lay out both existing transcriptions. Never copy letters from one witness to the other."""
from pathlib import Path

def generate(lines):
    def group(uid):
        return [r for r in lines if r["uid"]==uid]
    london=group("obstetrics/signs")
    heidelberg=group("paired/paired114v")+group("paired/paired115r")
    if len(london)!=14 or len(heidelberg)!=15:
        raise ValueError("Check zodiac alignment manually")
    labels="Comparison Body Aries Taurus Gemini Cancer Leo Virgo Libra Scorpio Sagittarius Capricorn Aquarius Pisces".split()
    out=["""# The same zodiac verses in two copies

London has one block. Heidelberg has an additional heading and a page turn after the second verse. The two texts are close enough for whole lines to be recognizable even when their verbs differ. The comparison was deliberately selected after reading London. Shared phrasing is evidence for a transmitted text. It cannot establish how common the construction was in independently composed works.

| Witness | Local image and source | Region |
|---|---|---|
| Wellcome MS.49 | [43v](cases/obstetrics/originals/0090.jpg) · [Wellcome](https://iiif.wellcomecollection.org/image/b19684915_ms_49_0090.JP2/full/full/0/default.jpg) | x1250–2140 y2270–3470 |
| Cod. Pal. germ. 644 | [114v](cases/paired/originals/114v.jpg) · [Heidelberg](https://digi.ub.uni-heidelberg.de/diglitData/image/cpg644/4/114v.jpg) | x180–980 y1218–1418 |
| Same | [115r](cases/paired/originals/115r.jpg) · [Heidelberg](https://digi.ub.uni-heidelberg.de/diglitData/image/cpg644/4/115r.jpg) | x220–1250 y30–685 |

English and line notes in the reader for [London](index.html#obstetrics/signs), [Heidelberg opening](index.html#paired/paired114v) and [list](index.html#paired/paired115r). See the [London discussion](cases/obstetrics/notes.md) and [Heidelberg discussion](cases/paired/notes.md). The labels below are editorial. Each column keeps its own conventions for contractions, long s and gaps. Compare positions, lexical choices and whole clauses. Raw differences in character counts include editorial differences.

Look first at Virgo. A recognisable string is divided after In and pre in one copy. Then compare Gemini, where the second London reader and Heidelberg favour a construction with apta. The expansions below are informed by this comparison on London 5, 6 and 12. They must not be used to measure independent agreement. The Libra line remains difficult in both copies."""] 
    for field,title in [("diplomatic","Diplomatic readings"),("expanded","Proposed expansions")]:
        out.append("## "+title+"\n\n| Row | London 43v | Heidelberg |\n|---|---|---|")
        out.append("| Heading | — | 114v.1 · "+heidelberg[0][field]+" |")
        for i,(tag,l,h) in enumerate(zip(labels,london,heidelberg[1:]),1):
            folio="114v" if i<3 else "115r"
            out.append(f"| {i} · {tag} | `{l[field]}` | {folio}.{h['line']} · `{h[field]}` |")
    Path("COLLATION.md").write_text("\n".join(out).replace("\n## ","\n\n## ")+"\n",encoding="utf-8")
