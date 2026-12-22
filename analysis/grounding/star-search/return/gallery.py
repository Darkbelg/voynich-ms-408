"""Publish paired crops, using the live book for the signs and local Yale originals."""
from pathlib import Path
from html import escape
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from corpus import *
sources={int(r['order']):r for r in read('../sources.tsv')}
blocks=[]
def panel(photo,caption,ids,focus=0):
    ws=list(map(int,ids.split()))
    n=index[ws[0]]['n']
    assert all(index[w]['n']==n for w in ws)
    src=sources[n]
    strokes=[m for w in ws for m in marks[w] if not focus or int(m[2])==focus]
    first,last=strokes[0][2],strokes[-1][2]
    link=first if first==last else first+'–'+last
    chars=sequence(strokes) if focus else sig(ws)
    labels=' '.join(s[4] or s[3] for s in strokes) if focus else '  ·  '.join(codes(index[w]['k']) for w in ws)
    coord=' | '.join(index[w]['box'] for w in ws) if not focus else ' | '.join(' '.join(s[7:11])for s in strokes)
    source='../..'+'/'+src['file']
    assert (root/'return'/source).is_file()
    assert (root/'return'/(photo+'.jpg')).is_file()
    return f"""<figure><h3>{escape(caption)}</h3>
<a href="{photo}.jpg" title="Open larger photograph"><img src="{photo}.jpg" alt="{escape(caption)}. Ink {link}"></a>
<figcaption><div class="signs">{chars}</div><div class="codes">{labels}</div>
<a href="../../../parallel/index.html#{n}/0/{first}">Ink {link}</a>
<details><summary>Location and originals</summary>Pixels from top left · {coord}<br>
<a href="{source}">Local TIFF</a> · <a href="{src['yale_original_url']}">Yale {src['image_id']}</a></details></figcaption></figure>"""
def pair(tag,heading,lead,left,right):
    blocks.append(f'<section id="{tag}"><h2>{heading}</h2><p>{lead}</p><div class="pair">'+panel(*left)+panel(*right)+'</div></section>')

pair('threegroups','The same three groups in a different order',
     'Read the central row in each image. The first group on Taurus moves to the end of the f112r passage. The middle and last groups on Taurus stay together. The first and last groups on Taurus differ by the two-lobed ★ before the tail. Two independent readers found the same outlines.',
     ('taurus','f72r1 · outer arc, A B C','13003805 13003901 13003902'),('six','f112r · line 6, B C A','19700601 19700602 19700603'))
pair('leaf','A third order depends on two extra signs',
     'On f108r the first two groups each start with a triangular head and a long drop ◇. Only by setting these aside do we get C A B. The triangles are visible in the ink. Turn the leaf to see a counterexample. On f108v the first two groups both contain ★, giving C C B.',
     ('recto','f108r · line 42, ◇C ◇A B','19304203 19304204 19304205'),('verso','f108v · line 8, C C B','19400805 19400806 19400807'))
pair('six','The clearest recurrence · line 6',
     'Look at the middle row on f112r. The first group has a small double loop ★ after the low cups. The next group starts with a ring and two tall strokes. Both readers saw the same shapes. The gap between the groups on Taurus is less certain.',
     ('bull','f72r1 · Taurus, outer band','13003901 13003902'),('line','f112r · second star, line 6','19700601 19700602'))
pair('reverse','The same two groups change places',
     'The ring and tall strokes come first here. The other group follows, with its double loop. The signs inside each group keep their order. The gap is clearer on f108v than on the plant page.',
     ('plant','f43v · plant, line 14','8601403 8601404'),('final','f108v · line 8','19400806 19400807'))
pair('thirteen','A second possible recurrence · line 13',
     'The middle space is clear in both photographs. The space before the first ring is doubtful in both. A crease runs through ✦ on Taurus. The first low stroke after the tall pair on f112r might be a slant ▼ or a cup ●.',
     ('rim3','f72r1 · Taurus, upper left','13004505 13004506'),('line13','f112r · third star, line 13','19701305 19701306'))
pair('ending','Why the third match disappeared',
     'Follow the bottom stroke. On Taurus the foot projects past the point where the faint upper curve approaches it. On f112r the bowl rises at its far edge and curls back to a free tip. The visual book now shows G9a at 197003028. The raw record still says G63.',
     ('hook1x','f72r1 · projecting foot, likely G63','13004003',130040018),('hook2x','f112r · open return, G9a','19700306',197003028))
pair('three','Where those endings occur · line 3',
     'Compare the end of the first group on Taurus with the end of the second on f112r. The other group is the same. Both readers also questioned whether ✦▼▼ on f112r should be split as ●▼▼▼. That division remains open.',
     ('rim2','f72r1 · Taurus, right arc','13004003 13004004'),('line3','f112r · first star, line 3','19700305 19700306'))
pair('aries','Where the search began',
     'The painted star separates two groups on f68v2. In the Aries outer ring they follow each other, with a doubtful space after the second. This remains the only full consecutive match elsewhere under the current indexing.',
     ('spoke','f68v2 · either side of the star','12404001 12404101'),('band','f70v1 · Aries, outer band','12800603 12800604'))
pair('cup','Is the small mark a cup?',
     'The single symbol below each crop identifies the short mark directly before the tall pair. On f68v2 it has a little foot but no clear opening. The book keeps ● provisionally. A slant or no independent mark would remove the full match.',
     ('dotx','f68v2 · uncertain wedge','12404101',124041002),('cupx','f70v1 · open cup','12800604',128006013))
pair('crab','A division hid a near match on Cancer',
     'Following the same arc across the index boundary between 13014603 and 13014701 recovers the first ten indexed signs of the Aries sequence. The last is a hook ◈ instead of an upright loop with a fine tail □. The arc is faint. The second group from Aries also occurs on the other Aries wheel.',
     ('crab','f72r3 · Cancer, outer band','13014603 13014701'),('paler','f71r · Aries, middle band','12901502'))
pair('jars','The second group also appears beside roots and jars',
     'Two consecutive lines have the five-part outline in the middle of these crops. Their proximity makes them one local example for interpreting the writing. Neither has the full preceding group from the star.',
     ('jarone','f89v1 · line 6','16400607'),('jartwo','f89v1 · line 7','16400708'))
def edge(tag,heading,sequence,lead,rows):
    cards=''.join(panel(*t) for t in rows)
    blocks.append(f'<section class="edge" id="{tag}"><h2>{heading}</h2><p>{lead} The index shares this stretch inside the longer passages shown below.</p><div class="signs">{sequence}</div>{cards}</section>')
edge('otherbull','The other Taurus wheel and f107v','■✦▼▼▷ ▲■✦▼▼▷ ▲■◆',
     'The match begins inside the first group and stops inside the third. Compare the two upper curves that rise from the ends of scoops. The inner band on f71v bends around the bull.',
     [('v71','f71v · inner band','13003401 13003402 13003501'),('v107','f107v · line 32','19203205 19203206 19203207')])
pair('extra','Two cups in one guide',
     'After the two feet under the bar on the left of f71v, there are two more cups before the tall pair. The old index counted only one. Compare f105r, which has a single extra cup. This removes a match that required swapping the two groups.',
     ('cupsx','f71v · count the free cups','13003401',130034002),('r105','f105r · line 22','18702210 18702211'))
pair('side','Why f113v dropped out',
     'The old G13 guide supplied a bowl automatically after both pairs of slants. In the first group a hook rises off the upper side of a projecting foot. The second return rises at the far rim. Its upper stroke is faint. <a href="v113.jpg">See both in context</a>.',
     ('sidex','f113v · first ending','20000205',200002019),('bowlx','f113v · next ending','20000206',200002022))
edge('archer','Sagittarius and two bathing pages','✚ ▲■●★✚ ◉●★✚ ◇▲■●',
     'The shared part begins at the tail of the group on the left and ends before the last group finishes. Look for the raised curl over the two feet ◉ and one additional cup ●.',
     [('v73','f73v · outer band','13400102 13400103 13400104 13400201'),('v78','f78v · line 7','14200702 14200703 14200704 14200705'),('v84','f84v · line 12','15401202 15401203 15401204 15401205')])
header="""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>From the Aries ring to f112r · MS 408</title>
<link rel="stylesheet" href="../../../font/forms.css">
<style>
*{box-sizing:border-box}body{margin:0 auto;padding:20px clamp(14px,4vw,48px) 48px;max-width:1160px;background:#faf9f5;color:#242b28;font:16px/1.53 "MS 408 Forms",system-ui,sans-serif}
h1,h2{font-family:Georgia,serif;font-weight:500;line-height:1.16;margin:.45em 0}h1{font-size:clamp(30px,5vw,47px)}h2{font-size:clamp(24px,3vw,31px)}
a,summary{color:#11584f;text-underline-offset:3px}a:hover{color:#853711}nav{display:flex;flex-wrap:wrap;gap:7px 18px;font-size:15px}
p{max-width:86ch;margin:9px 0 16px}section{border-top:1px solid #d6d3c7;margin-top:24px;padding-top:10px}
.pair{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px}figure{margin:0;min-width:0}img{width:100%;display:block}
h3{font-size:16px;margin:0 0 6px}figcaption{text-align:center;padding:7px 0 2px;font-size:14px}
.signs{font-family:"MS 408 Forms","DejaVu Sans",sans-serif;font-size:clamp(27px,3vw,34px);color:#144f49;word-spacing:.55em;line-height:1.35}
.codes{font-size:13px;font-variant-numeric:tabular-nums;margin:1px 0 4px;white-space:pre-wrap}details{margin-top:5px;color:#625c53;font-size:13px}summary{cursor:pointer}
.edge figure{max-width:740px;margin:17px auto}.edge>.signs{text-align:center}.edge .signs{font-size:clamp(22px,3vw,30px)}
@media(max-width:720px){.pair{grid-template-columns:1fr}nav{font-size:14px}}
</style><body>
<nav><a href="../index.html#V40/12800603">← Star search</a><a href="../../../parallel/index.html#197/0/197003028">Visual book</a><a href="README.md">Research notes</a><a href="margin.jpg">First three stars on f112r</a></nav>
<h1>From the Aries ring to f112r</h1>
<p>Three groups on the Taurus rim also occur together on f112r. Their order changes. The letters A, B and C below simply track the three shapes. Each photograph includes the surrounding writing. Select an ink number to open the book.</p>
<nav><a href="#leaf">Both sides of f108</a><a href="#six">Line 6</a><a href="#reverse">Reversed groups</a><a href="#thirteen">Line 13</a><a href="#ending">Corrected ending</a><a href="#aries">Aries and the star</a><a href="#crab">Cancer</a><a href="#jars">Roots and jars</a><a href="#otherbull">Other Taurus</a><a href="#archer">Sagittarius</a></nav>"""
footer="""<section><h2>How strong is the link?</h2><p>Of 2,652 wheel and panel comparisons, only Taurus and f112r share two pairs of at least eleven indexed signs in the same order. Requiring a firm middle space leaves one. Requiring firm outer spaces as well leaves zero.</p>
<p>In 10,000 trials shuffling whole groups within each ring, {band} gave two or more same-order matches somewhere. Preserving group length and first sign gave {initial}. This makes the match useful for checking the transcription and weak evidence for a shared subject.</p>
<p>The three groups total 16 signs. Letting their order change, they were the only match of this length or longer across the wheels and other pages. In {any_triple} of 10,000 shuffles at least one match this long appeared somewhere. The result depends on how spaces and groups are counted.</p>
<nav><a href="ring-links.tsv">Pairs</a><a href="triples.tsv">Triples</a><a href="continuous.tsv">Continuous matches</a><a href="ranks.tsv">Spacing tests</a><a href="shuffle.tsv">Shuffle trials</a><a href="../photographs.md">Yale photographs</a><a href="README.md">Reader notes and methods</a></nav></section></body></html>"""
counts={r['pool']:format(int(r['at_least']),',') for r in read('return/shuffle.tsv') if r['measure']=='maximum_same_order'}
any_triple=format(int(next(read('return/triple-shuffle.tsv'))['any_trial_match']),',')
footer=footer.format(**counts,any_triple=any_triple)
(root/'return/index.html').write_text(header+'\n'.join(blocks)+footer)
