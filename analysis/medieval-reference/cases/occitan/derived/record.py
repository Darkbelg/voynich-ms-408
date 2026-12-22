from pathlib import Path
import hashlib, re
# Run in the case folder. After the independent readings were saved, adopt the second reader's Unicode sign convention, with visible alternatives below.
pages=['fenolh','uffrasia','mayre','saluia','scabiosa','fum']
ends=[5,8,14,19,25,30]
raw=Path('../../readers/oc.md').read_text()
tx={}
for i,x in re.findall(r'^(\d\d) (.+)$',raw,re.M):
    tx[int(i)]=x
assert len(tx)==30
changes={
5:('corrūpudas','corrūpudas [/?]'),
6:('deuffrasia','d˙uffrasia'),
7:('de tela','d˙ tela'),
13:('rtana beuent','rtana [·?] beuent'),
15:('[afortar?]','[ꝯ?]fortar'),
17:('aforta','[ꝯ?]forta'),
18:('peyrimēt','p[o?]yrimēt'),
19:('palatiquimēt','palatiquamēt'),
20:('de piets','d˙ piets'),
22:('/ donant','[/?] donant'),
24:('si engoyssan','s[e?] engoyssan'),
26:('de fum','d˙ fum'),
27:('mezinas','[merenas?]'),
28:('de malas humors','d˙ malas[ ]humors'),
29:('de malau','d˙ malau'),
30:('de peyriment dumors corrūpudas','d˙ p[o?]yriment dumors corrūpudas'),
}
for i,(a,b) in changes.items():
    assert a in tx[i]
    tx[i]=tx[i].replace(a,b)
comments="""Crease through en. Read laua from the last entry of 28r. Qui or que remains open.
Virgules separate clauses. Narrow strokes in neruis allow several divisions.
The tall stem before re is open. Likely opens. Compare the distinctive initial of ronhons with 8.
Romp matches 26v and 29r. No clear break in delestomac.
Compare the raised mark with 11 and the full form in 4. Faint line after last word.
Dot high to the right of d. An oblique tick supports i after s despite staining at the right.
Compare cōtra la laganha on 28r. Tiny separated stroke by d may stand for e.
Completes con-forta. Final group recurs in 3.
Loop around initial. Two tall strokes after Cabra. Margin seems to retain one f.
Long straight q with arch. The y descender from mayre above nearly touches donas.
Lurs and flors nearly touch. Raised hook above o. Rising mark after ma.
Mid-word strokes in neteia also allow netcia. Another split at the right.
The q descends straight, unlike the hooked abbreviation in 7. A speck before beuent may be punctuation.
Two tall stems followed by a descender. Compare h in miech. Culher preferred over cullyer.
Compact curl before f, possibly a. Compare conforta in 2.
Arch with small detached lozenge next to m. Memoria likely.
The point of the heart almost meets the arch below. A stroke crosses h and the next letter in ronhōs. Aforta also possible.
The first vowel could be e. Final curl has tra to its right. The mark above bo lies close to los in 17.
Abrasion below the beginning. Letter sequence and interpretation uncertain. Compare 3r only for a possible sense.
Tall s and small c nearly merge. The small mark paired with d might be compressed e.
The outline follows de with no dot at its left. Compare 17. Last letter of pietz less rounded than in 20.
Two difficult groups. Esmorits and estauanits are also possible. Oblique stroke may belong to d.
The boundary after am is narrow.
The s in se extends into the line below. Si is possible. Final cor continues into 25.
Stain under the last letters of cors. Together the last two lines give corrompudas.
Initial lacks a clear y tail. Two different raised marks in the name, one like a small 9, then a loop above t. Gap uncertain.
The reading of the final noun remains open between a form like morenas on 29r and mezinas.
No clear gap before humors. Compare the wording in 10 with a different noun.
Small high stroke between m and nt. The final word continues.
Left stroke of et faint, possibly it. The middle of poyriment seems written out unlike 18. Compare 5.""".splitlines()
assert len(comments)==30
with open('lines.tsv','w') as f:
    print('passage','line','diplomatic','expanded','note',sep='\t',file=f)
    for i,d in tx.items():
        name=next(k for e,k in zip(ends,pages) if i<=e)
        x=d
        for a,b in [('q̃rtana','q(ua)rtana'),('q̄','q(ue)'),('q̃','q[(ui)?]'),('ꝯ̃','(contra)'),('ꝯ','(con)'),('²','(r)'),('ꝑ','p(er)'),('ūp','u(m)p'),('d˙','d[e]'),('ēps','e(m)ps'),('m̄oria','m(em)oria'),('ēt','e(n)t'),('ō','o(n)'),('♡','(cor)'),('āt','a(n)t'),('fum⁹ t̃re','fum[(us)?] t[(er)?]re')]:
            x=x.replace(a,b)
        print(name,i,d,x,comments[i-1],sep='\t',file=f)
boxes=[(735,320,3940,1100),(735,1085,3940,1570),(735,1580,3940,2460),(735,2445,3940,3230),(735,3215,3940,4080),(735,4045,3940,4800)]
english=[
'Fennel water is good for sight [when one] washes the eyes with it. It strengthens the nerves, makes urination easy, purges the kidneys, [opens] veins obstructed by viscous humours, breaks up the phlegm of the stomach, purges the chest and helps against corrupt humours.',
'Eyebright water is good for sight and [itching] of the eyes, against eye discharge and [for] a film over the eyes. It strengthens the bladder and kidneys.',
'Water of mayre silua, otherwise Cabraffuelh [honeysuckle], is good for women whose womb is obstructed and who cannot have their “flowers” [periods]. It purges the spleen and all melancholy, cleans the liver and purges all viscous humours. It is good for quartan fever, drinking half a spoonful in the morning and evening.',
'Sage water is good for strengthening the brain, the nerves and the memory. It clears the chest of phlegm and strengthens the heart, the cold liver and the kidneys. It helps against the putrefaction of humours and is good against every [unresolved condition, possibly paralysis].',
'Scabious water is good against any swelling or abscess of the chest and heart. It opens the chest. It is good in times of epidemic and for [two uncertain groups], giving it to them to drink with theriac. It is good for children when they are in great distress and for all corrupt humours inside the body.',
'[Fumitory] water is good for the spleen swollen and irritated by illness, quartan fever or [uncertain cause]. It is good for the liver obstructed by bad humours. In general it protects the body from fevers, illness and putrefaction of corrupt humours.']
grammar=[
'The feminine subject ayga governs es bona. Subsequent third-person verbs share it. Fa leu pissar has a causative verb and infinitive.',
'The construction changes from per plus a noun phrase to contra plus a noun. Et con / forta begins a new predicate across a line break.',
'Autrament introduces an alternative name. Donas supplies the plural subject of an and podon in a relative clause. Beuent introduces an adverbial phrase.',
'Per with infinitive gives the purpose. Three objects follow, each with its own article. A second list follows the finite verb in line 17.',
'The second de repeats a preposition before an outline sign. Donant la lur has a feminine object and plural recipients. Quant introduces a time clause.',
'Enflada and endignada agree with melsa. Empachat agrees with masculine fege. Generalment begins a broader claim.']
layout=['Tall initial, faint marginal ending. The damaged fold crosses the first line.','Three lines, pointed marginal mark, final predicate split.','Looped initial, two right-edge continuations and a short last line.','Two-lobed sign between dots on the third line. Short final line.','Two-lobed sign near the left of the second line. Brown spot at foot.','Looped A, two raised marks in the name, two words split across lines.']
cautions=[
'The opening relative or conditional clause has a damaged letter group. Huebre is tentative.',
'The high dot by d, prusiment and the syntax of de tela need review.',
'Flors as menses is contextual. No specific indication is attached unambiguously to the dose.',
'The prefix before forta is ambiguous. The last condition is unresolved. Cor is an inferred reading of a drawing.',
'The two groups before donant are uncertain. The outline does not specify the spelling cor.',
'The plant name is heavily abbreviated. The last cause on line 27 remains open.']
with open('passages.tsv','w') as f:
    print('id\tshelfmark\tdate\torigin\tlanguage\twork\ttopics\tfolio\tlocation\timage\tbbox\tsource\tenglish\tgrammar\tlayout\tcaution',file=f)
    for i,k in enumerate(pages):
        topics='herbal|pharmacy'+('|reproduction' if k=='mayre' else '')
        first=1 if i==0 else ends[i-1]+1
        print(k,'London, Wellcome Collection, MS.418','Mid-15th century','France','Occitan','Medicinal waters, catalogue item 6',topics,'28v',f'Single column, block {i+1}, lines {first}–{ends[i]}','originals/28v.jpg',','.join(map(str,boxes[i])),'originals/28v.jpg',english[i],grammar[i],layout[i],cautions[i],sep='\t',file=f)
iiif='https://iiif.wellcomecollection.org/'
urls={'MS418.pdf':(iiif+'pdf/b19295121','b19295121, complete PDF, 75 pages'),
      'manifest.json':(iiif+'presentation/b19295121','IIIF Presentation 3, b19295121, 74 canvases'),
      'alt.html':('https://wellcomecollection.org/works/nfn83dce','nfn83dce, catalogue record for MS.418'),
      'thumb.jpg':(iiif+'thumbs/b19295121_ms_418_0001.JP2/full/!200,200/0/default.jpg','catalogue thumbnail, canvas 1'),
      'rialto.html':('https://www.rialto.unina.it/testi_pratici/las-vertutz-de-las-herbas/','Las vertutz de las herbas, web edition, no revision date shown')}
for i,fol in [(9,'3r'),(56,'26v'),(57,'27r'),(59,'28r'),(60,'28v'),(61,'29r'),(62,'29v')]:
    urls['28v.jpg' if i==60 else f'{i:04}.jpg']=(iiif+f'image/b19295121_ms_418_{i:04}.JP2/full/full/0/default.jpg',f'IIIF Image 2, canvas {i}, f. {fol}, full JPEG')
with open('sources.tsv','w') as f:
    print('path\turl\tinstitution\tretrieved\tversion\tsha256',file=f)
    for filename,(url,version) in urls.items():
        p=Path('originals',filename)
        author='RIALTO, Università degli Studi di Napoli Federico II' if filename=='rialto.html' else 'Wellcome Collection'
        print(p,url,author,'2026-12-19',version,hashlib.sha256(p.read_bytes()).hexdigest(),sep='\t',file=f)
