"""Prior packet and exact prediction overlap, keyed by scan and ink."""
from check import *
import csv
def main():
    seen={(t['scan'],i) for t in table(HERE/'unused16/rows.tsv') for i in t['packet_ids'].split()}
    seen.update((t['scan'],t['ink']) for t in table(HERE/'slot16/observations.tsv'))
    hidden={(t['scan'],t['first'],t['last']) for name in ('prediction','new-prediction') for t in table(HERE/f'hidden/{name}.tsv')}
    slot={(t['scan'],t['first'],t['left']) if t['target']=='L' else (t['scan'],t['right'],t['last']) for t in table(HERE/'slot16/answers.tsv')}
    out=[]
    for t in table(OUT/'targets.tsv'):
        s=t['scan']
        z=(s,t['target_first'],t['target_last'])
        def overlap(k):
            return ' '.join(x for x in t[k+'_sites'].split() if (s,x) in seen)
        out.append(dict(mode=t['mode'],scan=s,first=z[1],last=z[2],head=t['head_first'],
            head_packet=overlap('head'),target_packet=overlap('target'),hidden=int(z in hidden),slot=int(z in slot)))
    write(OUT/'exposure.tsv',out)
    sources=[]
    with (ROOT/'analysis/dictionary/10-review/corpus/sources.csv').open() as f:
        for t in csv.DictReader(f):
            if t['order'] not in ('87','193','195','199'):continue
            local=ROOT/t['file']
            assert hashlib.sha256(local.read_bytes()).hexdigest()==t['sha256']
            sources.append(dict(t,local=str(local)))
    write(OUT/'sources.tsv',sources)
    for mode in ('book','15'):
        matches={q['first']:q for q in out if q['mode']==mode}
        z=[t for t in table(OUT/f'{mode}_same.tsv') if t['match']=='both']
        for k in ('head_packet','target_packet','hidden','slot','any'):
            def keep(row):
                return not any(matches[row[j]][control] not in (0,'') for j in ('first1','first2')
                    for control in (('head_packet','target_packet','hidden','slot') if k=='any' else (k,)))
            print(mode,k,Counter(t['shared'] for t in z if keep(t)))
if __name__=='__main__':main()
