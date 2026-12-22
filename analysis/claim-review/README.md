# Claim review of the MS 408 illustrations

A test of the plant names, object functions, source links and diagram uses that this project had collected. Start with the [report](REPORT.md). Look up a single claim in the [register](register/index.html). The writing of MS 408 was not interpreted.

## What is here

| Path | Content |
|---|---|
| [REPORT.md](REPORT.md) | Findings |
| [register/index.html](register/index.html) | Every claim with verdict, reasons, rival, counterexample and pictures. Works offline |
| [register/claims.tsv](register/claims.tsv) | The same as a table |
| [results/working-names.md](results/working-names.md) | The 71 working plant names and ranks with flower colour |
| [Colour review](colour/README.md) | Fresh comparisons for the selected plants and 403 labelled controls |
| [results/dating.md](results/dating.md) | Earliest dates for microscopes, tower-shaped spice boxes and theriac jars |
| [results/corrections.tsv](results/corrections.tsv) | Corrections and cautions to earlier project notes |
| [results/provenance.tsv](results/provenance.tsv) | Local path, web address, institution or host, retrieval date and checksum of each source file. Where no retrieval date was recorded the file date is given |
| [design/](design/PROTOCOL.md) | Protocol, plan, objections to the plan, [amendments](design/AMENDMENTS.md), rules for judges and attackers, locks |
| `dossiers/` | All records collected for each tested claim |
| `readers/`, `judges/`, `challenges/` | The untouched answers of every reader, judge and attacker, with their disagreements |
| `packets/` | The pictures the readers saw |
| `sources/` | Sources downloaded for this review |

## How a verdict was reached

1. Claims were collected from the project files, given a number and sorted: 457 to test first, 397 to test next, 588 to account for only.
2. Readers who were not told the claim described or compared pictures. Their answers were saved before anyone compared them. Labelled pictures from readable books went through the same tests as controls.
3. Plant names and picture pairs were scored by a rule fixed beforehand. Later changes are in the [amendments](design/AMENDMENTS.md), and two names (poppy f6r, vervain f3r) were weakened by questions written after a first look. The other claims went to two judges who worked separately. Where they differed, the less definite verdict stands. Where they were opposed, *Still plausible* was taken ([list](results/judge-differences.tsv)).
4. Every *Supported* and *Ruled out* verdict was attacked by a separate reviewer, and every *Ruled out* by two. An objection that held lowered the verdict, usually by one step.

*Ruled out* needs a necessary feature that is contradicted, with the usual excuses checked. *Weakened* means an excuse remains. *Not tested* says nothing against a claim.

## Rebuilding

Run from this folder, in this order:

```
python3 tools/overrides.py
python3 tools/final.py
python3 tools/names_table.py
python3 tools/provenance.py
python3 tools/register.py
python3 tools/report_pictures.py
uv run -q --with markdown python3 tools/pages.py
python3 tools/check_register.py
```

Coordinator decisions are in `tools/overrides.py`, each with its reason. Do not edit the generated tables by hand.

Git ignores all JPEG and PDF files in this project, so `packets/`, the pictures in `register/` and the page images in `sources/` exist only on this machine unless they are copied.

## Limits

They are listed in [section 8 of the report](REPORT.md#8-how-far-to-trust-this).
