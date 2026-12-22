"""Publish visual judgments, keeping the previous dictionary and both readings."""
from compare import read, compare, review
from prepare import *
CODES=dict(C='G7a', E='G7b', M='G7m', U='G7u', X='G7x')
def guide_data():
    # Bundle the guide text and plate positions for opening index.html offline.
    return dict(definitions=read('../reader-guide/definitions.tsv'),
                g3=json.loads((HERE/'../g3/forms.json').read_text()),
                examples=read('../reader-guide/examples.tsv')+read('../g3/examples.tsv'))

def publish():
    rows=compare()
    checks=review(rows)
    final=read('review.tsv')
    assert [r['ink'] for r in final]==[r['ink'] for r in checks]
    rulings={r['ink']:r for r in final}
    forms=json.loads((HERE/'forms.json').read_text())
    refs={r['order']:r for r in read(ROOT/'analysis/grounding/sources.tsv')}
    sources=[]
    for scan in sorted(set(r['scan'] for r in rows),key=int):
        entry=refs[scan].copy()
        entry['file']='../../../../../images/'+Path(entry['file']).name
        sources.append(entry)
    write(HERE/'sources.tsv',sources)
    lookup={}
    for r in rows:
        decision=rulings.get(r['ink'])
        if decision:
            assert decision['note'].strip()
            code=CODES[decision['vote']]
        else:
            assert r['a']==r['b'] and r['a'] in 'CEM'
            code=CODES[r['a']]
        r.update(code=code,symbol=forms[code][0],description=forms[code][1],review=decision['note'] if decision else '')
        lookup[r['ink']]=r
    write(HERE/'catalogue.tsv',rows)
    # Keep one unit per original numbered position, including combinations.
    runs=[]
    import re
    for w in read('../symbols/words.tsv'):
        if '△' not in w['symbols']:continue
        units=re.findall(r'(?:\[[^\]]+\]|.)~?',w['symbols'])
        ink=w['ink'].split()
        assert len(units)==len(ink)
        forms_in_run=[lookup[n]['code'] if t.startswith('△') else t for n,t in zip(ink,units)]
        runs.append(dict(scan=w['scan'],folio=w['folio'],segment=w['segment'],word=w['word'],ink=w['ink'],before=w['before'],after=w['after'],original=w['symbols'],forms=' '.join(forms_in_run),symbols=' '.join(forms[t][0] if t in forms else t for t in forms_in_run),status=w['status']))
    write(HERE/'runs.tsv',runs)
    data=dict(forms=forms,items=rows,guide=guide_data())
    (HERE/'catalogue.js').write_text('const g7Review='+json.dumps(data,ensure_ascii=False,separators=(',',':'))+';\n')
    print('All',len(rows),'Dictionary runs',len(runs),'Checked separately',len(checks))
    for k in ('all','dictionary','book'):
        print(k,Counter(r['code'] for r in rows if k=='all' or int(r[k])))
if __name__=='__main__':publish()
