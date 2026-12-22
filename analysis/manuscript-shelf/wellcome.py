"""Save public-domain facsimiles in Wellcome's published order."""
import json
from acquire import ORIG, TRUST, run
from scans import pages

wellcome = ['mejce2xx', 'g3zxd4t8', 'njuvenqj', 'f63maau8', 'hyv25euh']
from collection import london
wellcome += london
width = 1600

def work(book):
    return 'https://wellcomecollection.org/works/' + book

def manifest(book):
    data = json.loads((ORIG/book/'catalogue.json').read_text())
    assert data['id'] == book
    location, = [loc for item in data['items'] for loc in item['locations']
                 if loc['locationType']['id'] == 'iiif-presentation']
    assert location['license']['id'] == 'pdm'
    return location['url']

if __name__ == '__main__':
    import sys
    if sys.argv[1:]:
        assert set(sys.argv[1:]) <= set(wellcome)
        wellcome=sys.argv[1:]
    TRUST.update(['wellcomecollection.org', 'api.wellcomecollection.org', 'iiif.wellcomecollection.org'])
    run([(b+'/catalogue.json', 'https://api.wellcomecollection.org/catalogue/v2/works/'+b+
          '?include=production,identifiers,notes,items,languages') for b in wellcome])
    run([(b+'/catalogue.html', work(b)) for b in wellcome] +
        [(b+'/manifest.json', manifest(b)) for b in wellcome])
    run([job for b in wellcome for job in pages(b, width)], 6)
