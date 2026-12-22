# Run notes

Python 3.9.6, Pillow 11.3.0. The main measurement finished on its first run. The additional genre control initially stopped before scoring any passage. The terminal text was

```
  File "genre.py", line 9, in <module>
    data=m.michael(pages=m.M+A+B)
  File "measure.py", line 32, in michael
    assert '-' not in body
AssertionError
```

Page 192b ends immediately after `tramon-`. Omit this incomplete word without restoring it. The adjustment applies exclusively to 192b. The opening “di fuor” is retained. The other passages only had line breaks that could be joined. This disagreement with the original extraction assumption was discovered by the guard above.

The visual reader reported one accidental wait request with an invalid ID, which returned `thread_not_found`. No other thread was read. The two independent assignments were visual inspection and methodological challenge, so there is only one fresh visual record from this investigation.

The genre calculation then completed for both editions, including the truncated page under the stated rule. The main measurement was not rerun. No external download was necessary. No proposed fixed Venetian reading table was available, so the predictive trial in the independent method note was not run.

The first offline link check stopped while reading the report's link to its own still-empty checksum list.

```
AssertionError: ./analysis/route-hands/language/SHA256SUMS
```

The check now verifies that one link after writing the list. All other references are checked before writing it.
