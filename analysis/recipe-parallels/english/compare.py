"""List only complete non-lettered S1 records for which every entry has a gloss."""
from extract import groups, re, csv, Counter
import sys
simple=True
gloss={}
for line in open('glosses.tsv'):
    if line.startswith('#'):
        simple=False
        continue
    a,b=line.strip().split('\t')
    assert a not in gloss
    gloss[a]=(b,simple)
parts={'rote':'root','sedes':'seeds','juse':'juice','floures':'flowers','levys':'leaves','poudre':'powder','rind':'rind','muscilage':'mucilage','farina':'flour','oil':'oil','water':'water','sirup':'syrup'}
def lookup(n):
    if n in gloss:return gloss[n]
    stem,sep,s=n.partition(' of ')
    if sep and stem in parts and s in gloss and gloss[s][1]:
        name={'rosis':'rose','red rosis':'red rose','almaundes':'almond'}.get(s,gloss[s][0])
        return name.rstrip('?')+' '+parts[stem]+('?' if '?' in name else ''),stem!='sirup'
    return ('',None)
connelly='https://pmc-oa-opendata.s3.amazonaws.com/PMC7018648.1/mBio.03136-19-sd001.pdf'
with open('recipes.tsv','w') as f,open('audit.tsv','w') as a:
    tab=csv.writer(f,delimiter='\t',lineterminator='\n')
    audit=csv.writer(a,delimiter='\t',lineterminator='\n')
    audit.writerow('index chapter_id first_page last_page entries exclusion'.split())
    tab.writerow('id work date location purpose names english botanical n_all n_botanical notes url local'.split())
    for k,(id_,g) in enumerate(groups,1):
        names=[z[1] for z in g]
        ps,pe=g[0][2],g[-1][2]
        reason=''
        if re.search('_[abc]$',id_):reason='lettered subdivision'
        elif len(set(names))<len(names):reason='repeated entry'
        elif any(lookup(n)[1] is None for n in names):reason='unglossed or bundled entries: '+', '.join(n for n in names if lookup(n)[1] is None)
        audit.writerow([k,id_,ps,pe,len(names),reason])
        if reason:continue
        rowid=f'english-{k:03}'
        loc=f'Oxford, Bodleian MS Ashmole 1505 via Data Set S1, p. {ps} row {g[0][3]} to p. {pe} row {g[-1][3]}, {id_}'
        purpose=id_.split('_')[0].strip()
        namesen=[lookup(n)[0] for n in names]
        plants=[lookup(n)[0] for n in names if lookup(n)[1]]
        notes='S1 normalized forms. Chapter heading only. '
        if 'unaffiliated' in id_:notes+='No Rx in source. '
        if '?' in ''.join(namesen):notes+='Question marks indicate uncertain glosses. '
        if any(n.startswith(('oil of ','water of ')) for n in names):notes+='Plant-specific oils and waters counted if named for one plant. '
        tab.writerow([rowid,'Lylye of Medicynes','15th c. Middle English witness',loc,purpose,' + '.join(names),' + '.join(namesen),' + '.join(plants),len(names),len(plants),notes.strip(),connelly,'originals/ingredients.pdf'])
# Keep the row-level correspondence for every included recipe, including nonplants.
with open('correspondence.tsv','w') as f:
    tab=csv.writer(f,delimiter='\t',lineterminator='\n')
    tab.writerow('id position normalized_name gloss counted_as_botanical page row'.split())
    selected=list(csv.DictReader(open('recipes.tsv'),delimiter='\t'))
    for r in selected:
        _,g=groups[int(r['id'].split('-')[1])-1]
        assert [z[1] for z in g]==r['names'].split(' + ')
        assert [lookup(z[1])[0] for z in g]==r['english'].split(' + ')
        assert [lookup(z[1])[0] for z in g if lookup(z[1])[1]]==(r['botanical'].split(' + ') if r['botanical'] else [])
        assert int(r['n_all'])==len(g) and int(r['n_botanical'])==sum(lookup(z[1])[1] for z in g)
        for k,(_,n,p,row) in enumerate(g,1):
            en,plant=lookup(n)
            tab.writerow([r['id'],k,n,en,int(plant),p,row])
    assert len(selected)==195 and len(groups)==421
