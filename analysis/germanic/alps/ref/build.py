"""Run the paired extractor unchanged, substituting only this set of XML files."""
import csv
from census import BASE, ref

REGIONS = {
    "bavarian": {
        "F002":"commerce", "F004":"religious", "F005":"religious", "F008":"religious",
        "F019":"religious", "F021":"verse", "F022":"memoir", "F024":"religious",
        "F025":"chronicle", "F027":"romance", "F040":"charters", "F045":"verse",
        "F046":"history", "F048":"drama",
    },
    "bohemian_moravian": {"F329":"religious", "F332":"law"},
    "east_franconian": {"F304":"religious", "F306":"religious", "F308":"religious",
                        "F309":"verse", "F310":"religious", "F312":"verse"},
    "swabian": {"F112":"religious", "F113":"law", "F115":"verse", "F118":"anecdotes",
                "F131":"history", "F133":"political", "F138":"drama"},
    "high_alemannic": {"F089":"religious", "F092":"chronicle"},
}
if __name__ == "__main__":
    ref.BASE = BASE
    new = {sig:g for group in REGIONS.values() for sig,g in group.items()}
    assert not set(new).intersection(ref.WORKS)
    ref.WORKS = new
    ref.META += ("language-region","text-place","assignment_quality")
    ref.main()
    def read(name):
        with (BASE / name).open(encoding="utf-8") as f:
            return list(csv.DictReader(f, delimiter="\t"))
    meta = {r['sig']:r for r in read('witnesses.tsv')}
    works = read("works.tsv")
    for row in works:
        sig = row["work"][:4]
        if meta[sig]["language-area"] == "-":
            row["language"] = "Early New High German, " + meta[sig]["language-region"]
    ref.table("works.tsv", list(works[0]), [r.values() for r in works])
    ref.table("regions.tsv", ["sig","region","words","text","text-place","date"],
              [[s,reg,*[meta[s][k] for k in ("diplomatic","text","text-place","date")]]
               for reg,sigs in REGIONS.items() for s in sigs])
