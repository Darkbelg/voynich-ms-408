from pathlib import Path
import re
links=[]
for f in ['README.md','METHODS.md','index.html','chart.html']:
    text=Path(f).read_text()
    if f.endswith('.md'): paths=re.findall(r'\]\(([^)]+)\)',text)
    else:paths=re.findall(r'(?:href|src)="([^"]+)"',text)
    for link in paths:
        if link.startswith(('https:','#')):continue
        path=Path(link.replace('%20',' '))
        assert path.exists(),(f,link)
        links.append(link)
print(len(links),'relative links resolve')
