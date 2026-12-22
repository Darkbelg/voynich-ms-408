"""Store only the changed passages so the pre-review experiment stays reproducible."""
import hashlib,json
from ..model import HERE,table
BASE=HERE/'carry/before'
DIGEST='3783376a14c3133771c5dd517d966e16c6bd257875d3adfeabcce4ee3303700d'

def restore(data,target="edition4"):
    for file,edition,digest in [
        ('twentieth.tsv','edition20','2cad92b4ed069fd506283146817f22637a1ed5b2b44203f748e47a48ce379f3b'),
        ('nineteenth.tsv','edition19','b2c801bb05639321e98ce0b0d21edce68993b82b2ccd566ff0a96055728b08a0'),
        ('eighteenth.tsv','edition18','bcf2100f8ecfa389523ce62b5de5da4604e815209c734d3d4f357ea1a2bd173d'),
        ('seventeenth.tsv','edition17','8bb07cb02765526c675485e4c4d8eca7b6bcf8d829ef6a3c31a29c08e1e7a121'),
        ('sixteenth.tsv','edition16','939103ddce9c26e8d4ac1c01b12daf379e07982964edc9e6bc63dc3271a236e2'),
        ('fifteenth.tsv','edition15','bedd8e317e097f00df8dfe046aa95c1e11b52178ef5792814b53e7e57b46ac78'),
        ('fourteenth.tsv','edition14','d1cd1a2a4566e4d85c7984a03683cba72d660d5c673a70a4b73440833cce4193'),
        ('thirteenth.tsv','edition13','55fb913b489712e6956bf0d9dd111ae6d41eb34f20a102d0d8e730153b3658dd'),
        ('twelfth.tsv','edition12','441698e2ba85591d0ff50ae3df0012e409cdc2ef45b4ec4c2be9093026fec0d4'),
        ('eleventh.tsv','edition11','f41f2743d04dc2c2b477f62ec8b07b792cd79985b8d6c7b23ff98ef50e8e05cc'),
        ('tenth.tsv','edition10','cd89615ca876232126852a7dd942ff530d397f4c81a7c4b7e1187119c3b5a210'),
        ('ninth.tsv','edition9','91c6d7485c0a68b8996370273940dbf0b2f7e46238cacad51e55a3039ee28130'),
        ('eighth.tsv','edition8','8d15cb4047294c89ca938f712fd2dbffd7b22c17e7d9d67bb0b7d34622f6981a'),
        ('seventh.tsv','edition7','2f2716cb43b5a3d6474dd8089a3135eb8837e769813d652152f319995ca610b0'),
        ('sixth.tsv','edition6','e95197dc9f02eeedcff107055139fce1c0f7476201f7430222c9109334be912e'),
        ('fifth.tsv','edition5','c7ec2383d546361e7f274229ad61a39890017bd7ae7d853b58f2df60843c2a7d'),
        ('sites.tsv','edition4',DIGEST)]:
        for t in table(BASE/file):
            p=data['pages'][int(t['scan'])-1]
            idx=int(t['idx'])
            p['evidence'][idx]=[t['decision'],t['grade'],t['details']]
            if 'priorTrial' in p:
                p['priorTrial'].pop(str(idx),None)
                if not p['priorTrial']:del p['priorTrial']
            p.pop(edition,None)
            if edition=='edition7':p.pop('detachedRows',None)
        raw='const manuscript='+json.dumps(data,ensure_ascii=False,separators=(',',':'))+';\n'
        assert hashlib.sha256(raw.encode()).hexdigest()==digest,edition
        if edition==target:return data['pages']
    raise ValueError(target)
def pages(target='edition4'):
    raw=(HERE.parent/'readings.js').read_text()
    return restore(json.loads(raw.split('=',1)[1].rstrip(';\n')),target)
if __name__=='__main__':print(len(pages()),'scans reproduced')
