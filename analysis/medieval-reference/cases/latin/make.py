from pathlib import Path
import json,csv,hashlib,os
from PIL import Image
def emit(name,header,rows):
    with open(name+'.tsv','w') as f:
        print(*header.split(),sep='\t',file=f)
        for row in rows:
            assert len(row)==len(header.split())
            print(*row,sep='\t',file=f)
def sha(file):return hashlib.sha256(Path(file).read_bytes()).hexdigest()
catalogue='https://manuscripta.at/_scripts/php/msDescription2_m1_NEU.php?ID=36297&IDinitia='
onb='Österreichische Nationalbibliothek'
manifest=json.load(open('originals/vmanifest.json'))
src=[]
def source(path,url,version,inst=onb,date='2026-12-19'):
    src.append((path,url,inst,date,version,sha(path)))
source('originals/vienna.html',catalogue,'AT8500-SN2644, ID 36297','Austrian Academy of Sciences, manuscripta.at')
source('originals/quicksearch.html','https://data.onb.ac.at/rec/AL00465227','AC14244778, catalogue shell')
source('originals/viewer.html','https://digital.onb.ac.at/RepViewer/viewer.faces?doc=DTL_3506830','DTL_3506830, viewer shell')
source('originals/vmanifest.json','https://api.onb.ac.at/iiif/presentation/v3/manifest/DTL_3506830','IIIF Presentation 3, 10020524')
for i,c in enumerate(manifest['items'],1):
    f=f'originals/c{i:03}.jpg'
    if Path(f).exists():
        im=Image.open(f)
        im.load()
        assert im.size==(c['width'],c['height'])
        source(f,c['items'][0]['items'][0]['body']['id'],f'IIIF Image 3, 10020524 canvas {i}, max')
    else:print(f,'missing')
refs='../../../decipherment-review/04-historical/table/'
for rec in csv.DictReader(open(refs+'sources.csv')):
    if rec['path']=='edition.html' or 'bouchard-overlap/' in rec['path']:
        dest=Path(refs)/rec['path']
        assert sha(dest)==rec['sha256']
        source(os.path.normpath(dest),rec['url'],rec['version'],rec['author'],rec['retrieved'])
emit('sources','path url institution retrieved version sha256',src)
data=[
('04v','214,52,1390,1570','525,59,750,154','236,1385,1390,1570',
'Figs. Fresh figs. Constitution, hot and moist in the first degree. The better ones are white, cleaned and peeled. Benefit, they clear sand from the kidneys, thin the humours and [probably] protect against poison. Harm, they cause [bloating?] and thickness. Removing the harm, with muri [untranslated] and sour syrup. What do they produce? A commendable humour. Which constitution and age, at what time and in what region do they suit best? A cold nature [uncertain], old and very advanced age, autumn, in a northern region.',
'Plural verbs follow Fichus recentes. The paired adjectives share a single degree expression. Meliores and albe imply feminine plurals. The dative cui occurs twice, followed by two settings of time and place.',
'First caption uses ⁊ between shortened qualities. Several headings have red underlining. The question begins partway through line 4 and continues on 5.',
'The scope of one degree across both qualities is inferred. The first harm, the term muri and the compressed closing fri. nē remain uncertain.'),
('05r','135,48,1300,1610','574,65,834,210','145,1430,1300,1610',
'Grapes. Constitution, hot in the first degree, moist in the second. The better ones are white, thin-skinned and watery. Benefit, they loosen the bowels and hasten fattening. Harm, they induce thirst. Removing the harm, with sour pomegranate. What do they produce? Good blood. They best suit those cold by nature, the very old, in autumn, in a northern region.',
'Calide and humide appear plural feminine, each with a degree. Subtilis corticis is a descriptive genitive. The short closing starts at Magis conueniunt, with no preceding cui questions.',
'The first red underline reaches into the first quality. The caption breaks inside uen/trem. A single regional adjective occupies line 5.',
'Reading of lassant as loosening depends on context. A raised mark may change nature to natura.'),
('05v','200,48,1420,1625','545,54,808,183','220,1440,1407,1620',
'Peaches. Constitution, cold in the second degree, moist in the third [another reader proposes second]. Choice, fragrant ones are better. Benefit, they help in burning fevers. Harm, they spoil digestion. Removing the harm, with fragrant wine. What do they produce? Thin phlegm. Which constitution and age, at what time and in what region do they suit best? Those hot by nature [uncertain], young people, summer and a southern region.',
'Odorifera and meliora take neuter plural agreement with Persica. With cum and uino the same adjective ends in -o. Febribus adurentibus crosses a line. The final dative expressions appear compressed.',
'Electō is separately underlined. Quid generant begins underlined, then splits across two physical lines. The last line has the season and place.',
'The last words on caption line 3 are crowded and partly overwritten or touched. The two ordinal signs differ. Three shafts favour iijº over ijº in the second group.'),
('06r','160,45,1325,1570','646,52,897,182','171,1360,1325,1565',
'Plums [heading probably Brugna]. Constitution, cold in the first degree, moist in the second. Choice, sweet [Damascus plums?]. Benefit, they draw out bile. Harm, they hinder the stomach [ending uncertain]. Removing the harm, with rose sugar. What do they produce? A watery humour. Which constitution and age, at what time and in what region do they suit best? Choleric young people, summer, in a hot region.',
'The verbs educunt, impediunt and generant appear plural. Cum takes the ablative zucaro rosaceo. Colericis iuuenibus may name one group or two. The age and constitution need not be separate phrases.',
'The title and first caption word share an elaborate initial. The object of Quid generant continues into the next line. A flourish returns beneath the last word.',
'The index reads Pruna. The title appears to have gn and an initial unlike Persica. The form after Electio and the contraction for stomach are uncertain. A vertical pale strip affects two lines.')]
rows=[]
for i,(fol,bbox,top,bot,en,gr,la,ca) in enumerate(data,12):
    f=f'originals/c{i:03}.jpg'
    rows.append(('t'+fol,'Wien, ÖNB, Cod. Ser. n. 2644','1380–1399','Northern Italy (Lombardy or Verona)','Latin','Tacuinum sanitatis','herbal',f'f. {fol.lstrip("0")}',f'Canvas {i}. Title L1 [{top}], caption L2–5 [{bot}].',f,bbox,f,en,gr,la,ca))
emit('passages','id shelfmark date origin language work topics folio location image bbox source english grammar layout caution',rows)
