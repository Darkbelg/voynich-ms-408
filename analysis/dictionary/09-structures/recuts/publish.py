from results import *
M=T/'match'
trials=read(M/'key.csv',',')
matches=read(M/'ranking.csv',',')
answers={}
for reader in ('a','b'):
 lines=[line.split() for line in (M/(reader+'.txt')).read_text().splitlines() if line.strip()]
 assert len(lines)==len(trials)
 for i,(trial,(j,a,b,v)) in enumerate(zip(trials,lines),1):
  assert int(trial['trial'])==int(j)==i and a in 'FPN?' and b in 'FPN?'and v in 'AB=?'
  whole=trial['whole']
  w,p=(a,b)if whole=='A'else (b,a)
  pref='whole' if v==whole else 'parts' if v in 'AB' else v
  answers.setdefault(j,{}).update({reader+'Whole':w,reader+'Parts':p,reader+'Pref':pref})
for s in ('sample','lead'):
 responses=[answers[t['trial']]for t in trials if t['set']==s]
 for reader in 'ab':
  print(s,reader,*[Counter(v[reader+k]for v in responses)for k in ('Whole','Parts','Pref')])
 print('joint',Counter((v['aPref'],v['bPref'])for v in responses))
 print('both F',[(t['trial'],k)for t in trials if t['set']==s for k in ('Whole','Parts') if all(answers[t['trial']][u+k]=='F'for u in 'ab')])
graded={t['id']:dict(**t,**answers[t['trial']])for t in trials}
with open(M/'scores.csv','w')as f:
 w=csv.DictWriter(f,list(next(iter(graded.values()))));w.writeheader();w.writerows(graded.values())
maps=json.load(open(D/"maps.json"))
status={addr(r):r for r in read(D/'ledger/inventory.csv',',')}
with open(T/'scans.csv','w')as f:
 w=csv.writer(f);w.writerow('scan all_boxes no_selection exposure_warning recut widen divide possible_art unclear second_reading second_disagreement still_unassigned source'.split())
 for n in range(1,214):
  group=[r for r in rows if int(r['scan'])==n]
  on=[status[n,b['id']]for b in maps[str(n)]]
  w.writerow([n,len(on),sum(r['coverage']=='open'for r in on),sum(int(r['exposure_warning'])for r in on),*measures(group),sum(bool(r['again'])for r in group),sum(bool(r['again']) and set(r['vote'])!=set(r['again']) for r in group),sum(status[addr(r)]['coverage']=='open'for r in group),f'../index.html#cuts/{n}/all/0'])
out=[]
for r in rows:
 o={k:r[k]for k in 'box reader vote check again prior second'.split()}
 for k in 'id sheet item scan width height'.split():o[k]=int(r[k])
 o['scale']=float(r['scale']);o['open']=status[addr(r)]['coverage']=='open'
 o['pro']=json.loads(r['proposal'])
 if r['again']:o['alt']=json.loads(r['alternative'])
 out.append(o)
(T/'data.js').write_text('const recuts='+save(out)+';\nconst cutMatches='+save({r['id']:r for r in matches})+';\nconst cutGrades='+save(graded)+';\n')
edits={}
for r in read(T/'corrections.tsv'):
 i=int(r['id']);b=boxes[addr(rows[i-1])]
 rect=[int(r[k])for k in 'left top right bottom'.split()]
 a=dict(rect=rect,area=footprint(b,rect),panel=int(r['panel']),status=r['status'],note=r['note'])
 if r['cut']:
  x=int(r['cut']);line=footprint(b,(x,rect[1],x,rect[3]))
  a.update(cut=x,trace=[line[0],line[-1]])
 edits[i]=a
with open(T/'data.js','a')as f:f.write('const cutCorrections='+save(edits)+';\n')
same=read(T/'same/key.csv',',')
for reader in 'ab':
 answers=[line.split()for line in (T/f'same/{reader}.txt').read_text().splitlines()if line.strip()]
 assert len(answers)==len(same)==40
 for r,(trial,vote)in zip(same,answers):
  assert r['trial']==trial and vote in ('F','P','N','?')
  r[reader]=vote
 print(reader,Counter(r[reader]for r in same))
print('same',Counter((r['a'],r['b'])for r in same),'distinct pairs',len(set((r['other'],r['left'],r['right'])for r in same)))
with open(T/'same/scores.csv','w')as f:
 w=csv.DictWriter(f,list(same[0]));w.writeheader();w.writerows(same)
with open(T/'data.js','a')as f:f.write('const cutSame='+save({r['id']:r for r in same})+';\n')
