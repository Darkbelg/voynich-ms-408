"""Working name -> accepted genera and historical labels -> uncited labelled pictures, one per family of related books.
Uses only written catalogue fields. Nothing is chosen by eye."""
import csv, re, sys
from collections import defaultdict
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from genera import load, ROOT
from match import fold
# working name number: (short name, accepted genera, optional regex on folded label for historical group names)
W = {1:('Deadly nightshade','Atropa',''),2:('Vervain','Verbena',''),3:('Black henbane','Hyoscyamus',''),4:('Pansy','Viola','tricolor|pansy|herba trinitatis'),
5:('Castor','Ricinus',''),6:('Herb Paris','Paris',''),7:('Water lily','Nymphaea Nuphar',''),8:('Poppy','Papaver',''),9:('Daisy','Bellis',''),
10:('Knapweed or cornflower','Centaurea',''),11:('Hemp','Cannabis',''),12:('Borage','Borago',''),13:('Cranesbill','Geranium Erodium',''),
14:('Lunaria','Botrychium','lunaria'),15:('Dropwort','Filipendula','filipendula'),16:('Nigella','Nigella',''),17:('Rupturewort','Herniaria',''),
18:('Yarrow','Achillea','mil+efol'),19:('Black bryony','Dioscorea',''),20:('Self-heal','Prunella',''),21:('Speedwell','Veronica','cam[ae]dr|chamaedr'),
22:('Masterwort','Astrantia',''),23:('Bistort','Bistorta','bistort'),24:('Bogbean','Menyanthes',''),25:('Plantain','Plantago',''),26:('Campion','Silene Lychnis',''),
27:('Butterbur','Petasites',''),28:('Lupin','Lupinus',''),29:('Mercury','Mercurialis',''),30:('Houseleek','Sempervivum',''),31:('Thistle','Carduus Cirsium Silybum',''),
32:('Dragon arum','Dracunculus','dragont|dracont|serpentaria|dragons'),33:('Eryngo','Eryngium',''),34:('Moss','',''),35:('Spotted persicaria','Persicaria','persicaria'),
36:('Burnet','Sanguisorba Poterium','pinpinel|pimpinel|burnet'),37:('Bittercress','Cardamine',''),38:('Burdock','Arctium',''),39:('Elecampane','Inula','helenium|enula'),
40:('Pot marigold','Calendula',''),41:('Ground ivy','Glechoma',''),42:('Artichoke or cardoon','Cynara',''),43:('Twinflower','Linnaea',''),44:('Asarabacca','Asarum',''),
45:('Teasel','Dipsacus',''),46:('Liquorice','Glycyrrhiza',''),47:('Wood anemone','Anemone Anemonoides',''),48:('Comfrey','Symphytum',''),49:('Germander','Teucrium','scordi'),
50:('Peony','Paeonia',''),51:('Baneberry','Actaea',''),52:('Wormwood','Artemisia',''),53:('Bindweed','Convolvulus Calystegia','volubil'),54:('Nettle','Urtica',''),
55:('Sorrel','Rumex','acetos'),56:('Wild strawberry','Fragaria',''),57:('Tuberous orchid','Orchis Dactylorhiza','orchis|satyri|satiri|testiculus|palma christi'),58:('Oak','Quercus',''),
59:('Maidenhair fern','Adiantum','capillus veneris'),60:('White bryony','Bryonia',''),61:('Columbine','Aquilegia',''),62:('Ivy','Hedera',''),63:('Polypody','Polypodium',''),
64:('Cinquefoil or tormentil','Potentilla',''),65:('Solomon’s seal','Polygonatum',''),66:('Lily','Lilium',''),67:('Cowslip','Primula',''),68:('Cypress','Cupressus',''),
69:('Cyclamen','Cyclamen',''),70:('Mint','Mentha',''),71:('Lesser celandine','Ficaria',''),
72:('Borage family','Borago Echium Anchusa','')}
FAMILY = {}
for f, bs in {'dioscorides':'jac nap m652','tractatus':'m873 well626 rome sloane4016 egerton747 masson116 h277 latin6823 plut7341','alchemical':'florence pavia paviahortus bologna153 trento1591 well336x burlington redi165',
 'apuleius':'cotton kassel10 montecassino97 vienna93 eton204 ashmole1431 plut7316 munich337 onb187','marciana':'marciana','carrara':'carrara','belluno':'belluno','auslasser':'auslasser',
 'well336':'well336','clm28531':'clm28531 baselkii11 ub604 onb2277 ham407','ma592':'ma592','tacuinum':'tacuinum tacuinum-paris tacuinum-rome tacuinum-liege','chigi':'chigi158 chigi159'}.items():
    for b in bs.split(): FAMILY[b] = f
def cited():
    t = (ROOT / 'PLANTS.md').read_text(); return set(re.findall(r'compare/[HF]\d{3}/([\w-]+)', t))
def pool():
    P = load(); c = cited(); out = {}
    for n, (name, gen, rx) in W.items():
        g = set(gen.split()); fresh = defaultdict(list); used = []
        for p in P:
            if not p['image'] or p['status'] in ('missing', 'group'): continue
            lab = fold(p['label'] + ' ' + p['common'])
            if (p['genera'] & g and len(p['genera'] - g) == 0) or (rx and re.search(rx, lab)):
                (used if p['id'] in c else fresh[FAMILY.get(p['book'], p['book'])]).append(p)
        out[n] = (name, dict(fresh), used)
    return out
if __name__ == '__main__':
    for n, (name, fresh, used) in pool().items():
        print(f"{n:3} {name:24} families {len(fresh):2}  fresh {sum(map(len, fresh.values())):3}  cited {len(used):2}  " + ', '.join(f"{k}:{len(v)}" for k, v in fresh.items()))
