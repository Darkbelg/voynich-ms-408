from group import *
rs=readtab('spans.tsv')
def get(s,rd):
 return [r for r in rs if r['scan']==str(s) and r['reader']==rd]
def select(s,rd,ids):
 result=[]
 for label in ids.split():
  line,_,order=label.partition('/')
  subset=[r for r in get(s,rd) if r['line']==line and (not order or r['order']==order)]
  assert subset,(s,rd,label)
  result.extend(subset)
 return result
pairs=[]
used=[]
def pair(s,region,a,b,comment=''):
 x=select(s,'r05',a);y=select(s,'r06',b)
 used.extend(x+y)
 pairs.append([s,region,a,b,len(x),len(y),*bounds(x+y),'both' if x and y else ('r05' if x else 'r06'),comment])
for s in sorted(scans):
 for n in range(1,14):
  extra=s==174 and n==8
  pair(s,'tier %02d'%n,'%02d'%n+(' 08t' if extra else ''),('R' if s==173 else 'V')+str(n),'08t repeats tails of 08/1 and 08/3' if extra else '')
for n in range(1,11):pair(173,'clipped left','E%d'%n,'MR%d'%n)
for a,b,note in [('M1','MR15','fleck'),('M2','MR11','large pair'),('M3','MR13/1','isolated ochre'),('M4','MR17','fleck'),('M5','','red speck'),('','MR12','right arcs'),('','MR13/2','right arcs'),('','MR14','green taper'),('','MR16','blue'),('','MR18','blue'),('','MR19','blue'),('','MR20','blue'),('','MR21','red tip')]:pair(173,'peripheral',a,b,note)
for n,a in enumerate(['E1 E2','E3','E4','E5','E6','E7','E8 E9','E10','E11','E12','E13','E14','E15','E16','E18','E19 E20'],1):
 pair(174,'left strip',a,'MV%d'%n)
for a,b,note in [('E17','','green patch'),('','MV21/1','pale slants'),('M1','','fleck'),('M2','','fleck'),('M3','','fleck'),('M4','','thin curves'),('M5','','brown patch'),('M6','MV21/2','red patch'),('M7','MV17','foot marks'),('E21','MV20','right diagonal'),('E22','MV19','right arc'),('E23','MV18','right colour')]:pair(174,'peripheral',a,b,note)
assert Counter(map(id,used))==Counter(map(id,rs))
write('crosswalk.tsv','scan region r05_lines r06_lines r05_records r06_records x0 y0 x1 y1 filed_by note',pairs)
out=[]
for s in sorted(scans):
 ss=[p for p in pairs if p[0]==s];side=[p for p in ss if not p[1].startswith('tier')]
 print(s,Counter(p[-2] for p in side))
 by=[get(s,rd) for rd in ['r05','r06']]
 main=[sum(p[i] for p in ss if p[1].startswith('tier')) for i in [4,5]]
 unresolved=('x0–62 y420–1194 cut at frame, x1090–1195 y320–462 blue, x1140–1280 y870–1030 overlapping rows, x960–1630 y960–1226 near or between tips' if s==173 else 'x177–295 y408–3428 folded strip, x2826–2858 y218–2926 clipped at right in three places, x1550–1790 y310–430 stain, x2052–2462 y427–607 row contacts, x1160–1318 y790–1240 edge of colour, x585–751 y1700–1783 faint, x2451–2632 y3416–3601 foot')
 out.append([s,nav[s]['panel'],root/src[s]['file'],src[s]['yale_original_url'],src[s]['sha256'],'r05/spans.tsv','r06/spans.tsv',*[len(g) for g in by],*main,*[sum(bool(r['gap_px']) for r in g) for g in by],13,sum(p[-2]=='both' for p in side),sum(p[-2]!='both' for p in side),'all eight native tiles per reader, full frame %s by %s'%(nav[s]['right'],nav[s]['bottom']),'0 known unexamined visible rows, no assigned tile skipped','no extrapolation through paint, fold or clip, no exhaustive accounting of stains and drawing texture',unresolved,'crosswalk.tsv and lead/notes.md','none' if s==173 else 'r05 08t repeats two ends of 08'])
write('coverage.csv','scan panel original yale_url sha256 reader05 reader06 raw05 raw06 body05 body06 gap_entries05 gap_entries06 paired_body_tiers paired_peripheral_groups single_peripheral_groups surveyed remaining limit unresolved detail overlap',out)
write('ledger.csv','role target effort status sequence work gaps files',[
['lead','root','high','filed','173 174','originals, all surfaces and bands, separate focus notes, comparison and release','+x local projections at three thresholds, never copied into reader fields','lead/notes.md report.md'],
*[[r,'/root/'+r,'low','resumed original role and filed','173 174' if r=='r05' else '174 173','all surfaces, bands, edges, '+str(sum(row['reader']==r for row in rs))+' raw records','following +x, native visual estimate ±'+('4' if r=='r05' else '5')+' px, blank unmeasured',r+'/spans.tsv '+r+'/report.md'] for r in ['r05','r06']]])
