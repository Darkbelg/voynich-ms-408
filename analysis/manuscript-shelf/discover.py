"""Look up digitised medical books in Penn's OPenn collection on Internet Archive."""
from urllib.parse import urlencode
from acquire import get,run,ORIG
import sys,re
def metadata(book):
    assert re.fullmatch('[a-z0-9_-]+',book)
    return (book+'/ia.json','https://archive.org/metadata/'+book,60,1)
if __name__=='__main__':
    if len(sys.argv)>1:run([metadata(b) for b in sys.argv[1:]],2)
    else:
        q='collection:openn AND (identifier:cpp* OR identifier:ljs* OR identifier:mscodex* OR date:[1000-01-01 TO 1550-12-31]) AND (subject:Astrology OR subject:Medicine OR subject:Medical OR subject:Herbals OR subject:Recipes OR title:Herbal OR title:Medici* OR title:Recipe* OR title:Herb* OR title:Secreti OR title:Erbario)'
        search='https://archive.org/advancedsearch.php?'+urlencode({'q':q,'fl[]':['identifier','title','date'],'rows':600,'output':'json'},doseq=True)
        get('openn/medieval.json',search,80,1)
