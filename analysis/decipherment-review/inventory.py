"""Build the offline catalogue from the teams' unmodified CSVs."""
from pathlib import Path
import csv, html, re, collections
from urllib.parse import quote, urlsplit, unquote
here=Path(__file__).resolve().parent
def h(value):return html.escape(value,quote=True)
def source(base,path):
    name,_,frag=path.partition('#')
    p=(base/unquote(name)).resolve()
    if not p.is_file():raise ValueError((base,path))
    rel=__import__('os').path.relpath(p,here)
    return quote(rel)+('#'+quote(frag,safe='=,-.') if frag else '')
def link(href,caption):
    return '<a href="'+h(href)+'">'+h(caption)+'</a>'
def data(base,file):
    with (base/file).open(encoding='utf-8-sig',newline='') as f:
        rows=list(csv.DictReader(f))
    assert len({r['id'] for r in rows})==len(rows)>0
    for r in rows:
        assert None not in r and all(x is not None for x in r.values())
        yield {k:v.strip() for k,v in r.items()}
def build():
    tabs=[];cards=[]
    for group,file,label,title in [
        ('01-attempts','attempts.csv','Prior attempts','approach'),
        ('02-assumptions','assumptions.csv','Assumptions','assumption'),
        ('03-plants','cases.csv','Plant comparisons','case'),
        ('04-historical','historical.csv','Historical comparisons','mechanism'),
        ('05-strategies','strategies.csv','Proposals','proposal'),
        ('06-challenge','challenges.csv','Challenge results','claim'),
        ('references','headings.csv','Archive headings','heading')]:
        base=here/group
        rows=list(data(base,file))
        tabs.append('<option value="'+group+'">'+h(label)+' ('+str(len(rows))+')</option>')
        for row in rows:
            anchor=group+'-'+row['id']
            meta=' · '.join(x for x in [label,row['id'],row.get('author')] if x)
            badges=h(row.get('status',''))
            hdr='<summary><span class="over">'+h(meta)+'</span><strong>'+h(row[title])+'</strong>'
            if badges:hdr+='<span class="status">'+badges+'</span>'
            hdr+='</summary>'
            body=''
            for k,v in row.items():
                if not v or k in ('id',title,'author','status','source','url','location'):continue
                body+='<dt>'+h(k.replace('_',' ').capitalize())+'</dt><dd>'+h(v)+'</dd>'
            loc=h(row['location'])
            local=link(source(base,row['source']),'Offline evidence')
            web=row['url']
            if urlsplit(web).scheme in ('https','http'):local+=' · '+link(web,'Original source')
            if group!='references':local+=' · '+link(group+'/report.md','Team report')
            else:local+=' · '+link('references/README.md','How this index was made')
            links='<div class="refs">'+local+'<p>'+loc+'</p></div>'
            cards.append('<details id="'+h(anchor)+'" data-section="'+group+'">'+hdr+'<dl>'+body+'</dl>'+links+'</details>')
    result=(here/'template.html').read_text().replace('<!--options-->',''.join(tabs)).replace('<!--items-->','\n'.join(cards))
    (here/'inventory.html').write_text(result)
    print(len(cards),'records')
if __name__=='__main__':build()
