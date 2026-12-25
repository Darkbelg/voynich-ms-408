"""Descriptive audit only. No S8 score or change to the sealed selection."""
import json, csv, io, hashlib, subprocess
from collections import Counter
from screen import HERE, CURRENT, P, FIT, read, out, sha
R=HERE/'replication'
def from_json(name):
    return json.loads((R/(name+'.json')).read_text())
def replication():
    for line in (R/'frozen.sha256').read_text().splitlines():
        digest,name=line.split()
        if name=='fit.jsonl':
            data=subprocess.check_output(['node',P/'inventory.cjs','--mode','forms',*map(str,FIT)])
            assert hashlib.sha256(data).hexdigest()==digest
        else: assert sha(R/name)==digest
    locked=from_json('freeze')
    assert locked['target']==next(read(HERE/'candidates.tsv'))['pattern'].split()
    assert [r['first'] for r in locked['sites']]==[int(r['target_ink'].split()[0]) for r in read(HERE/'fit.tsv')]
    for k,key in enumerate(('left','right')):
        assert locked['addone'][k]=={r['form']:1+int(r[key]) for r in read(HERE/'tables.tsv')}
    assert [[m['first'] for m in pair] for pair in from_json('pairs')]==[
        [int(r['actual_ink']),int(r['control_ink'])] for r in read(HERE/'pairs.tsv')]
    names={'multiple':'repeated','edge':'edge','missing':'absent','window':'unresolved','ok':'eligible'}
    assert [(*row[:3],names[status],len(hits)) for row,status,hits in from_json('check-entries')]==[
        (*[int(r[k]) for k in ('scan','first','last')],r['status'],int(r['hits'])) for r in read(HERE/'entries.tsv') if r['status']!='prior']
    assert [a['first'] for _,_,hits in from_json('check-entries') for a in hits]==[
        int(r['target_ink'].split()[0]) for r in read(HERE/'occurrences.tsv')]
    print('Independent calculation agrees on target, development sites, both tables, entry outcomes, later hits and pairing.')
def audit():
    samples=[('fit',r) for r in read(HERE/'fit.tsv')]
    samples.extend(('check',r) for r in read(HERE/'occurrences.tsv') if r['status']=='eligible')
    need={i for _,r in samples for i in r['target_ink'].split()}
    ix={r['ink']:r for r in read(CURRENT/'locations.tsv') if r['ink'] in need}
    assert need==set(ix)
    ids={r['word'] for r in ix.values()}
    words={r['word']:r for r in read(CURRENT/'words.tsv') if r['word'] in ids}
    results=[]
    for sample,r in samples:
        a,b,c=(ix[i] for i in r['target_ink'].split())
        assert [p['code'] for p in (a,b,c)]==['G64','G75','G2']
        left,right=[words[p['word']] for p in (b,c)]
        prev=list(dict.fromkeys(left['ink'].split()))
        nxt=list(dict.fromkeys(right['ink'].split()))
        ending=prev[-2:]==[a['ink'],b['ink']]
        beginning=nxt[0]==c['ink']
        results.append([sample,r['folio'],r['line'],r['target_ink'],r['box'],
                        a['word'],b['word'],c['word'],left['after'],right['before'],
                        int(ending),int(beginning),len(prev)-2 if ending else '',len(nxt)-1 if beginning else ''])
    out('boundary.tsv','sample folio line inks box first_run second_run third_run after_second before_third ends_pair starts_third positions_before_pair positions_after_third',results)
    for dataset in ('fit','check','both'):
        rr=[r for r in results if dataset=='both' or r[0]==dataset]
        print(dataset,len(rr),'splits',Counter(tuple(r[8:12]) for r in rr),'preceding',Counter(r[-2] for r in rr),'following',Counter(r[-1] for r in rr))
    out('audit-inputs.tsv','path sha256',[(str(p.relative_to(HERE.parent.parent)),sha(p)) for p in
        [CURRENT/'locations.tsv',CURRENT/'words.tsv',*[P/f'data/{s}.js' for s in (*range(195,202),204,205)]]])
if __name__=='__main__':
    replication()
    audit()
