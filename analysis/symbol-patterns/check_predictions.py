"""Apply the reader's forecasts unchanged to the reserved scans and test alternative explanations."""
from prepare import *
from stars import save
from reader_analysis import openings, middle, echo
from collections import Counter

test=[(a,b.replace('^',''))for a,b in (l.split('\t') for l in (here/'test.txt').read_text().splitlines())]
openings(test)
middle(test)
echo(test)

def tok(m):
    return '?' if m[6]=='1' else m[5]

def predictions(sets):
    for n,j,runs in sets:
        ms=[m for w,mm in runs for m in mm]
        line=''.join(map(tok,ms))
        for i in range(1,len(ms)-1):
            a,c,b=line[i-1:i+2]
            if a not in '◆★' or b not in '□◈': continue
            left,m,right=ms[i-1:i+2]
            yield dict(scan=n,segment=j,ink=m[2],frame=a+'_'+b,expected='▲' if a=='◆' else '✦',
                       observed=c,singleRun=int(left[1]==m[1]==right[1]),
                       independentBoxes=int(len({left[2],m[2],right[2]})==3),
                       box=' '.join(m[7:11]),context=line[max(0,i-5):i+6])

def score(sites):
    observed=[s for s in sites if s['observed']!='?']
    print(sum(s['observed']==s['expected'] for s in observed), '/',len(observed),
          'most common',Counter(s['observed'] for s in observed).most_common(1),
          'masked',len(sites)-len(observed))

sites=list(predictions(segments([n for n,(name,_) in split().items() if name=='test'])))
save('frames.tsv',sites)
for label,keep in [('No break',lambda s:s['singleRun']),('Distinct ink numbers',lambda s:s['singleRun'] and s['independentBoxes']),('Ignore all breaks',lambda s:True),('Across a break',lambda s:not s['singleRun'])]:
    print(label,end=' ')
    score([s for s in sites if keep(s)])
blocks=split()
assert {k for a,k in blocks.values() if a=='test'}.isdisjoint(k for a,k in blocks.values() if a=='reader')
assert {s['scan'] for s in sites if s['singleRun'] and s['observed']!='?'}=={n for n,(a,k) in blocks.items() if a=='test'}
assert len([s for s in sites if s['singleRun'] and s['observed']!='?'])==1336
assert len([s for s in sites if s['singleRun'] and s['expected']==s['observed']])==1073
save('unresolved.tsv',[s for s in sites if s['singleRun'] and s['observed']=='?'])
print('F115r matched shapes. Spaces ignored only within a physical row.')
for s in ('◇▲△◆●★✚','◇▲■◆●★✚'):
    print(s,[(r['row'],r['start'],r['text'].count(s)) for r in rows(here/'rows.tsv') if r['scan']=='203' and s in r['text']])
for subset in ([203],[185,186,191,192,197,198,204]):
    print('Under previous text, after first sign',subset)
    t=[r for r in rows(here/'tall.tsv') if int(r['scan']) in subset and r['site']=='under' and int(r['position'])>1]
    print(Counter((s['start'],s['token']) for s in t))
    print('in ▲_◆',Counter((s['start'],s['token']) for s in t if s['context'][0]+s['context'][2]=='▲◆'))

# Post hoc check of the marked boundary in the other packet. Each gap is a single flag.
for name in ['test','reader']:
    observed=Counter()
    for line in (here/(name+'.txt')).read_text().splitlines():
        key,s=line.split('\t')
        s=s.replace('^','')
        points=[i for i,g in enumerate(s) if g not in ' ·']
        for left,mid,right in zip(points,points[1:],points[2:]):
            if s[left] not in '◆★' or s[right] not in '□◈' or s[mid]=='?':continue
            rule='▲' if s[left]=='◆' else '✦'
            place=('internal','after','before','both')[(mid-left>1)*2+(right-mid>1)]
            observed[place,'n']+=1
            observed[place,'cross']+=int(s[mid]=='✚')
            observed[place,'rule']+=int(s[mid]==rule)
    for k in ['internal','after','before','both']:
        print(name,'break',k,'count, ✚, prediction',*[observed[k,s] for s in ['n','cross','rule']])
