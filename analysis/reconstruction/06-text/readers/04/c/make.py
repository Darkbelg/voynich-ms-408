import sys
for s in sys.stdin:
 if s.startswith('#'):print(s.strip());prev=None;continue
 x,r,t,b,o=s.strip().split(' ',4)
 x,r=int(x),int(r)
 print(x,t,r,b,end='|')
 print(o+('|edge uncertain' if '|' not in o else '')+('|' +str(x-prev) if prev and x>prev else ''))
 prev=r
