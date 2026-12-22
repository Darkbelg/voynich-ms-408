import sys; sys.path.insert(0,'tools')
from check_gq import COLS
R='''R026|y y y n n|whole many 1 line? none|upper? alt plain|both unclear mixed two x narrow smooth none differ|x x x x x x|none none none|brown/green/x/x|-|Broad sword-like leaves at the base; small stalked pointed blades in groups of 3-5 at the ends of three upper arms; no flowers
R057|y y y y n|whole tap 1 plain none|lower alt plain|stem alt stalk? cut x oval? smooth none differ|ends 20 rays x none? none|none none none|white/green/yellow/x|a chrysanthemum came to mind|Leaves with blunt finger-like lobes; upper leaves small and undivided; some terminal bodies still closed and green
R088|y n? y y n|whole tap 0 scales none|basal none plain|base unclear stalk undiv x heart scallop rad x|basal 7 petals 5 none? none|none none none|brown/green/purple/x|violet came to mind|Flower stalks bent over at the top; two thin side threads leave the crown
R119|y y y? n y|whole tap 1 plain none|fork ring? plain|top? unclear h fine? x h h h h|ends 3 ball? x none none|none none none|brown/green/x/brown|ears of wheat came to mind|Three tall ears of overlapping pointed scales; faint feathery green foliage behind their bases, partly under writing; ears code poorly under form
R150|y y y n n|whole tap? 1 line? none|unb none plain|stem alt stalk fine x oval? coarse mid smaller|x x x x x x|none none none|brown/green/x/x|mugwort or wormwood came to mind|Main root bends sideways and branches; one leaf left as an unfinished outline; stem tip carries unopened foliage
R181|y n? y y n|whole many? 0? line none|basal none hair|base unclear stalk undiv x round coarse rad basal_|basal 3 rays x ball? none|none none none|white/green/pink/x|coltsfoot came to mind|Two hairy leafless flower stalks, three smooth leaf stalks; leaves with widely spaced sharp points; root uncoloured
R212|y y y y n|whole fork 1 plain none|lower opp plain|stem opp sessile undiv x oval smooth none same|ends 21 petals 5 none? none|none dots? none|yellow/green/yellow/x|St John's wort came to mind|Fine yellow strokes radiate beyond the petals; about half the bodies are pointed buds in green cups; some flowers have six points
R243|y y y y? n|whole many 1 plain none|unb none plain|stem opp stalk cut x oval? smooth none same|one 1 ball? x none none|none dots none|brown/green/yellow/x|-|Each leaf has three pointed lobes with one pale hole each; neighbouring leaves touch tip to tip; terminal body cone-like, overlapping scales
R274|y y y y y|whole tuft 1 plain none|lower alt? plain|stem alt clasp cut? x oval? coarse mid smaller|ends 21 cup? x tiles? spiny?|none none none|brown/green/yellow/white|groundsel came to mind|Stem red; striped cylindrical green heads with short yellow tuft; one white bristly globe; two emptied reflexed heads
R305|y y y n n|whole tap 1 plain none|unb none plain|both opp? stalk r7 x oval smooth mid differ|x x x x x x|none none none|brown/green/x/x|valerian came to mind|Lower leaves of separate blades in two rows, upper leaves smaller with joined toothed lobes; no flowers
R336|y y y y n|whole tap 1 plain none|upper? alt hair|stem mixed sessile undiv x oval smooth side smaller|ends 20 rays x none? none|none none none|white/green/blue/x|-|Long yellow beak projects from each pale blue star; three bodies still closed; leaf edges hairy
R367|y y y y? y|whole many 1 plain none|lower opp plain|stem alt? sessile? undiv x oval smooth mid same|ends? 20 tube? x none pod?|none none none|yellow/green/green/green|-|One green three-pointed top body; four outlined heart-like bodies in pairs on the stem; seven wavy-edged finger-like bodies on lower branches
R398|y y y y n|whole horiz? 1 plain none|lower alt plain|stem ring sessile undiv on oval? coarse mid smaller|ends 3 rays? x collar? none|none none none|brown/green/white/x|-|Rings of five to seven toothed blades, possibly one divided leaf each; two flowers, the right one with about six petals
R429|y y y y y?|whole tap? 1 plain none|fork none? plain|stem alt stalk undiv x oval scallop? side same|spike 20 tube x ball? crown?|none none none|red/green/red/green|henbane came to mind|Orange-red pointed flower in a green cup ends each arm; toothed green cups sit singly along both arms; root branches sideways
R460|y y y y n|whole tap 2 plain none|lower? opp plain|stem opp stalk undiv x heart? scallop? side smaller|spike 21 lip x collar none|none none none|white/green/pink/x|clary sage came to mind|Curled pink and yellow bodies in pairs along several upright axes; second short flowering stem beside the main one'''
out=['\t'.join(COLS)]
for l in R.split('\n'):
  p=l.split('|'); row=[p[0]]
  for x in p[1:-3]: row+=x.split()
  row+=p[-3:]
  row=['x' if c=='basal_' else c for c in row]
  assert len(row)==len(COLS),(p[0],len(row),len(COLS))
  out.append('\t'.join(row))
open('readers/deck/b-26.tsv','w').write('\n'.join(out)+'\n')
