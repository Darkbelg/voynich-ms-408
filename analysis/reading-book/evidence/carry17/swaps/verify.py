"""Cross-check independent extraction with the larger group and opening tables."""
from check import *
for mode,label in [('book','book'),('15','px')]:
    op={(t['scan'],t['row']):t for t in table(OUT.parent/f'{label}-heads.tsv') if t['start']=='1'}
    records={(t['scan'],t['target_first']):t for t in table(OUT/'targets.tsv') if t['mode']==mode}
    total=len(records)
    for t in table(OUT.parent/f'{label}-groups.tsv'):
        if t['head']=='0':continue
        v=records.pop((t['scan'],t['first']))
        for key in ('scan','folio','row','length','width','gaps','left','right'):
            assert t[key]==v[key],(key,v,t)
        assert t['head']==v['startrow']
        assert t['inks']==v['target_sites']
        assert int(t['open'])==bool(int(v['target_open_count']))
        for q,prefix in ((t,'target_'),(op[t['scan'],t['head']],'head_')):
            for k in ('first','last','box'):
                assert q[k]==v[prefix+k]
            assert q['word']==v[prefix+'forms']
    assert not records
    print(mode,total,'fully matched')
