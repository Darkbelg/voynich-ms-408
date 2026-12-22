import re,csv
rows=list(csv.DictReader(open('../../../../Historical plant matches.csv',encoding='utf-8-sig')))
taxa={}
for i,p in enumerate(open('../uc.txt').read().split('\f'),1):
 for l in p.splitlines():
  for m in re.finditer(r'\b([A-Z][a-z]+ (?:spp\.|[a-z]+))\s+1\b',l):
   s=m[1]
   if s.split()[0] in ['Aconitum','Digitalis','Hyoscyamus','Atropa','Colchicum']:continue
   for j,r in enumerate(rows,2):
    if r['Taxon']==s or s.endswith('spp.') and r['Taxon'].split(' ')[0]==s.split(' ')[0]:
     taxa.setdefault(r['Taxon'],{}).setdefault((s,i),[]).append(j)
if __name__=='__main__':
 for t,v in taxa.items():print(t,list(v),[(j,rows[j-2]['Folio'],rows[j-2]['Position'],rows[j-2]['Rank in historical reading']) for j in next(iter(v.values()))])
