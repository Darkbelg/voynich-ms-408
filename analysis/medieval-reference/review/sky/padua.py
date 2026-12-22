"""Editorial collation of two independent readings. Run from library root."""
import re
from pathlib import Path
one=Path('readers/check-paduan.md').read_text().split('~~~text')[1].split('~~~')[0]
two=Path('readers/check-paduan2.md').read_text().split('~~~text')[1].split('~~~')[0]
d=dict(re.findall(r'^(\S+)\s+([^\n]+)',one,re.M))
e=dict(re.findall(r'^(\S+) +\d+ +([^\n]+)',two,re.M))
d['A']='· ſ · ī libo cētīloqi · ϥ1 ·'
e['A']='· [s(uper)?] · i(n) lib(r)o Ce(n)tiloq(ui)i · [51?] ·'
d['16']=d['16'].replace('14','1ϥ')
d.update(dict(zip([str(i) for i in range(26,37)],"""¶ Si[l…]ᵒ qn̄ lūa īuēt² tp̄r ꝯceptiōis
ſup̄ t̄am uadēs ūſq⁹ occ̄teꝫ ibit mi
nuendo mora · a mora meᵃ ꝑ qꝫlꝫ · 12
g̃bꝫ · ꝙ elōgata īuēt² lūa ab orizōte ori
entali diē unā uſqꝫ dū uēit in orizōte
occ̄tali ſup̄ t̄am / et tūc ē mora dies
2ϥ8 · q̄ ē mora mīor · et tūc ē dr̄ia a
mora mīnore ad maiorē ꝑ · 30 · dies ſꝫ
qn̄ lūa īuēt² ſup̄ t̄am ī occ̄te ē mora
2ϥ8 · dies · et qn̄ īuēt² ſub t̄ra · ē 288 ·
dies ·""".splitlines())))
e['06']=e['06'].replace('dicunt','dix(er)unt[?]')
e['11']='t(io)n(um)[?] lu(n)e p(er)f(ec)ti s(un)t · Videl(ice)t q(uod) i(n) 1° signo'
e['14']='nat(iuita)ᵗᵉ || Si u(er)o lu(n)a i(n) infusio(n)e sp(er)[…]is e(s)t'
for k in e: e[k]=e[k].replace('∧','7').replace('ϥ','5').replace('9cep','(con)cep')
for k in e:
 for a,b in [('⁹','(us)'),('ⁿˢ','ns'),('⁊','et'),('ᵗⁱˢ','tis'),('ᵗᵉ','te'),('ᵘ','u'),('ᵃ','a'),('ᵈᵒ','do'),('ᵒ','o')]:
  e[k]=e[k].replace(a,b)
for k,v in {'B1':('q̄ faciūt [m̄?] ·','q(ui) faciu(n)t [m(enses)?] ·'),'B2':('· 9 · [d̄?] · 3','· 9 · [d(ies)?] · 3'),'C1':('et ſt̄ · 9 · mēſeꝫ','et s(un)t · 9 · me(n)ses'),'C2':('die[s?] 18 ·','die[s?] 18 ·')}.items(): d[k],e[k]=v

notes={
'R1':'Two red lines apart from the text.',
'A':'Small, separate dark writing. Both readers initially saw 41. Compare the digit at 16, 32 and 35. The reference to proposition 51 is supported by the text and catalogue. Hand uncertain.',
'01':'Large decorated red E spans two lines. A small e-like shape to the left. The status of Ester and the following strokes is uncertain.',
'02':'The verb might have additional abbreviated strokes. Compare line 6. The nominatives locus and gradus fit est on 3.',
'04':'The sign following et is difficult. One reader proposed per. Quod would introduce the second half of the statement.',
'06':'The next sentence starts within this line. Dicunt and dixerunt remain possible.',
'09':'A peak between 2 and 3. Two points and a short stroke refer to the first marginal gloss.',
'11':'The ending of the preceding word and the sign before signo are uncertain.',
'14':'A new condition begins mid-line. The contracted name of the material is unclear.',
'16':'1ϥ resembles modern 14. The same second shape appears twice between 2 and 8. See the 30-day statement in 33.',
'17':'A different arrangement of dots and dash corresponds to the second gloss.',
'18':'Disturbed ink. I cannot resolve the writing between longe and ab.',
'22':'Peaked last digit. This is one fewer day than on 17.',
'25':'The 273 of line 9 recurs just above the paragraph sign.',
'26':'Red paragraph mark. I leave the connective unresolved.',
'29':'The eastern horizon is named across a line break.',
'32':'First 2ϥ8. The repeated shape is most likely a 5.',
'35':'Both durations appear on the same line, distinguished by position with respect to the ground.',
'36':'The word precedes a new red mark on the same baseline.',
'B1':'Pair of points and short stroke. The unit is uncertain.','C1':'Separate group beside 288.'}
with open('cases/padua/lines.tsv','w') as f:
 print('passage\tline\tdiplomatic\texpanded\tnote',file=f)
 for uid,labels in [('rule',['R1','R2','A']+[f'{i:02}' for i in range(1,26)]),('upper',list(map(str,range(26,37)))),('months',['B1','B2','C1','C2'])]:
  for k in labels: print(uid,k,d[k],e[k],notes.get(k,''),sep='\t',file=f)
