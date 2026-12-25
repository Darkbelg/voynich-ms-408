"""Generate excerpts with one opaque mask per target and keep the key separate."""
from source import h, text
import csv,re
# No excerpts from the troche and milk family in the challenge. One per selected clause.
items=[
('W1',32227,32231,'çumo de virga pastoris','material'),
('W2',18470,18475,'sea fecho axarope','prepare'),
('W3',19907,19911,'fojas de acipres','material'),
('W4',28624,28629,'sus fojas','material'),
('W5',498,501,'j loͤffel uol','amount'),
('W6',1265,1270,'výelblettˢ','material'),
('A',28887,28891,'goma arauiga','material'),
('B',28892,28898,'sea alimpiada la llaga','use'),
('C',28920,28925,'sus flores','material'),
('D',28938,28944,'asenlas','prepare'),
('E',28957,28962,'ingeniese como se faga duro','prepare'),
('F',28976,28980,'simientes de membrillos','material'),
('G',28980,28984,'cozidas','prepare'),
('H',28989,28994,'an<<a>>. <onças> .ij.','amount'),
('I',28994,28996,'sea todo buelto','prepare'),
('J',29002,29006,'ponganle en la cabeça','use'),
('K',29009,29012,'an<<a>>. <drama> .j.','amount'),
('L',29015,29020,'agua de garuanços','material'),
('M',29027,29031,'tomelo con caldo de garuanços','use'),
('N',29050,29054,'violado','material'),
('O',29058,29061,'an<<a>>. <onças> .iij.','amount'),
('P',29068,29070,'vntenlo','use'),
('Q',29080,29084,'sea<n> bueltas','prepare'),
('R',29084,29086,'simiente d<e> mastuerço','material')]
g=['']+(h.parents[1]/'germanic/ref/data/ref_F120_diplomatic.txt').read_text().splitlines()
with (h/'packet.txt').open('w') as f,(h/'truth.tsv').open('w') as t:
    w=csv.writer(t,delimiter='\t',lineterminator='\n')
    w.writerow(['id','source','start','end','role','wording'])
    for k,i,j,target,role in items:
        german=k in ('W5','W6')
        s=' '.join((g if german else text)[i:j+1]).replace('-','')
        assert target in s,(k,s,target)
        # Second instance K. Keep a measure in the parallel first clause.
        before,_,after=s.rpartition(target)
        if k=="F": before=before[before.index("si non tuuiere fiebre"):]
        if k=="H": after=after[after.index(" & tomelo"):] ; after=" [second gap]"+after
        if k=="I": before=before.split("E si")[0]+"E si"+before.split("E si")[1].split("an<<a>>")[0]+"[second gap] "
        if k in ("K","Q"): before=before.replace("goma arauiga","[second gap]")
        print(k,before+'[   ]'+after,file=f,end='\n\n')
        w.writerow([k,'F120' if german else 'GOR',i,j,role,target])
