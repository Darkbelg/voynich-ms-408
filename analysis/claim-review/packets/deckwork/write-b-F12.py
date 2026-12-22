import sys
sys.path.insert(0,'tools')
from check_gq import COLS
MS='manuscript: MS 408 (script and page known); no plant'
D=dict(runner='none',climb='none',marks='none',extra='none',name=MS)
base={c:'x' for c in COLS}; base.update(D)
NF=dict(flower='n',fruit='n')
R={}
def r(i,**k):
    d=dict(base); d.update(id=i); d.update(k); R[i]=d
r('F206',root='y',stem='y',leaf='y?',flower='y',fruit='n',show='whole',rootform='horiz',stems='1',join='plain',habit='fork?',branch='none?',surface='plain',where='stem',insert='unclear',attach='stalk',divide='cut?',outline='round',margin='smooth',veins='none',change='x',pos='ends',count='1',form='petals?',petals='h',under='ball',form2='none',extra='animal?',crootleaf='h/h/h/x',
  note='Stalk swells below dark flower with thread tufts; second stalk ends in small eight-to-nine-pointed star. Unattached four-legged animal beneath flower. Root has long tail left.')
roots=dict(root='y',stem='y?',leaf='n',**NF,show='under',stems='1',surface='plain',crootleaf='h/x/x/x')
r('F069',**{**roots,'rootform':'tap','join':'line','note':'Two parallel stem lines run off page top. Parallel side roots leave only the left side; right side ends in tapering point.'})
r('F170',root='y',stem='y',leaf='y',**NF,show='whole',rootform='fork?',stems='1',join='plain',habit='unb?',branch='none',surface='plain',where='top?',insert='unclear',attach='sessile?',divide='undiv?',ringend='end?',outline='narrow?',margin='smooth?',veins='none',change='same?',crootleaf='h/h/x/x',
  note='Many overlapping pointed blades form one egg-shaped mass on a short stem; could be read as one jagged leaf. Lowest left blade has notched edge.')
r('F032',root='y',stem='y',leaf='n?',flower='n',fruit='y?',show='whole',rootform='fork?',stems='2',join='plain',habit='basal?',branch='none',surface='plain',pos='ends?',count='1',form='h',under='none',form2='bunch?',crootleaf='h/x/x/h',
  note='Arched stalk ends in about sixteen round bodies in rows with pointed tips outside; may be a leaf. Second stalk fades upward. Three limbs carry one-sided rootlets.')
r('F134',root='y',stem='y',leaf='y',**NF,show='whole',rootform='many?',stems='1',join='plain',habit='unb',branch='none',surface='plain',where='stem',insert='alt?',attach='stalk',divide='undiv',outline='oval?',margin='smooth?',veins='none',change='same?',crootleaf='h/h/x/x',
  note='Stem arches over to the right; about ten pointed blades hang on stalks from its inner side only. Some blade tips show notches.')
r('F237',root='y',stem='n?',leaf='y',**NF,show='whole',rootform='round?',stems='0?',join='cut',habit='basal',branch='none',surface='plain',where='base',insert='unclear',attach='stalk',divide='lob?',outline='oval?',margin='smooth?',veins='mid',crootleaf='h/h/x/x',
  note='Barrel-shaped ribbed body, open oval top with three stalks set in; roots below. Right blade broadly lobed, left blade triangular; middle stalk runs off page.')
r('F098',root='y',stem='n?',leaf='y',**NF,show='whole',rootform='round?',stems='0',join='plain',habit='basal',branch='none',surface='plain',where='base',insert='unclear',attach='stalk',divide='undiv',outline='oval',margin='scallop?',veins='mid?',crootleaf='h/h/x/x',
  note='Single large blade, broad at left, tapering right, small hooks along edge, row of short dashes along middle. Dark rounded body with three or four roots.')
r('F199',root='y',stem='y',leaf='y',**NF,show='whole',rootform='round?',stems='1',join='step?',habit='unb',branch='none',surface='plain',where='stem',insert='opp',attach='stalk',divide='undiv',outline='oval',margin='smooth',veins='none',change='same',crootleaf='h/h/x/x',
  note='Three pairs and one end blade, all with drawn-out tips. Rounded unpainted root body with looped limb at left and many fine roots below.')
r('F062',root='y',stem='y',leaf='y',**NF,show='whole',rootform='many?',stems='2',join='step?',habit='basal?',branch='none',surface='plain',where='base',insert='unclear',attach='stalk',divide='cut?',outline='round?',margin='scallop',veins='none',crootleaf='h/h/x/x',
  note='Bare stalk forks in two and ends open. Second stalk arches to one lobed blade. Large oblong root body passes into about six long thick roots.')
r('F163',root='y',stem='y',leaf='y',**NF,show='whole',rootform='tap?',stems='1',join='plain',habit='unb',branch='none',surface='plain',where='stem',insert='opp',attach='sessile',divide='lob?',outline='narrow',margin='coarse',veins='none',change='differ?',crootleaf='h/h/x/x',
  note='Teeth only on upper edges. Two lower pairs of blades narrow in the middle into two sections; upper pair and end blade continuous. Bulbous root with thin tail.')
r('F025',root='y',stem='y',leaf='y?',flower='n?',fruit='n',show='whole',rootform='fork',stems='2',join='scales?',habit='basal?',branch='alt?',surface='plain',where='stem?',insert='unclear',attach='stalk',divide='lob?',outline='round',margin='smooth?',veins='none',change='same',crootleaf='h/h/x/x',
  note='Basket-like ball of bristly curved bands lies between three-limbed root and stalks. Two round many-rayed bodies, no centre drawn; could be flowers. Other stalks end open.')
r('F127',root='y',stem='y',leaf='y',**NF,show='whole',rootform='tap',stems='1',join='step',habit='upper',branch='ring?',surface='plain',where='top?',insert='ring?',attach='stalk',divide='undiv?',ringend='end',outline='round',margin='scallop',veins='none',change='same',crootleaf='h/h/x/x',
  note='About ten overlapping rounded blades form a crown on five short stalks from one point. Long slanting root of twisted strands with shoulder at left.')
r('F230',**{**roots,'rootform':'horiz?','join':'plain?','note':'Rounded body bends right and is drawn out into strands. Broad stub on top ends in wavy, broken-looking line; left stub line lies in crease.'})
r('F091',**{**roots,'rootform':'horiz','join':'step?','note':'Winding horizontal body with short hairs, mostly below; far end curls back. Two curved flaps stand beside the stub, whose slanting top is closed.'})
r('F192',root='y',stem='y',leaf='y',flower='n?',fruit='n',show='whole',rootform='horiz?',stems='1',join='plain',habit='unb?',branch='none',surface='plain',where='stem',insert='alt?',attach='stalk',divide='undiv',outline='round',margin='scallop',veins='none',change='same',crootleaf='h/h/x/x',
  note='Four round blades with large scallops on long stalks; no centre drawn, though they resemble flower heads. Short root runs out to right in a point.')
r('F055',root='y',stem='y',leaf='y',**NF,show='whole',rootform='fork?',stems='1',join='plain?',habit='fork?',branch='none',surface='plain',where='stem',insert='unclear',attach='stalk',divide='undiv',outline='oval?',margin='smooth',veins='none',crootleaf='h/h/x/x',
  note='Neck splits into three or four stalks, one bearing a broad blade drawn out to a long hooked tip. Root limbs loop and cross.')
ids='F206 F069 F170 F032 F134 F237 F098 F199 F062 F163 F025 F127 F230 F091 F192 F055'.split()
open('readers/ms/b-F12.tsv','w').write('\n'.join(['\t'.join(COLS)]+['\t'.join(R[i][c] for c in COLS) for i in ids])+'\n')
X='''F206|complete|yes|n|n|touches|fold|long root tail ends against the neighbouring drawing's leaf|root, stalks, star-shaped blade and flower all drawn
F069|root|yes|n|n|none|cut|stem lines run off the page above the root|root with two stem lines only, no leaves
F170|shortened|yes|n|n|none|whole|-|root and leaves, no flower or fruit
F032|shortened|no|n|n|touches|cut|arched stalk meets thick crown at a drawn line; gaps below crown|branched root with stalk and one body, no plain leaves
F134|shortened|yes|n|n|touches|fold|small gaps where thin roots meet the stem base|root, leafy stem, no flower or fruit
F237|shortened|yes|y|n|joined|cut|stalks stand in open top; neighbour's stalk meets same lobed blade|root body with cut top, stalks and blades, no flower
F098|shortened|yes|n|n|none|whole|leaf stalk enters root body at its left edge|root with one leaf only
F199|shortened|yes|n|n|none|whole|stem lines run down into the root body|root, stem and seven leaves, no flower
F062|shortened|yes|n|n|none|whole|forked stalk ends open without leaf or flower|root with one leaf and bare stalk
F163|shortened|yes|n|n|touches|fold|-|root, stem and toothed leaves, no flower
F025|shortened|no|n|n|none|whole|bristly ball between root and stalks; side stalks end open|root with stalks and two rayed blades
F127|shortened|yes|n|n|none|whole|root shoulder projects at left of the stem|root, stem and leaf crown, no flower
F230|root|yes|n|n|none|fold|left side of stub vanishes in the crease|root with short stub, no leaves
F091|root|yes|n|n|none|whole|flaps stand free beside the stub|hairy horizontal root with short stub, no leaves
F192|shortened|yes|n|n|none|whole|stalk lines do not close where branches meet|root and scalloped blades, no separate flower
F055|shortened|yes|n|n|touches|whole|root limbs cross and loop over each other|root with stalks and one leaf'''.split('\n')
open('readers/ms/x-b-F12.tsv','w').write('\n'.join(['\t'.join('id class sure cutface binding neighbour edge breaks deciding'.split())]+[l.replace('|','\t') for l in X])+'\n')
