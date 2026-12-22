import re,html,csv
def clean(s):return ' '.join(html.unescape(re.sub('<.*?>','',s)).split())
with open('catalogue.csv','w') as f:
 w=csv.writer(f)
 w.writerow(['set','file','current','source','family','common','greek','folio','position','comment'])
 for i,s in enumerate(open('originals/m652.html').read().split('<article')[1:],1):
    values=[clean(x) for x in re.findall(r'<dd class="col-7">(.*?)</dd>',s,re.S)]
    image=re.search(r'<img src="./data/images/(.*?)"',s)
    assert len(values)==8 and image and f'Set {i}<' in s,(i,values)
    w.writerow([i,image[1]]+values)
