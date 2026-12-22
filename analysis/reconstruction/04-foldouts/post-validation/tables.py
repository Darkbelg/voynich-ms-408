"""Release summaries compiled from the individual accounts. Run after compile.py."""
from pathlib import Path
import csv,collections
def rows(file,sep=','):
 with open(file) as f:return list(csv.DictReader(f,delimiter=sep))
def save(file,table):
 with open(file,'w') as f:
  w=csv.DictWriter(f,fieldnames=table[0],lineterminator='\n');w.writeheader();w.writerows(table)
spans=rows('spans.tsv','\t');routes=rows('routes.csv')
readers=rows('sources/pairs.csv');ledger=[];coverage=[]
for a in readers:
 r=a['reader'];d='readers/'+r+'/'
 data=[t for t in spans if t['reader']==r]
 assert list(dict.fromkeys(t['scan'] for t in data))==[a['first'],a['second']]
 ledger.append(dict(reader=r,session='/root/r'+r,effort='low (original role)',first=a['first'],second=a['second'],traversal='top down increasing x' if r in ['01','05'] else 'bottom up decreasing x',task=d+'task.md',execution='resumed and filed' if r in ['01','02'] else 'no initial output or acknowledgement, interrupted then same session resumed and filed',first_notes=d+a['first']+'.md',second_notes=d+a['second']+'.md',first_raw=d+a['first']+'.tsv',second_raw=d+a['second']+'.tsv',spans=len(data),measured=sum(bool(t['gap_px']) for t in data),changes=d+'corrections.md' if r in ['01','06'] else ''))
remaining={
 '139':'Upper stream x1820–1904 y600–681 and tube contact x2120–2150 y520–560. Staggered lines 02 14–19 and 38–41, high returns 12 and 42, pinpoint (811,3102).',
 '140':'Extension x556–790 y1260–1332, pipe x623–813 y1644–1756, upper group x1878–2046 y339–434 and inter-row contact x940–980 y2510–2585. Slash (1039,680) and dab (2371,1687).',
 '147':'Fold x1000–1560 y1080–1410, weak x1460–1580 y1035–1100, x1500–1735 y1685–1815 and x1840–2025 y2550–2610. See lead/inspection.md.',
 '148':'Faint ridge crossing x940–2300 y1040–1550 and pale left x925–1260 y1470–2065. Detached fleck (2582,529) and weak hook x882–938 y2640–2716.'}
for meta in rows('sources/index.csv'):
 n=meta['order'];data=[t for t in spans if t['scan']==n];groups=[g for g in routes if g['scan']==n]
 d=sorted({t['reader'] for t in data})
 def tally(key):return '|'.join(str(sum(1 for t in data if t['reader']==r and key(t))) for r in d)
 coverage.append(dict(scan=n,panel=meta['yale_label'],status='paired visual reading with unresolved details',readers='|'.join(d),spans=tally(lambda t:True),gaps=tally(lambda t:t['gap_px']),routes=len(groups),paired=sum(g['accounts']=='2' for g in groups),single=sum(g['accounts']=='1' for g in groups),unexamined_routes=sum(g['accounts']=='0' for g in groups),extent='body courses, isolated groups and corner marks as mapped in routes.csv',remaining=remaining[n],other_areas='Overview only where marked in footprints.csv. Other leaves excluded. No known continuous writing left unvisited on assigned face.',tiff='../../../../'+meta['file'],url=meta['yale_original_url'],sha256=meta['sha256'],notes='|'.join('readers/'+r+'/'+n+'.md' for r in d),audit='lead/'+n+'-audit.png'))
save('coverage.csv',coverage);save('ledger.csv',ledger)
