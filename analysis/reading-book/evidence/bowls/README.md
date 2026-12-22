# Do the low bowls share a position?

**Keep these readings open.** The two leads on scan 146 favour G87 in repeated strings, but the wider description finds several distinct contexts. Matching the two neighbouring signs and both gaps makes G87 the most frequent replacement at ten of 19 test sites. Equally small known forms with similar spacing attract that prediction just as often. This gives us places to check for a missing rim or a projecting foot. It supplies no translation or general replacement rule.

## Three places to check

Each fraction counts assignments on other scans. The first uses both gaps within ten pixels. The second additionally requires width and height within five pixels each. The third uses two signs on either side without matching dimensions or gaps.

| Location and original box | Signed gaps in pixels | First choice | With dimensions | Longer context |
|---|---|---|---|---|
| [f31v line 4, 62004025](../../../../analysis/reading-book/index.html#62/62004025/0) [local](../../../../images/062_31v_1006135.tif) [Yale](https://collections.library.yale.edu/download/tiff/1006135) 1778 729 1807 756 | 37, 5 | G87 140/180 | G87 98/100 | G87 81/100 |
| [f39v line 4, 78004018](../../../../analysis/reading-book/index.html#78/78004018/0) [local](../../../../images/078_39v_1006151.tif) [Yale](https://collections.library.yale.edu/download/tiff/1006151) 1387 602 1414 627 | −12, 1 | G296 709/1022 | G296 457/513 | G296 550/701 |
| [f10v line 5, 22005018](../../../../analysis/reading-book/index.html#22/22005018/0) [local](../../../../images/022_10v_1006095.tif) [Yale](https://collections.library.yale.edu/download/tiff/1006095) 1789 856 1819 878 | −11, 4 | G57 504/663 | G57 272/331 | G57 79/107 |

The earlier leads 146006024 and 146033017 give G87 at 266/345 and 91/113 gap matches. Ink 155013035 repeats the latter neighbours, with G87 at 31/34, falling to 2/3 when matching size. See [all coordinates and sources](../../../../analysis/reading-book/evidence/bowls/selection.tsv) and the [Yale source register](../../../../analysis/dictionary/10-review/corpus/sources.csv).

## Test and limitations

[Selection](../../../../analysis/reading-book/evidence/bowls/select_bowls.py) was fixed before looking at neighbours. In the first two sentences of [held notes](../../../../analysis/dictionary/10-review/visual/symbols/current/held.tsv), require the phrase low bowl, optionally rounded, angular or open-topped, plus open, opens, gap or notch and a word indicating the top. Strip group and numeric references. This samples wording, which can reflect prior judgments and omit equivalent forms. Exclude all four sites on 146 from confirmation. Three more have an unknown neighbour. All 26 remain in [site counts](../../../../analysis/reading-book/evidence/bowls/sites.tsv).

[Comparison](../../../../analysis/reading-book/evidence/bowls/test_bowls.py) uses the [expanded reading book](../../../../analysis/reading-book/readings.js), G13 in parts. Compare exact adjacent groups inside a straight fragment, pooling variants and ignoring assigned spaces. Require firm neighbours and known, unsplit, firm comparison centres. Joined aliases count once. Gaps are signed horizontal box separations, negative for overlap, capped at 150 pixels on the positive side. Boxes cannot demonstrate contact. Omit the tested scan, all [reserve and overlapping views](../../../../analysis/reading-book/evidence/design.md) from reference counts. See [group medians and nearest examples](../../../../analysis/reading-book/evidence/bowls/spacing.tsv).

* Immediate neighbours alone favour G87 at 3/19. Adding ten-pixel gap tolerances gives G87 at ten, G57 at four, G296 at three and G75 at two. With at least 20 matches G87 leads at 6/15, or 3/12 at five-pixel tolerance. No standalone G9 appears between these neighbours. Only 343 such G9 centres occur in the reference pool. This test misses returns indexed as split parts.
* The three reserve sites outside 146 give G296 at 26/41, G57 at 318/534 and G87 at 1/1 respectively on scans 73, 76 and 120. These are excluded scans, already described by earlier readers.
* Mask each [same-scan control](../../../../analysis/reading-book/evidence/bowls/controls.tsv) within five pixels in each dimension and ten in each gap, regardless of neighbours. Average predictions per target, then across 18 targets with controls. G87 leads at 55.6% of targets versus 57.6% of controls. The difference ranges from −29 to +21 percentage points in the central 95% of 5,000 resamples of the 16 scans. Sparse matches, shared reference pages and earlier editorial choices limit inference. The size comparison is exploratory.

Run `python3 select_bowls.py` and `python3 test_bowls.py` here to reproduce.
