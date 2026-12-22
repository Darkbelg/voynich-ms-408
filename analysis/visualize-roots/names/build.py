"""Assemble an offline name index without changing either source's plant identifications."""
from records import CAT, SITE, HERE, EARLY, GARDEN, ROOT, cells, read, defaultdict, Counter, csv, html, re
from hashlib import sha256
import json

# Only these authors' named research proposals from the Garden are used in the short display.
# Use the earlier notebook table for its authors. Never turn its notes into additional votes.
credit={'Edith Sherwood':'Sherwood','Velinska':'Velinska','Stephen Bax':'Bax','Dana Scott':'Scott',
        'J.K. Petersen':'J.K. Petersen','Arthur O. Tucker/ Rexford Talbert':'Tucker & Talbert'}
proposals='https://thevoynichgarden.cryptobotany.org/proposals_table'
earlyurl='https://www.voynich.nu/extra/herb_oldid.html'
notes={
 'f29r':'Four readers offered foxglove all declined to choose. The mouths point up, a poor fit for hanging bells.',
 'f41v':'All six readers chose Aconitum in a later test. The paired swellings help, but the flower hoods remain unclear. The species is open.',
 'f6v':'Castor bean and globe thistle have equal visual scores. The atlas lists castor bean first.'
}
def tsv(path,rows):
    with path.open('w') as f:
        writer=csv.DictWriter(f,fieldnames=rows[0],delimiter='\t',lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)

def register(filename,heading,url,columns,lines,warning):
    page=['<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">',
          '<title>'+heading+'</title><style>body{max-width:1180px;margin:2em auto;padding:0 15px;font:15px/1.5 system-ui;color:#153a30;background:#fbfaf4}h1{font:32px Georgia}a{color:#19634e}td,th{padding:.45em .65em;text-align:left;border-bottom:1px solid #d6dacd;vertical-align:top}table{border-collapse:collapse;width:100%}th{position:sticky;top:0;background:#153a30;color:white}tr{scroll-margin:32vh}tr:target{background:#ffdf91}tr:hover{background:#edf1e8}</style><body>',
          f'<a href="../index.html">Visualize Roots</a> · <a href="{url}">Original table ↗</a> · <a href="sources.tsv">Source register</a>',
          '<h1>'+heading+'</h1><p>'+warning+'</p><table><thead><tr>',
          ''.join('<th>'+c+'</th>' for c in ['Line',*columns])+'</tr></thead><tbody>']
    for n,r in lines:
        page.append(f'<tr id="L{n}"><td><a href="#L{n}">{n}</a></td>'+''.join('<td>'+html.escape(c)+'</td>' for c in r)+'</tr>')
    (HERE/filename).write_text('\n'.join(page+['</tbody></table></body></html>']))

def assemble():
    atlas,early,garden=read()
    db=json.loads((SITE/'atlas.js').read_text()[12:].strip(' ;\n'))
    plants={h:e for h,e in db['entries'].items() if h.startswith('H')}
    assert len(plants)==len(atlas)==134 and len(early)==129 and len(garden)==133
    register('early.html','Earlier botanical notes',earlyurl,['Folio','Theodore Petersen','Ethel Voynich · Grolier','Ethel Voynich · Beinecke'],
             [(n,[k,*v]) for k,(n,v) in early.items()],
             "René Zandbergen’s 2016 table. Both Ethel Voynich columns refer to the same person. Petersen also recorded suggestions by others. Lines refer to the archived HTML. Uncertain spellings are preserved.")
    register('garden.html','The Voynich Garden · proposal register',proposals,['Garden plant','Common name','Scientific name as listed','Recorded by'],
             [(n,r[1:5]) for n,r in cells(GARDEN) if len(r)==10],
             'Recorded attributions from QuantumLynx Research. The register includes user submissions, duplicates and disputed entries. Plant letters are the Garden’s. See the <a href="early.html">earlier notes</a> for the distinction between Petersen and Ethel Voynich. Line numbers refer to the archived HTML.')
    freq=Counter(f for f,pos in atlas)
    rows=[]
    out={}
    mapped=set()
    for h,e in plants.items():
        fol,pos=e['folio'],e['pos']
        multiple=freq[fol]>1
        project=[]
        for rank,(n,r) in enumerate(atlas.pop((fol,pos)),1):
            p=db['pages'][str(e['n'])]
            assert p['url']==r['Yale scan'] and p['file'].endswith('/'+r['Source TIFF'])
            assert [int(r[k]) for k in ['Crop left','Top','Right','Bottom']]==e['box']
            assert int(r['Rank in historical reading'])==rank
            item=dict(common=r['Plant'],latin=r['Taxon'],line=n,reason=r['Candidate traits and limitations'],
                      context=r['Historical context'])
            project.append(item)
            rows.append(dict(view=h,folio=fol,position=pos,rank=rank,name=item['common'],scientific=item['latin'],
                             context=item['context'],comparison=item['reason'],caution=notes.get(fol,''),line=n,
                             link=f'index.html#names/{h}'))
        assert 3<=len(project)<=4 and len({c['latin'] for c in project})==len(project)
        line,observations=early[fol]
        # Never infer the secondary table's lettering from a species guess. Multi-plant
        # and re-numbered foldout pages stay at page level, even when a guess seems to fit.
        pagekey=re.sub(r'([rv])\d+$',r'\1',fol)
        ids=[k for k in garden if k.split('-')[0]==pagekey]
        ambiguous=multiple or len(ids)!=1 or pagekey!=fol
        groups={}
        if not ambiguous:
            key=ids[0]
            assert key==fol+'-a' and key not in mapped
            mapped.add(key)
            for ln,common,taxon,by in garden[key]:
                if by not in credit:continue
                taxkey=(taxon or common).casefold().strip()
                proposal=groups.setdefault(taxkey,dict(common=common,latin=taxon,authors=[]))
                if proposal['common']==proposal['latin'] and common!=taxon:proposal['common']=common
                proposal['authors'].append([credit[by],ln])
        # Authors sharing a taxon string share a line. No implicit species or synonym conversion.
        alternatives=sorted(groups.values(),key=lambda g:(-len({a[0] for a in g['authors']}),g['authors'][0][0],g['common']))
        record=dict(atlas=project,review=r['Reassessment'],earlyLine=line,early=observations,
                    pageOnly=multiple,studies=alternatives,caution=notes.get(fol,''),
                    unmapped=[[k,garden[k][0][0]] for k in ids] if ambiguous else [])
        out[h]=record
    assert not atlas and len(rows)==416
    tsv(SITE/'plant-names.tsv',rows)
    roll=[]
    originals={n:r for n,r in cells(GARDEN) if len(r)==10}
    for h,d in out.items():
        for c in d['studies']:
            for author,n in c['authors']:
                raw=originals[n]
                assert raw[1]==plants[h]['folio']+'-a' and credit[raw[4]]==author
                roll.append(dict(view=h,folio=plants[h]['folio'],name=raw[2],scientific=raw[3],credit=raw[4],
                                 reference='names/garden.html#L'+str(n)))
    tsv(HERE/'studies.tsv',roll)
    (SITE/'plant-names.js').write_text('const plantRecords='+json.dumps(out,ensure_ascii=False,separators=(',',':'))+';\n')
    print(len(out),'large plants,',len(rows),'atlas rows,',len(roll),'later attributions on',len(mapped),'matched faces.')
    print('Garden codes outside one-to-one mapping:',sorted(garden.keys()-mapped))
if __name__=='__main__':assemble()
