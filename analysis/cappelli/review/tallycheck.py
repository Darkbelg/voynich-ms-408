import re, glob, os, collections
RD='./analysis/cappelli/readers'
pair=[l.rstrip('\n').split('\t') for l in open('./analysis/cappelli/work/reader-pairings.tsv')][1:]
cnt=collections.Counter(p[0] for p in pair)
for rid in ['R1a','R1b','R2a','R2b','R3a','R3b','R4a','R4b','R5']:
    lines=open(f'{RD}/{rid}.md',encoding='utf-8').read().split('\n')
    # section tracking
    sec=None; res=[]; other=[]
    for i,l in enumerate(lines):
        if l.startswith('#'): sec=l.strip('# ').upper()
        labs=re.findall(r'\b[GX]\d+\b',l); gr=re.findall(r'\b(close|partial|weak)\b',l,re.I)
        if labs and gr:
            (res if 'RESEMBL' in (sec or '') else other).append((i+1,sec,l[:200]))
    print(rid,'tally rows',cnt[rid],'| lines in RESEMBLANCES with label+grade',len(res),'| elsewhere',len(other))
    # header of resemblances
    for i,l in enumerate(lines):
        if 'RESEMBL' in l.upper() and l.startswith('#'):
            print('   hdr:',lines[i+1][:300] if lines[i+1].strip() else lines[i+2][:300]); break
