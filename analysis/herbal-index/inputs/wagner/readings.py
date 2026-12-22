"""Wagner's figures and readings. Numbers without a chapter are from chapter 3."""
BOOKS={
    "Cod. Kassel": ("kassel10","Kassel, 2º Ms. phys. et hist. nat. 10","second half of 9th century"),
    "Cod. 93": ("vienna93","Vienna, Österreichische Nationalbibliothek, MS 93","13th century"),
    "Cod. 187": ("onb187","Vienna, ÖNB Cod. 187","early 14th century"),
    "Cod. Montecassino": ("montecassino97","Montecassino, Abbazia Cod. 97","early 9th century"),
    "Cod. 2277": ("onb2277","Vienna, ÖNB Cod. 2277","late 15th or early 16th century"),
    "Clm 28531": ("clm28531","Munich, BSB Clm 28531","second half of 15th century"),
    "Eg. 747": ("egerton747","British Library, Egerton MS 747","early to mid-14th century"),
    "Cod. Basel": ("baselkii11","Basel, Universitätsbibliothek, K II 11","c. 1450"),
    "Sl. 4016": ("sloane4016","British Library, Sloane MS 4016","c. 1440"),
    "Mas. 116": ("masson116","Paris, École des Beaux-Arts, Masson 116","c. 1380"),
    "Ham. 407": ("ham407","Berlin, Staatsbibliothek, Hamilton 407","first half of 15th century"),
    "UB 604": ("ub604","Munich, Universitätsbibliothek MS 604","mid-15th century"),
    "Plut. 73,41": ("plut7341","Florence, Biblioteca Medicea Laurenziana, Plut. 73.41",""),
    "Conrad Gesner, Hist. plant.": ("gesner","Erlangen, Universitätsbibliothek, Gesner, Historia plantarum","16th century"),
}
DUPLICATES={
    "1.1":"jac-0151","3.1":"jac-0163","3.44":"jac-0226","3.45":"jac-0227","3.55":"jac-0127",
    "3.67":"jac-0162","3.43":"sloane4016-023v-c","3.88":"egerton747-012r-04","3.91":"baselkii11-005r-06",
}
EXCLUDED={"2.1":"diagram","3.131":"later manuscript, 16th century",**{f"3.{n}":"print" for n in [4,50,60,70,92,112,114,120,137]}}
# Figure regions in local coordinates relative to the extracted image bounds.
# Where foliage interlocks, neighbouring boxes overlap to retain both outlines.
PARTS={
    "3.5":[("left","",(0,0,132,258)),("right","Ciclamen",(77,0,289,258))],
    "3.22":[("left","Crocus orientalis",(0,0,150,214)),("right","Crocus ortense|Crocus hortense",(140,43,290,310))],
    "3.51":[("left","Papaver nigrum",(0,70,120,389)),("right","Papaver album",(107,0,290,417))],
    "3.53":[("left","Papaver album vel nigrum",(0,0,130,385)),("right","Papaver rubeum",(100,0,290,385))],
    "3.54":[("upper","Papaver",(0,0,289,228)),("lower","Papaver silvaticum",(0,230,289,534))],
    "3.94":[("left sprig","Artemisia",(145,0,208,92)),("right sprig","Artemisia",(232,0,289,100))],
    "3.101":[("left","Zinziber",(0,44,174,223)),("right","Zedoaria",(151,0,290,224))],
    "3.139":[("upper","Apium raninum",(0,0,289,222)),("lower","Apium risus",(0,218,289,596))],
    "3.141":[("left","Appium reninum",(0,0,199,205)),("right","Appium risus",(188,0,289,205))],
    "3.142":[("left","Appium emorroydarum|Appium emoroidarum",(0,102,156,255)),("right","Appios",(151,0,290,255))],
    "4.3":[("left","Sigillum salomonis",(0,0,160,287)),("right","S. sancte marie|Sigillum Sancte Marie",(140,0,289,334))],
    "4.4":[("left","Sigillum virginis|Laurus alexandrina",(0,0,128,233)),("right","Sigillum salomonis",(121,0,290,233))],
}
VARIANTS={"3.19":"Marrubium","3.42":"Camecissos","3.107":"Auellana","3.108":"Dactily",
          "3.119":"Reubabarum","4.1":"Calacantum","4.2":"Consolida regalis","4.5":"Asparagus"}
TAXA={}
def assign(figs,taxon,common="",note=""):
    for fig in figs.split():
        key=fig if "." in fig else "3."+fig
        assert key not in TAXA
        TAXA[key]=(taxon,common,note)

assign("1.2 1.3 1.4 1.5","Elymus repens (L.) GOULD","Gemeine Quecke","Wagner’s comparison of Gramen begins on p. 21.")
assign("1.6","Capsella bursa-pastoris")
assign("2.2","Asarum europaeum L.","Haselwurz")
assign("2.3","Sisymbrium officinale (L.) SCOP.","Weg-Rauke")
assign("2.4 136","Tussilago farfara L.","Huflattich")
assign("5a","","","A second plant with a forked root survives on the left. The figure title applies to the right plant.")
assign("2 3 5b 6 7 8 9 10","Cyclamen L.|Cyclamen purpurascens MILL.?","Wildes Alpenveilchen?","Comparison in §3.1.1. Species tentative.")
assign("11 12 13","Galega officinalis L.","Geißraute")
assign("14 15 16","Vicia faba L.","Saubohne")
assign("17 18 20 21","Marrubium vulgare L.","Gemeiner Andorn")
assign("19","Marrubium vulgare L.|Ballota nigra L.","Gemeiner Andorn")
assign("22a 23","Crocus sativus L.","Echter Safran")
assign("22b","Carthamus tinctorius L.","","Wagner distinguishes the thistle-like plant on p. 59.")
assign("24 25 26","Coriandrum sativum L.","Koriander")
assign("27 28 29 30 31","Orchis L.","Knabenkraut")
assign("32","Salvia officinalis L.","Echter Salbei")
assign("33","Salvia officinalis L.|Salvia pratensis L.","Echter Salbei|Wiesensalbei","Wagner favours S. officinalis on p. 66.")
assign("34","Salvia pratensis L.|Eupatorium cannabium L.","Wiesensalbei","Pp. 67–68 discuss the sage drawing.")
assign("35","Salvia pratensis L.|Salvia sclarea L.|Salvia viridis L.","Wiesensalbei|Muskateller-Salbei")
assign("36 37","Salvia sclarea L.","Muskateller-Salbei")
assign("38","Teucrium chamaedrys L.|Teucrium scordium L.","Edel-Gamander?")
assign("39 40 41","Teucrium chamaedrys L.","Edel-Gamander","Comparison in §3.1.8.")
assign("42","Teucrium chamaedrys L.?","Edel-Gamander?","Wagner links the picture to Camedreos, pp. 70–72, n. 132.")
assign("46 47 49","Papaver","Mohn","The comparison on pp. 73–75 discusses the capsules.")
assign("48 51a 51b 53a 54a","Papaver somniferum L.","Schlafmohn","See pp. 74–77.")
assign("52 53b","Papaver rhoeas L.|Papaver dubium L.","Klatschmohn?","See p. 76.")
assign("54b","Papaver rhoeas L.","Klatschmohn","Wagner identifies the lower drawing on p. 77.")
assign("57","Lupinus luteus L.|Lupinus luteum L.","Lupine","Wagner cites Zotter, table 1, p. 20 and n. 137, p. 77, with different endings.")
assign("56 58 59 61","Lupinus L.","Lupine","Comparison in §3.1.10.")
assign("62","Lupinus albus L.|Lupinus luteus L.|Lupinus angustifolius L.","Lupine")
assign("63 64 65 66","Marchantia polymorpha L.","Echtes Brunnenlebermoos","Wagner discusses the setting and the plant on pp. 83–85.")
assign("71","Umbilicus rupestris (SALISB.) DANDY","Nabelblatt","Wagner cites Zotter for Cod. 93 in table 1, p. 20.")
assign("68 69 72 74 75","Umbilicus erectus DC.?","Venusnabel|Nabelblatt","Comparison in §3.2.1.2, pp. 85–89.")
assign("73","Umbillicus erectus DC.|Umbilicus erectus DC.","Venusnabel|Nabelblatt","The appendix and section title differ in spelling. Table 1, p. 20, places Cimbalaria on 38v. The caption and appendix give 39v.")
assign("76 77","Cuscuta epilinum WEIHE|Linum usitatissimum L.","Flachsseide|Flachs","Wagner identifies threadlike dodder on flax stems, pp. 89–90.")
assign("78","Linum usitatissimum L.","Flachs","Wagner sees just three flax stems. The chapter names the missing parasite Cuscuta epilinum, p. 90.")
assign("79","Cuscuta epithymum (L.) L.|Thymus","Quendelseide","Wagner describes dodder on thyme, p. 91.")
assign("80","Thymus","","Wagner sees only the thyme host. The chapter names the missing parasite Cuscuta epithymum, p. 91.")
assign("81","Cytinus hypocistis (L.) L.|Cistus","Zistrosenwürger|Zistrose","Wagner describes Cytinus on a rockrose root, p. 93.")
assign("82","Cytinus hypocistis (L.) L.","Zistrosenwürger","Wagner sees only the parasite, p. 93.")
assign("83","Polyporus officinalis (VILL.) FRIES","Lärchenschwamm","The conifer is the host. The fungus appears at its roots, pp. 93–94.")
assign("84","Euonymus europaeus L.|Euphorbia resinifera BERG.","","Wagner assigns Euonymus to the picture and Euphorbia to the drug.")
assign("85 4.5","Asparagus tenuifolius LAM.","Zartblättriger Spargel")
assign("86","Aconitum napellus L.","Blauer Eisenhut")
assign("87","Hypericum perforatum L.","Johanniskraut","Figure and list say 151v. Appendix 2 places Ypericon on 151r.")
assign("89 90","Commiphora opobalsamum (L.) ENGL.","Balsam")
assign("93","Artemisia L.","Beifuß","Wagner describes a handover to Chiron. The object in the raised hand is indistinct.")
assign("94a 94b","Artemisia L.","Beifuß","Wagner identifies the scene as Artemisia on p. 113. Individual sprig species unresolved.")
assign("95 96","Mandragora officinarum L.","Mandragora")
assign("97 100","Alpinia officinarum HANCE","Galgant")
assign("98 101b","Curcuma longa L.","Gelbwurz")
assign("99 101a","Zingiber officinale ROSCOE","Ingwer")
assign("102 103","Myristica fragrans HOUTT.","Mazis","The aril is the subject, p. 125.")
assign("104 105 106","Myristica fragrans HOUTT.","Muskatnuss","Wagner compares the fruit representation with hazel on p. 126.")
assign("107","Corylus avellana L.","Haselnuss")
assign("108","Phoenix dactylifera L.","Dattelpalme")
assign("109","Juglans regia L.","Walnuss")
assign("110","Cocos nucifera L.","Kokospalme","Wagner describes a coconut using the walnut tree as a model, pp. 128–129.")
assign("111","Szygium aromaticum (L.) MERR. & L.M. PERRY","Gewürznelkenbaum","Spelling as printed.")
assign("113","Dracaena cinnabari BALF.f.|Dracaena draco (L.) L.","Drachenblutbaum","Possible sources of the resin.")
assign("115","Lavandula stoechas L.|Dryobalanops aromatica C.F. Gaertn.|Cinnamomum camphora (L.) J. PRESL.","Kampfer","Wagner assigns lavender to the image and the other two names to camphor.")
assign("116","Lavandula stoechas L.")
assign("117","Tanacetum balsamita L.")
assign("118","Tanacetum balsamita L.|Saussurea costus (FALC.) LIPSCH.|Costus speciosus (KOENIG) SMITH","","Wagner associates Tanacetum with the image and the other names with the root drug.")
assign("119","Rheum officinale BAILL.|Rheum palmatum L.","Rhabarber","Names refer to the drug. Wagner proposes a bindweed as a possible model for the image, p. 140.")
assign("121","Leuzea rhapontica HOLUB?|Rheum raponticum L.","Bergscharte|Rhabarber","Wagner links the image to Leuzea, the drug to Rheum, pp. 139–142.")
assign("122","Rheum raponticum L.|Leuzea rhapontica HOLUB?","Rhabarber|Bergscharte","Wagner suggests an indirect link to the Leuzea drawing despite the different leaves, pp. 142–143.")
assign("123","Thalictrum flavum L.|Ferula L.","Gelbe Wiesenraute","Wagner assigns Thalictrum to the picture and Ferula to the name.")
assign("124","Euonymus europaeus L.|Elettaria cardamomum (L.) MATON","Kardamom","Wagner assigns Euonymus to the image and Elettaria to the name.")
assign("125","Apiaceae|Operculina thurpetum (L.) SILVA MANSO|Operculina turpethum (L.) SILVA MANSO","Turbithwurzel","Wagner assigns Apiaceae to the image. Operculina spellings follow the appendix and §3.4.6 respectively.")
assign("126","Thapsia garganica L.")
assign("127 128 129 130","Rubia tinctorium L.?","Krapp?","Wagner leaves Grias unidentified, pp. 149–151. Table 1 on p. 20 cites a tentative interpretation for Cod. 93 based on colour alone.")
assign("132 133","","","Wagner leaves Apollinaris unresolved. See pp. 151–152 on the contrast between the name and the picture.")
assign("134 135","Tussilago farfara L.?","Huflattich?","Comparison based on the image, pp. 152–153.")
assign("138","Apium graveolens L.","","See pp. 157–159.")
assign("139a","Apiaceae","","See pp. 158–159 on wetland umbellifers.")
assign("139b 141b","Ranunculus sceleratus L.","Bettler-Hahnenfuß","See pp. 158–159.")
assign("140","Ranunculus acris L.?|Ranunculus ficaria L.?","","See pp. 158–160 for the alternatives.")
assign("141a","Peucedanum palustre (L.) MOENCH?|Oenanthe aquatica (L.) POIR.?","","Family clearer than species, pp. 158–159.")
assign("142a","Ranunculus ficaria L.","","See pp. 158–160 for alternatives.")
assign("142b","Apiaceae?|Euphorbia apios L.|Lathyrus tuberosus L.","","Wagner calls the picture an umbellifer and cites Euphorbia in Dioscorides and Lathyrus in Fuchs, pp. 161–162.")
assign("4.1 4.2","Consolida regalis GRAY.")
assign("4.3a 4.4b","Polygonatum odoratum (MILL.) DRUCE","Salomonsiegel")
assign("4.3b","Ruscus hypoglosson L.|Ruscus aculeatus","","The appendix gives R. hypoglosson. Wagner argues for R. aculeatus on pp. 166–167.")
assign("4.4a","Ruscus aculeatus","","Wagner compares this with the Munich Sigillum sancte marie, pp. 166–167.")
