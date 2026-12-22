from inputs import *
with open('readers.md','w') as f:
 print('# Filed accounts\n\nOriginal reading order is listed in the [ledger](ledger.csv). Each assignment covers A through J. File links from the CSV lists are relative to the release root.\n\nReader | Position | Scan | Panel | Order | Notes | Records\n---|---|---|---|---|---|---',file=f)
 for r in read('ledger.csv'):
  print(' | '.join([r['reader'],r['position'],r['scan'],r['panel']]+[f"[{r[k]}]({r[k]})" for k in ('assignment','notes','raw')]),file=f)
