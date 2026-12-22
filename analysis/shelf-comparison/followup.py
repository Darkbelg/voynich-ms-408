from openings import *
clear={(int(x['scan']),int(x['next_row'])):x['clear_match']=='1' for x in read(A/'sentences/endings.tsv')}
starts=[]
for (s,r),v in stars.items():
 m=rows[s,r]
 z=[x for x in m if x[1]=='G7' and not x[4]]
 starts.append([s,r,v,int(clear[s,r]),len(m),m[0][0],int(m[0] in z),len(z),' '.join(str(x[0]) for x in z),int(bool(match(m,0,20,'group'))),sum(x in z for x in m[1:20])])
table('line-cues.tsv','scan row star clear length first initial7 count7 ink7 complete20 internal7',starts)
out=[]
for sample in ('lead','other','all'):
 for clean in (0,1):
  for v in (1,0):
   a=[x for x in starts if x[2]==v and x[3]>=clean and (sample=='all' or (sample=='lead')==(x[0] in [184,185]))]
   c=[x for x in a if x[9] and not x[6]]
   out.append([sample,clean,v,len(a),sum(x[6] for x in a),sum(x[7]>0 for x in a),sum(x[7]>1 for x in a),len(c),sum(x[10]>0 for x in c)])
table('cue-totals.tsv','sample clear_only star lines initial7 any7 multiple7 eligible_internal internal7',out)
herbs=Counter(int(x['scan']) for x in read(D/'matrix/yale.tsv') if x['id'].startswith('H'))
herb={s for s,n in herbs.items() if n==1}
cues=[]
for (s,r),m in rows.items():
 if s not in herb or not match(m,0,4,'group') or m[0][1] not in ('G3','G7'):continue
 a=match(m,1,3,'group'); norm=tuple('G2' if x=='G5' else x for x in a)
 cues.append([s,r,*place(m,0,4)[1:],m[0][1],*a,int(norm==('G2','G296','G87')),' '.join(norm)])
table('herb-starts.tsv','scan row first part last endpart box initial bar second third target pooled',cues)
print('single plants',len(herb),'valid starts',len(cues),'target',[(x[0],x[1]) for x in cues if x[-2]])
print('most frequent within scan',Counter((x[0],x[-1]) for x in cues).most_common(10))
print('most frequent all',Counter(x[-1] for x in cues).most_common(5))
print('targets by onset',Counter((x[7],x[-2]) for x in cues))
