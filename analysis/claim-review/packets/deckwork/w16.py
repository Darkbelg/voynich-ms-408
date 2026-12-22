import sys; sys.path.insert(0,'tools')
from check_gq import COLS
R='''R016 y n y y y whole fork 0 line none basal none plain base ring? sessile undiv on? oval smooth mid x basal 7 tube? x teeth? rib none none face brown/green/red/pale-green | mandrake came to mind | root shaped as human body with face, arms, legs; red pleated flowers fused in one block of about three; left edge cut off
R047 y y y n? y? whole tap? 3 line? none unb none plain stem alt sessile undiv x oval smooth none same axil 21 ball x none round? none none none brown/green/x/dark-red | - | rows of white dots along stems; white highlight strokes on blades; two left stems damaged; also three or four balls at each stem top
R078 y y y y n? whole many? 1 plain none upper alt plain both opp? stalk r8 x oval coarse none smaller ends 3 ball x none none none none none green/green/red+green/x | burnet or pimpinella came to mind | heads pink covered with green rings; some blades scalloped on upper edge only and curved down; blades sit near-opposite
R109 y y y n n whole tap 1 plain none unb none plain stem opp mixed undiv x oval smooth side same x x x x x x none none none brown/dark-green/x/x | - | three long-stalked blades form the top, end of axis; some blades overlap the stem; lower blades sessile
R140 y y y y? n? whole tuft? 2 plain none unb none plain both alt stalk undiv x arrow smooth none smaller spike 21 dots x none none none none none orange-brown/green/red/x | sorrel (Rumex) came to mind; no readable word names it | several small pointed lobes at blade base; flowering tops partly covered by writing; root lower end cut by patch
R171 y y y y n whole tap 1 plain none unb none plain both opp sessile undiv x oval scallop side smaller spike 21 petals 5 none none none none none brown/grey-green/yellow/x | mullein (Verbascum) came to mind | dense column of scale-like buds with seven open flowers; rosette at base, pairs on stem
R202 y n y n n whole many? 0 plain none basal none x base ring? sessile undiv? end narrow coarse mid x x x x x x x none dots none olive-brown/green/x/x | - | three blades from one point, only middle blade has yellow dots; four thick root arms with thorn-like projections
R233 n y y n n above x 2? x none upper? alt? plain both? alt mixed two x oval smooth none differ x x x x x x none none vessel? x/green/x/x | houseleek came to mind | plant stands on roof of a tiled house; large round body on stalks and two broad curved blades at base; one stem with three-blade groups
R295 n y y n? y? above x 1 x none lower opp plain stem opp stalk undiv x heart coarse side smaller ends 7 dots? x none bunch none none none x/blue-green/x/green | ivy came to mind | terminal bodies are domed umbels of small round balls on rays; stem cut off below, no root
R326 y y y y n whole horiz 1 plain none fork ring? plain stem opp sessile? undiv x oval smooth? par differ? axil 20 tube x teeth? none none none none brown/green/pink/x | - | lower blades toothed, upper nearly smooth; long threads with dotted tips project from flowers; small shoots on lower stem
R357 y y y y n whole many 1 plain none upper alt plain both alt stalk f3? x narrow smooth mid same ends 20 brush? x none none none band? none grey-brown/green+pink/pink/x | - | green leaves have one long blade and two coiled narrow side parts; some simple blades wholly pink; flowers are small beaded pink spikes
R388 y y y y y? whole many? 3 line plantlet basal none plain both unclear sessile undiv x oval smooth none differ ends 20 petals 6 collar? crown? none none none red/green/red/green | houseleek (Sempervivum) came to mind | dense bowl-shaped rosette; three red stalks with small round blades and green balls with red toothed tips along sides
R419 y y y n y whole many? 1 plain? none unb none hair stem alt stalk undiv x heart smooth mid smaller cluster 7 ball x none round none none none black/green/x/black | ivy came to mind | stem arches over so the tip and its five black balls hang down; blades half dark, half light
R450 y n y n n whole fork 0 plain none basal none x base unclear sessile? cut? x oval coarse mid x x x x x x x none none none orange/grey-green/x/x | mandrake or carrot came to mind | swollen body narrowing to three pointed limbs; leaves crowded, cut into toothed lobes
'''
out=['\t'.join(COLS)]
for l in R.strip().split('\n'):
    a,n,t=[s.strip() for s in l.split(' | ')]
    f=a.split()+[n,t]; assert len(f)==len(COLS),(f[0],len(f),len(COLS)); assert len(t.split())<=25,(f[0],len(t.split()))
    out.append('\t'.join(f))
open('readers/deck/b-16.tsv','w').write('\n'.join(out)+'\n')
