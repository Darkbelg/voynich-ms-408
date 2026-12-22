"""Publish an ordered list of enlarged, disputed contours with both readings."""
from inventory import *
import sys
symbols={m['code']:m['symbol'] for m in read('../parallel/groups.tsv')}
def short(s):return ''.join(symbols.get(c,c) for c in s.split('+'))
def main():
    name=sys.argv[1]
    src=read('results/first-960.tsv' if name=='pilot' else 'results/observations.tsv')
    todo=[r for r in src if r['case']=='inspect']
    if name!='pilot':
        packets=set(int(q) for q in sys.argv[2:])
        todo=[r for r in todo if (int(r['site'])-1)//96+1 in packets]
        for q in packets:
            sub=[r for r in src if (int(r['site'])-1)//96+1==q]
            assert len(sub)==(43 if q==227 else 96) and all(r['case']!='single' for r in sub),q
    lines={line.split()[1]:line.strip() for line in open('inputs/coordinates.txt') if line.split()[2]=='0'}
    rows=load()
    spans={d['site']:d for d in read('design/sites.tsv')}
    def label(r):
        d=spans[r['site']]
        i=int(d['pos']);j=i+len(d['ids'].split())
        a=rows[i-1]['sign'] if i and rows[i-1]['scan']==int(d['scan']) else ''
        b=rows[j]['sign'] if j<len(rows) and rows[j]['scan']==int(d['scan']) else ''
        return a+' [ '+short(r['book'])+' ] '+b+'   →   '+short(r['a_reading'])
    dst=Path('editor')
    dst.mkdir(exist_ok=True)
    data=''.join(lines[r['site']]+' '+label(r)+'\n' for r in todo)
    save(dst/(name+'.tsv'),todo)
    print(len(todo),'challenges')
    subprocess.run(['/tmp/voynich-details-408',str(dst/name)+'-'],input=data,text=True,check=True)
if __name__=='__main__':main()
