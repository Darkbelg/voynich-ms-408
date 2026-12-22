"""Find leads only. A window is not a recipe. Uses pdftotext -layout."""
from pathlib import Path
import csv, html, re, subprocess
from bisect import bisect_left

folder = Path(__file__).resolve().parent
def pdf(name):
    return subprocess.check_output(['pdftotext','-layout',folder/'originals'/name,'-']).decode().split('\f')
def celt(name,start,end):
    lines = (folder/'originals'/name).read_text(encoding='latin-1').split('\n')
    return [' '.join(html.unescape(re.sub('<[^>]+>', '', line)).split()) for line in lines[start-1:end]]
# Broad strings for Latin, English and selected Irish equivalents.
# Ambiguous roots like plantag- should be checked against the actual term.
terms={
2:['chelidon|celidon|celandine|aquilegi|columbin|colambin','primul|primrose|betonic|betony','asarum|asari|assar[oi]|wild ginger|ficaria|pilewort|lesser celandine','liquiri|glycyrrh|liquoric|licoric|valerian'],
3:['primul|cowslip|plantag|plantain|lanceol','pennywort|hydrocot|lady.s mantle|alchemill|alchimill|pede? leon'],
8:['avens|tormentil|benedicta','orchid|orchis|sat[uy]?[iuy]ri|asparag|sparag|tulcan','bistort|chicor|cicor|cichor|cychor|intib|inty[bp]'],
9:['thistle|cardu|ering|yring|eryng|sea holly','asphodel|affodil|asfodel|mandrag|mandrake','\\barum\\b|iarus|iari\\b|aaron|cuckoo.pint|ox.tongue|oxtongue'],
11:['br[yi]on|tamus|vitis nigr|vitis silves|bindweed|convolvul|calysteg','scill|squill|cepa mar|narciss|daffodil'],
15:['br[yi]on|tamus|bistort','plantag|plantain|lanceol|gladiol|yellow flag','gerani|cranesbill|drosera|ros sol|sundew'],
38:['mandrag|mandrake|c[yi]clam|ciclam|panis porcin','\\barum\\b|iarus|iari\\b|aaron|cuckoo.pint|gedair|geadhair|sagittari|arrowhead'],
39:['orchid|orchis|sat[uy]?[iuy]ri|tulcan|dahlia','bora[gij]|borragin|chicor|cicor|cichor|cychor|intib|inty[bp]'],
41:['\\b[sz]in[gzc]ib|ginger|sinnser|sigill.{0,9}salom|solomon.s seal|polygonat','sigill.{0,9}salom|solomon.s seal|polygonat|\\b[iy]ri(?:s|os)\\b|\\b[iy]re[io]|\\borris|gloiriam'],
45:['scolopendr|hart.s.tongue|dock|lapath|rumex','gerani|cranesbill|orchid|orchis|sat[uy]?[iuy]ri|tulcan','asphodel|affodil|asfodel|dahlia']
}

slots=list(csv.DictReader((folder/'../formulas/slots.tsv').open(),delimiter='\t'))
for jar,patterns in terms.items():
    assert len(patterns)==sum(x['canister']==str(jar) for x in slots)
sources=[
 ('Manlio',46,pdf('luminare-maius.pdf')[45:179]),
 ('Falcucci OCR',2,pdf('falcucci_1507.pdf')[1:]),
 ('Ó Cuinn English',5835,celt('G600005.html',5835,7399)),
 ('Ó Cuinn Irish',972,celt('G600005.html',972,2663)),
 ('Wulff Irish',500,celt('G600011.html',500,805))]
with (folder/'leads.tsv').open('w') as f:
    out=csv.writer(f,delimiter='\t',lineterminator='\n')
    out.writerow(['source','canister','start_page_or_line','end_page_or_line','span_chars','strings_in_slot_order'])
    for name,start,items in sources:
        s='\n'.join(' '.join(t.casefold().split()) for t in items)
        pos=[m.start() for m in re.finditer('\n',s)]
        # For PDFs individual entries are pages. In the HTML files they are original lines.
        for jar,patterns in terms.items():
            hits=[list(re.finditer(p,s)) for p in patterns]
            seen=set()
            for center in [m.start() for seq in hits for m in seq]:
                matches=[]
                for seq in hits:
                    candidate=next((m for m in seq if center<=m.start() and m.end()<=center+650 and m.start() not in {a.start() for a in matches}),None)
                    if candidate: matches.append(candidate)
                if len(matches)==len(hits) and min(m.start() for m in matches)==center:
                    left=min(m.start() for m in matches)
                    right=max(m.end() for m in matches)
                    if (left,right) in seen: continue
                    seen.add((left,right))
                    out.writerow([name,jar,start+bisect_left(pos,left),start+bisect_left(pos,right),right-left,' + '.join(m.group() for m in matches)])
