import sys; sys.path.insert(0,'tools')
from check_gq import COLS
R='''
R241 y y y y y|whole|tap|3|plain|none|lower?|irr|plain|both|mixed?|mixed?|lob?|x|round|scallop|rad|smaller|ends|20|cup?|x|none|pod|none|none|none|brown/green/purple/green+red|Geranium (cranesbill); a late antique Dioscorides manuscript|Paired bodies on bent stalks end in long red needles; stems pass over middle of stem leaves; root swollen above, branching below.
R242 y y y y n?|whole|lumps|3|scales?|none|basal|none|plain|base|unclear|sessile|undiv|x|narrow|smooth|par?|x|spike|21|ball|x|none|none|none|none|none|brown/green/yellow/x|asphodel|Two tufts of brown fibres between root and leaves; many spindle swellings with thread tails; yellow bodies above, small green ones below.
R243 y y y y? n?|whole|many|1|plain|none|unb|none|plain|stem|opp|stalk|cut?|x|oval|smooth|none|same|one|1|ball?|x|none|none|none|one|none|brown/green/yellow/x|-|Three-part leaves touch tip to tip in vertical chains; each part has one pale hole; top body looks like a scaled yellow leaf.
R244 n y y y n|above|x|2|x|none|basal|none|plain|base|unclear|stalk|undiv|x|oval|smooth|par|x|basal|3|ball?|x|none|none|none|none|none|x/green/green+brown/x|plantain (Plantago)|Two bristly pointed ears on bare stalks; three leaves joined at a small flat base; no root drawn.
R245 y y y y n|whole|lumps|1|plain|none|unb|none|plain|stem|opp?|sessile|undiv|x|oval?|smooth|mid|smaller|spike|7|lip|x|none|none|none|none|none|yellow-brown/green/red-brown/x|orchid (Orchis)|Two rounded swellings with a third narrow one between and spreading roots above; flowers have a long tail; pale spot is damage.
R246 y y y y? n?|whole|fork?|1|plain|none|unb|none|plain|stem|opp|sessile|lob?|x|oval?|coarse|side?|same|one|1|ball?|x|none|none|none|band|none|red-brown/blue+green/red-brown/x|thistle|Terminal body is bristly all round, with its middle lost; upper leaf halves blue, lower halves faded or lost.
R247 y y y n n|whole|tap|1|plain|none|unb?|none?|plain|stem|mixed?|stalk|two?|x|narrow|coarse|mid|differ|x|x|x|x|x|none|none|none|none|brown/green/x/x|hemp (Cannabis)|Lower leaves have about five to nine blades from one point; upper ones have blades in two rows ending in three.
R248 y y y n? y?|whole|many?|1|plain|none|lower|opp|plain|stem|alt?|stalk|undiv|x|oval|coarse|side|same|ends|20|dots?|x|none|bunch?|none|none|none|yellow-brown/green/x/green|mulberry|Oblong bodies covered with beads in groups of two or three, 13 in all on five stems; one cut empty stalk.
R249 y y y y n|whole|lumps|1|plain|none|upper|alt?|plain|both|unclear|sessile?|fine|x|thread?|smooth?|mid|smaller|ends|3|brush|x|none|none|none|none|none|grey-brown/green/yellow/x|dropwort (Filipendula)|Five club-shaped swellings, each on its own thin neck with thread tail; heads are green threads tipped with yellow dots.
R250 y y y y y|whole|many|3?|plain|none|lower|alt|plain|stem|alt|stalk|f5|x|oval|smooth|mid|smaller|spike?|20|lip|x|teeth?|pod|none|none|none|brown/green/pink/green|lupin|Two pods on own stalks from the base; about 13 curled flowers in three places; largest leaf has six blades.
R251 y y y h h|whole|fork?|3|scales?|none|unb|none|joint?|stem|opp?|sessile|r8?|x|thread?|smooth|mid|same|h|h|h|h|h|h|none|band|none|red-brown/green+blue/h/h|palm or fern|Stems red with white dashes and a green edge; arching feather-like leaves, one half blue, one green; stem tops lost.
R252 y y y n n|whole|many|1|plain|none|unb|none|joint?|top?|ring?|sessile|undiv|end?|narrow|smooth|none|x|x|x|x|x|x|none|none|dots|none|red-brown/green+blue/x/x|palm or banana tree|Thick trunk with pale slanting cross lines; about 14 leaves from its top, each with a row of dark dashes and blue edge.
R253 y y y y n|whole|fork|1|cut?|none|upper|opp?|plain|both|alt?|mixed|undiv|x|oval|fine|side|smaller|ends|3|brush?|x|tiles|none|none|none|none|brown/green/yellow/x|elecampane (Inula)|Pink buds on the root crown; the two side heads are unopened, scaly and green, between leaf-like parts.
R254 y y y y y?|whole|tap?|1|plain|none|lower|opp?|plain|stem|opp?|sessile|undiv|x|oval|smooth|mid|same?|ends|20|cup?|x|none|none|none|none|none|red/green/purple?/green|alkanet; the Vienna Dioscorides|Root bends sideways with fine red rootlets and long tail; stem ends in a bristly leaf tuft; side bodies are round with toothed top.
R255 y y y y n|whole|tap?|1|plain|none|upper?|alt|plain|stem|alt|stalk|f3?|x|oval|smooth|side|smaller?|ends|3|petals|5?|collar|none|none|none|none|brown/green/red/x|peony (Paeonia)|Thick curved root lies horizontally and narrows suddenly to a long thin tail; some blades notched or partly joined; one broken stalk.
'''
rows=[]
for l in R.strip().split('\n'):
    p=l.split('|'); r=p[0].split()+p[1:]
    assert len(r)==len(COLS),(r[0],len(r),len(COLS)); assert len(r[-1].split())<=25,(r[0],len(r[-1].split()))
    rows.append(r)
open('readers/deck/a-17.tsv','w').write('\n'.join('\t'.join(r) for r in [COLS]+rows)+'\n')
for r in rows: print(r[0],dict(zip(COLS[6:],r[6:-2])))
