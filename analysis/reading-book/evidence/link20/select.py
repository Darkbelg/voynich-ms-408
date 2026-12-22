from .base import *
def main():
    sites={t['ink']:t for t in table(HERE/'fresh18/sites.tsv')}
    recent={i for folder in ('restart18','doublerow18','link19','link20') for a in table(HERE/folder/'areas.tsv') if not a['area'].startswith(('port','sea','cliff','shore','tide','sand')) for i in a['inks'].split()}
    groups=defaultdict(list)
    for t in table(OUT/'open.tsv'):
        if t['close']=='1':continue
        i=t['ink']
        a=sites[i]
        if i in recent or any(int(a[x]) for x in ('narrative','packet','review','direct','buffer')):continue
        key=t['context'].split()[-1]+t['rev']
        groups[key].append(int(i))
    return groups
if __name__=='__main__':main()
