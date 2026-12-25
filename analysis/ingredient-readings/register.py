"""One register from the phase-specific records, preserving both readings and exclusions."""
from pathlib import Path
import csv
h=Path(__file__).resolve().parent
plan=h.parent/'rescan/distinct/retry/prior-work/plan'
def read(p):
    with (h/p).open() as f: yield from csv.DictReader(f,delimiter='\t')
original={s['site']:s for s in read(plan/'sites.tsv')}
f=(h/'results.tsv').open('w')
tsv=csv.writer(f,delimiter='\t',lineterminator='\n')
fields=(plan/'results-template.tsv').read_text().strip().split('\t')
tsv.writerow(fields)
def emit(*values):
    assert len(values)==len(fields),values
    tsv.writerow(values)
for k,note in zip(list(original)[:7],['looped left eye','filled tip and top gap','descender at pocket','preceding head attached','preceding head attached','extra barred cups','three positions shared']):
    r=original[k]
    emit(k,'87–90 block','prior register','indexed only','1/one.md and 1/two.md','164 '+r['folio'],r['first_ink']+'–'+r['last_ink'],r['box_x1_y1_x2_y2'],note,'internal gaps and weak links','separate and same as F073 for both on line 4','single longer group or variant',note,'open','open','no secure double','1/README.md')
for r in read('2/scores.tsv'):
    emit(r['test']+'-'+r['start']+'-'+r['division'],r['sheet_min_scan'],'two whole groups','2/exclusions.tsv','2/reveal.py',r['folio'],r['actual_ink'],r['box'],r['before'],r['tagged'],'2/predictions.tsv','usual, repeat, unchanged, alternate ending',r['observed'],'not scored',r['rule'],r['rule'],'2/scores.tsv')
for r in read('3/scored.tsv'):
    key=r['id']
    g=key in ('W5','W6')
    emit(key,'F120' if g else 'GOR',r['set'],'worked' if key.startswith('W') else 'covered','3/first.tsv and 3/second.tsv',r['source']+' '+r['line'],'','','edition','see rival column of both accounts',
        ' / '.join(r[x+'_guess'] for x in ('first','second')),'see readers',r['wording'],r['role1']+' / '+r['role2'],r['words1']+' / '+r['words2'],r['set'],'3/scored.tsv')
for k,ss,reading,evidence in [('first','108+111','leg, two more slants','no full precedent'),('second','108+111','two in all','no full precedent'),('botanical','93–96 block','leg, two more slants','supports first outline'),('star-a','104+115','inside longer run','no separate edges'),('star-b','104+115','outside gaps wider','both neighbours differ')]:
    r=original[k]
    emit(k,ss,'known comparison','exposed','4/one.md and 4/two.md' if not k.startswith('star') else 'prior-work/rowreader_one.md and rowreader_two.md',r['scan']+' '+r['folio'],r['first_ink']+'–'+r['last_ink'],r['box_x1_y1_x2_y2'],reading,'lost join or different cut','4/design.md','local repeat',evidence,'open','open','unresolved','4/README.md')
scores={r['ink']:r for r in read('5/scores.tsv')}
counts={r['ink']:r for r in read('5/counts.tsv')}
for r in read('5/sites.tsv'):
    k=r['disputed']; o=scores[k]; t=counts[k]
    group='pools' if int(r['scan'])<159 else 'stars'
    emit('S17-'+k,r['sheet'],'same follower' if r['same_follower']=='1' else 'nearest control','indexed context','5/'+group+'-a.md and 5/'+group+'-b.md',r['scan']+' '+r['folio'],r['start']+'–'+r['end'],r['box'],t['a']+' / '+t['b'],t['qualification'],r['prediction'],'three throughout',o['seen'],'no semantic validation','not scored','match' if o['rule']=='1' else 'miss','5/'+k+'.png')
f.close()
