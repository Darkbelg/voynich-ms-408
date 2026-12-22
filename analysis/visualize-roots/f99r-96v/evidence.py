"""Build the offline comparison from ordinary colour scans and the test results."""
import csv, hashlib, subprocess
from pathlib import Path
import os
os.chdir(Path(__file__).resolve().parent)
def read(file):
    with open(file) as handle:
        return list(csv.DictReader(handle, delimiter='\t'))

symbols={r['code']:r['symbol'] for r in read('../../parallel/groups.tsv')}
symbols['?']='?'
sources={int(r['order']):r for r in read('../sources.tsv')}
marks={}
for n in (174,175):
    for r in read(f'book-{n}.tsv'):
        for i,g in zip(r['ink'].split(),r['seq'].split(),strict=True):
            marks[int(i)]=g
for r in read('near.tsv')+read('vessel.tsv'):
    if r['scan'] in ('62','86','101'):
        for j,g in enumerate(r['seq'].split()):
            marks[int(r['ink'])+j]=g
figures=[]
Path('figures').mkdir(exist_ok=True)
verified=set()
def crop(key,n,box):
    orig=Path('..') / sources[n]['file']
    if n not in verified:
        assert hashlib.sha256(orig.read_bytes()).hexdigest()==sources[n]['sha256']
        verified.add(n)
    path='figures/'+key+'.png'
    subprocess.run(['vips','crop',str(orig),path,*map(str,box)],check=True)
    figures.append([path,n,str(orig),*box])
    return path

def book(n,i):
    return f'../../parallel/index.html#{n}/0/{i}'

# Place each printed sign under its main body, ignoring overhanging loops and tails.
def panel(key,title,n,ink,box,centres,colours,note):
    x,y,w,h=box
    path=crop(key,n,box)
    line=''
    codes=[]
    for j,(cx,c) in enumerate(zip(centres,colours,strict=True)):
        g=marks[ink+j]
        codes.append(g)
        line+=f'<a class="{c}" style="left:{100*(cx-x)/w:.2f}%" href="{book(n,ink+j)}" title="Ink {ink+j} · {g}" aria-label="{g}, ink {ink+j}"><b>{symbols[g]}</b>{g}</a>'
    return f'''<figure>
    <figcaption>{title}</figcaption>
    <a class="pic" href="{book(n,ink)}"><img src="{path}" width="{w}" height="{h}" alt="{title} · {' '.join(codes)}"></a>
    <div class="signs">{line}</div>
    <p>{note}</p><a class="id" href="{book(n,ink)}">Ink {ink}–{str(ink+len(centres)-1)[-3:]} ↗</a></figure>'''

def context(key,title,n,box):
    name=crop(key,n,box)
    return f'<details><summary>{title}</summary><a href="{name}"><img src="{name}" loading="lazy" alt="{title}"></a></details>'

caption=panel('caption','f99r · Above the bend of #94',175,175134001,
   (600,2446,287,156),[660,698,724,746,783,809,849],'ooogggn',
   'Both high hooks end in small cups. The pale join in the middle makes G57 uncertain. The long tail of G75 sweeps back below the line.')
opening=panel('opener','f99r · Start of the paragraph below',175,175013001,
   (327,2972,304,166),[394,435,468,507,535,561,587],'ooornnn',
   'The same three groups seem to open the paragraph. The ring may be open at the top. Next come two tall shafts, G3, where the caption has a hook, G63.')
rows=[
    panel('line11','f96v · Line 11',174,174011001,(529,1134,178,94),[584,622,655],'ggg',
          'At the left edge, with a clear space after the last hook. This is the best separated example.'),
    panel('line12','f96v · Line 12',174,174012003,(601,1209,178,94),[647,684,717],'ggg',
          'The preceding ring is close. These three finish a longer sequence in the book.'),
    panel('line13','f96v · Line 13',174,174013004,(639,1282,178,94),[687,721,758],'ggg',
          'A gap of about 18 pixels follows the descending curl on the left. A division here is possible.')]
controls=[
    panel('other69','f99r · Drawing #69',175,175103001,(664,130,198,103),
          [706,730,759,786,814],'nnggg','The same three codes end the inscription by the dark red root.'),
    panel('other82','f99r · Drawing #82',175,175118001,(931,1089,198,103),
          [985,1012,1034,1057,1080],'nnggg','Again the same ending, beside a different drawing.')]
near=[
    panel('f43v','f43v · One group differs',86,86015032,(2208,1159,276,150),
          [2249,2278,2308,2351,2385,2420,2446],'ooornnn',
          'At position four a pinched waist connects two lobes, G64. The caption has a high open hook, G63. A break is possible before this group.'),
    panel('f31v','f31v · One group missing',62,62007043,(2385,784,276,150),
          [2431,2460,2491,2549,2579,2615],'nnnggn',
          'The loop with a diagonal tail, G54, is missing after the ring. A gap of at least 28 pixels separates the hook from the low arch.')]
jar=panel('vessel','f99r · Inside the red vessel',175,175133001,(267,2640,244,146),
          [313,337,363,386,413,440,465],'rbbbbbr',
          'The book leaves the first curl unreadable and assigns G75 to the last. Red paint obscures both. A shorter G57 remains possible at either end.')
other=panel('f51r','f51r · Line 13, before the stem',101,101013022,(1426,1405,260,156),
          [1474,1509,1535,1559,1587,1617,1646],'rbbbbbr',
          'The long descents are clearer here. About 37–40 pixels of space precede the group, with only 2–9 pixels between the bodies inside it.')
check=panel('jar2','f96v · Line 2',174,174002006,(727,427,222,132),[770,813,853,878,910],'nnnnr',
            'If the vessel begins with G75, the first four groups agree here. The next is a hook, G63, where the vessel has a loop and diagonal, G54.')
local=panel('extra','f99r · Above another root',175,175122001,(1922,1107,228,136),[1979,2005,2029,2051,2076,2106],'nnnnnn',
            'A similar sequence on the same scan stops at G64. There is no final G75 before the next plant outline.')

source_links=''.join(f'''<li>f{sources[n]['yale_label']} · <a href="../{sources[n]['file']}">Local TIFF</a> · <a href="{sources[n]['yale_original_url']}">Yale {sources[n]['image_id']}</a></li>''' for n in (175,174,86,62,101))
html=f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Does the caption recur? · f99r and f96v · Visualize Roots</title>
<link rel="stylesheet" href="study.css"></head><body>
<header><nav><a href="../index.html#top/94/leaf">← Visualize Roots</a><a href="#lines">Last three lines</a><a href="#controls">Other roots</a><a href="#vessel">Red vessel</a><a href="#test">Method</a></nav></header>
<main>
<div class="kicker">Drawing 94 &ensp; / &ensp; f99r and f96v</div>
<h1>Does the caption recur on f96v?</h1>
<p class="lead"><strong>No complete match.</strong> The <a href="../index.html#94/H134/features/leaf">leaves</a> and <a href="../index.html#94/H134/features/head">hanging clusters</a> make this a plausible pair. The writing gives us no reliable name for it.</p>
<p>The short line above the bend is the likeliest caption. Its opening in gold recurs just below the drawing. Its middle in green reappears on f96v. Select a sign to see the ink in the visual book.</p>
<div class="grid">{caption}{opening}</div>
{context('placement','See the vessel, caption, root bend and paragraph together',175,(180,2305,877,889))}
<section id="lines"><h2>Three groups on three consecutive lines</h2>
<p>Look at the foot of the <strong>last hook</strong> in each group. On f96v it projects at an angle. Above the root both hooks have cupped feet. The visual book currently calls both forms G63. Whether that difference affects the reading is open.</p>
<div class="grid three">{''.join(rows)}</div>
{context('lines','See the three lines in their original positions',174,(485,1040,736,433))}
<p>Of 126 scans with large plants, only f96v repeats this particular trio on three consecutive main lines. We noticed that pattern after looking at the page. On 121 scans, <em>some</em> trio recurs inside runs on three consecutive lines.</p>
</section>
<section id="controls"><h2>Does the trio identify this plant?</h2>
<p>It occurs within a single run on <strong>30 of 126</strong> large-plant scans and in <strong>11 of 67</strong> readable single inscriptions beside small drawings. Two of those are on f99r itself.</p>
<div class="grid">{''.join(controls)}</div>
<p>The opening in gold, G3 G87 G54, appears on 98 of the 126 scans, though never on f96v. It also begins <a href="../../parallel/index.html#175/0/175007001">line 7 on f99r</a>, well above the plant.</p>
</section>
<section><h2>Two closer readings elsewhere</h2>
<p>On f96v, no four consecutive groups from the caption agree, even if we ignore every space within each stretch of writing. On 37 scans at least four agree. These two examples come within one change of the whole caption. Both cross a possible division.</p>
<div class="grid">{''.join(near)}</div>
<p>The <a href="../index.html#94/H087/features/head">right plant on f43v</a> ranked second for the hanging clusters. Two plants share that page, and the writing sits above them. We cannot assign that line to the plant on the right.</p>
</section>
<section id="vessel"><div class="kicker">Separate inscription</div><h2>The red vessel points to a different passage</h2>
<p>The inscription inside the vessel and the one above the root bend are physically separate. Neither recurs in full on f96v. On <strong>f51r</strong> the book gives all six groups following the unreadable first curl. If both painted ends are G75, the full sequence would agree.</p>
<div class="grid">{jar}{other}</div>
{context('f51r-context','See the writing beside the stem on f51r',101,(1090,1240,920,461))}
<p>The five groups in blue occur on 11 large-plant scans when spaces are ignored. Only f51r has them in the middle of a seven-group run. Its crossed root looks like <a href="../index.html#80/H102/features/root">drawing #80</a> farther up f99r. The vessel is down by #94. The inscription beside #80 does not recur on f51r either.</p>
<details><summary>Compare two shorter resemblances</summary><div class="grid">{check}{local}</div></details>
<p>Changing only the last curl to G57 gives two other matches, on f56r and f87v. Both cross divisions in the book. With G57 first, neither ending produces a match.</p>
<p>We found f51r by searching the writing. It was never a prediction for the vessel. I would keep this as a possible repeated inscription, with the contents unknown.</p></section>
<section id="test"><h2>What would count as a match?</h2>
<p>We tested whether the caption appears unchanged in the text around the large drawing. We looked for the same sequence within each line, then allowed a changed, extra or missing group. We also tried uncertain ink and a split middle arch. None recovered the caption on f96v.</p>
<p>None of the six readable, single seven-group captions in the small-drawing sample recur in full on any of the 126 scans. This test gives little reason to reject the plant pairing. The caption could identify a part, a preparation or something else.</p>
<p><a href="README.md">Study notes</a> · <a href="pages.tsv">126 scans</a> · <a href="alternatives.tsv">Alternative readings</a> · <a href="captions.tsv">67 inscriptions</a> · <a href="vessel.tsv">Vessel search</a> · <a href="figures.tsv">Crop coordinates</a> · <a href="../sources.tsv">Sources and checksums</a></p>
<details><summary>Ordinary colour photographs · Yale University Library, Beinecke MS 408</summary><ul>{source_links}</ul></details>
</section></main>
<footer><nav><a href="../index.html#94/H134/writing/leaf">← Return to the pair</a><a href="#">Back to top ↑</a></nav></footer>
</body></html>"""
Path('index.html').write_text(html)
with open('figures.tsv','w') as stream:
    writer=csv.writer(stream,delimiter='\t',lineterminator='\n')
    writer.writerow(['file','scan','original','left','top','width','height'])
    writer.writerows(figures)

