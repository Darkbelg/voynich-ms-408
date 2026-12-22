"""Publish paired Yale photographs, the tests and the limits of each claim."""
from corpus import *
import gzip
def check():
    stats=read('results/repeat-summary.tsv')
    roll={}
    for unit in ('run','row'):
        for ed in ('pre','guided','live','strict','collapsed'):
            w=[d for d in stats if d['unit']==unit and d['edition']==ed]
            assert len(w)==7
            roll[unit,ed]=sum(int(d['independent']) for d in w)
    changes=Counter()
    with gzip.open('results/repeats.tsv.gz','rt') as f:
        for d in csv.DictReader(f,delimiter='\t'):
            a=int(d['pre_leaves'])>1;b=int(d['live_leaves'])>1
            if a or b:changes[d['unit'],a,b]+=1
            if d['signs']=='◆●▲★✚' and d['unit']=='row':
                assert [int(d[k]) for k in ('live_hits','live_leaves','strict_hits','strict_leaves')]==[109,37,104,36]
    out=[]
    for unit in ('run','row'):
        both=changes[unit,True,True]
        gain=changes[unit,False,True];loss=changes[unit,True,False]
        assert both+gain==roll[unit,'live'] and both+loss==roll[unit,'pre']
        out.append(dict(unit=unit,kept=both,new=gain,lost=loss,**{ed:roll[unit,ed] for ed in ('pre','guided','live','strict','collapsed')}))
    save('results/recurrence.tsv',out)
    return out

def long_pair():
    records={d['label']:d for d in read('results/extended-clips.tsv')}
    by={d['ink']+'.'+str(d['part']):d for d in source('live')}
    cards=[]
    for letter,heading,prefix,gap in [('B','f88v–89r · line 7','162007028',26),('D','f113r · line 10','199010001',24)]:
        d=records[letter];n=d['scan'];base='../parallel/index.html?lines#'+n+'/0/'
        links=[]
        for j,k in enumerate([prefix]+d['ids'].split()):
            item=by[k+'.1']
            style=' class="before"' if j==0 else ' class="space"' if j==6 else ''
            links.append(f'<a{style} href="{base}{k}/1" title="Ink {k}">{item["sign"]}<small>{item["code"]}</small></a>')
        cards.append(f"""<article><div class="line"><h2>{heading}</h2><span>{gap} px after ✚</span></div>
        <a href="{d['file']}"><img class="long" src="{d['file']}" alt="{heading} with adjacent rows in Yale colour scan"></a>
        <div class="symbols">{''.join(links)}</div>
        <div class="links"><a href="{base}{d['ink']}/1">Ink {d['ink']}</a><a href="{d['source']}">Local TIFF</a><a href="{d['yale']}">Yale</a></div></article>""")
    return ''.join(cards)

def main():
    rows=check()
    pair=long_pair()
    small=Path('comparison/cards.html').read_text().split('<main class="grid">',1)[-1].split('</main>',1)[0]
    tests=read('results/g7-omit.tsv')
    assert all(float(d['difference_all'])>0 and int(d['wins'])>int(d['losses']) for d in tests if d['selection']=='omit')
    assert len(read('results/g7-root.tsv'))==38
    assert len(read('results/edits.tsv'))==527
    assert all(int(d['common'])==1 for d in read('results/twelve-context.tsv'))
    assert [r['max_after'] for r in read('results/twelve.tsv') if r['edition']=='live']==['5','5']
    ref={d['label']:d['signs'] for d in read('results/extended-clips.tsv')}
    for name in ('x','y'):
        answers=read('comparison/'+name+'.tsv')
        assert {d['label']:shown(d['reading'].split('+')) for d in answers}==ref
        assert all(d['gap_after']=='5' for d in answers if d['label'] in ('B','D'))
    recap=''.join('<tr><th>'+('Whole runs' if d['unit']=='run' else 'Within lines')+'</th>'+''.join(f'<td>{d[k]:,}</td>' for k in ('pre','live','new','lost','strict','collapsed'))+'</tr>' for d in rows)
    html=f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>A repeated passage across two leaves · MS 408</title>
<link rel="stylesheet" href="../blocks/style.css"><link rel="stylesheet" href="style.css">
<link rel="stylesheet" href="findings.css"></head>
<body><header><a href="../parallel/index.html#199">← Visual book</a><a href="index.html#revised">527 corrections</a><a href="#roots">Five signs near roots</a><a href="#meaning">Testing △</a><a href="#repeat">Repeat counts</a></header>
<main><h1>Twelve signs repeat across two leaves</h1>
<p class="lead">Read the middle line of each photograph. The sign in gold differs. The next twelve signs match, with a clear space after the fifth in both passages. Select any sign below to inspect the ink.</p>
<div class="pair" id="pair">{pair}</div>
<p class="call"><b>My reading is <span class="mark">◆ ● ▲ ★ ✚</span> followed by <span class="mark">◇ ▲ ■ ● ▲ ★ ✚</span>.</b> The gap gives us a place to try dividing the text. It could separate words, formula components or longer units. The evidence leaves that question open.</p>
<p>The upper stroke links two cups, followed by a free cup. After the space I see a descending stem with a small triangular head, then a ring and two shafts. The last cup touches a ring low down. The gap between guides is 26 pixels on the spread and 24 on f113r. Other internal gaps are at most 4 and 6 pixels respectively. The guides are bounding boxes. Stroke edges can differ.</p>
<p>On the spread the first five form a whole indexed run. On f113r the same five share a run with △. That makes a useful test of whether △ attaches to an existing unit. The preceding ◈ on the spread belongs to the preceding run. These two examples alone cannot establish that ◈ and △ alternate.</p>
<p><b>What could break the match?</b> The first ring on f113r has a weak top. A foot on the spread runs into a faint upstroke. Two fresh readers using the illustrated dictionary independently gave the displayed twelve signs and a gap after five in both cases. Both distinguished the three similar alternatives below. The photographs, crop boundaries and dictionary were shared. An open cup in place of that first ring would break the exact match.</p>
<div class="navline"><a href="comparison/x.tsv">First reading</a><a href="comparison/y.tsv">Second reading</a><a href="comparison/A.png">Alternative A · f111r</a><a href="comparison/C.png">C · f113r</a><a href="comparison/E.png">E · f107v</a><a href="results/extended-clips.tsv">Crops and sources</a></div>
<p>I followed the five signs into the next run after seeing the results. Among 4,165 mapped lines, ten places share the first nine signs and only these two have the full twelve. Of the 1,544 and 1,926 distinct readable twelve-sign strings on these two scans, this is the only one shared. It also appears twice in the older transcription and twice with disputed cups excluded. I selected these scans through the short match, so the count describes a lead we can investigate. It gives no probability of a shared meaning.</p>
<div class="navline"><a href="results/extended.tsv">All ten locations</a><a href="results/twelve.tsv">Exact gaps</a><a href="results/twelve-context.tsv">Other shared strings</a></div>
<section id="roots"><h2>Does the short group name a plant?</h2>
<p>The five signs occur between two painted roots on another part of the f88v–89r spread, well away from line 7. The same group starts two starred lines after △. But it occurs 109 times on 37 separate leaf groups in the mapped lines, including 38 times in the eligible lines of the star study. Six of those 38 follow △, six follow ■, and eleven follow ▷. These initials differ in frequency. A repeat alone cannot identify a plant, a particular root or even an ingredient.</p>
<p><b>Look at line 14.</b> Both readers saw a break between the two tops in <a href="index.html#site/19867">ink 199014025</a>. I now count three separate cups there. The neighbouring examples on lines <a href="index.html#site/19963">27</a> and <a href="index.html#site/19980">29</a> keep their shared bar and extra cup. Treating every ◆ as two cups would hide that difference.</p>
<div class="grid">{small}</div>
<div class="navline"><a href="results/comparisons.tsv">Photo coordinates</a><a href="results/g7-root.tsv">38 occurrences in eligible lines</a><a href="../readings-g7/index.html">Earlier ingredient tests</a></div></section>
<section id="meaning"><h2>What does △ predict?</h2>
<p><b>△ is a clue to position.</b> An entry opening is much more likely to begin with △ than a continuing line is. This holds in the aggregate when any one leaf is removed, although on f105 alone the direction reverses. A stronger competing explanation is that entry openings favour tall shapes generally. Looking only at △ and ■ weakens the contrast, especially in the earlier sample.</p>
<div class="scroll"><table><thead><tr><th>Where △ appears first</th><th>Earlier · 12 scans</th><th>Later · 9 scans</th></tr></thead><tbody>
<tr><th>Starred line</th><td>61 / 160</td><td>47 / 119</td></tr><tr><th>Other line</th><td>23 / 385</td><td>17 / 303</td></tr>
<tr><th>Starred, among △ or ■</th><td>61 / 100</td><td>47 / 66</td></tr><tr><th>Other, among △ or ■</th><td>23 / 43</td><td>17 / 35</td></tr>
</tbody></table></div>
<p>Keeping the next four readable signs identical, 23 different continuations favour △ at a star and ■ inside a line versus 8 favouring the reverse. On later pages the split is 14 to 4. Excluding disputed cups gives 22 to 8 and 13 to 4. On the later pages, 24 of 46 such △ openings have their continuation after ■ somewhere on a different leaf. Common continuations and the initial preference for △ can produce this asymmetry even when the two signs mean different things. I would keep both shapes distinct.</p>
<p><b>“Take” followed by an ingredient.</b> I used 87 different strings of 4–9 signs from 91 complete isolated runs near pharmaceutical drawings. The test asks whether the next signs copy any of those strings. A row scores once even if two labels match. These are possible names, with no established translation. Both page sets have been studied before.</p>
<div class="scroll"><table><thead><tr><th>Starred lines with an exact copy</th><th>Earlier</th><th>Later</th></tr></thead><tbody>
<tr><th>Immediately after △</th><td>3 / 61</td><td>1 / 47</td></tr>
<tr><th>After any other initial</th><td>0 / 99</td><td>2 / 72</td></tr>
<tr><th>After ■ alone</th><td>0 / 39</td><td>1 / 19</td></tr>
<tr><th>One place later after △</th><td>1 / 61</td><td>2 / 47</td></tr></tbody></table></div>
<p>The initial advantage disappears in the later sample. Dropping disputed cups leaves 77 candidate strings and the same hit counts. Treating ◆ and ● ● as equivalent gives 2 / 47 on the later pages, both on one leaf, tied with the shifted comparison. Among unstarred lines, 1 / 23 earlier △ starts and 0 / 17 later starts match. An inflected or omitted ingredient might evade the test. The results give me no basis for translating △ as “Take”.</p>
<p><b>“Item” or “another” once per entry.</b> Of 109 later intervals with eligible lines between consecutive stars, 44 start with △. In 31 of those it occurs again on the first line alone. Only 10 have just that initial △. Twenty intervals with no unresolved signs have no △ at all. The once-per-entry prediction fails.</p>
<p><b>“And”, “then” or an instruction boundary.</b> Inside lines, △ appears about four times as often per readable sign on starred rows as on other rows in both samples. A connector spread evenly through the passage would behave differently. A preceding gap of at least 25 pixels is more common before △ than ■ inside later starred rows (8 / 91 versus 11 / 571). Earlier rows give 2 / 146 versus 16 / 768, reversing the comparison. The 15-pixel threshold also reverses. There is no consistent gap signal for a new instruction.</p>
<div class="navline"><a href="design/tests.md">Predictions</a><a href="results/g7-labels.tsv">Label rates</a><a href="results/g7-matches.tsv">Every hit</a><a href="results/g7-intervals.tsv">Star intervals</a><a href="results/g7-interior.tsv">Inside lines</a><a href="results/g7-gaps.tsv">Gaps</a><a href="results/g7-tails.tsv">Continuations</a><a href="results/g7-matched-tails.tsv">Matched pairs</a><a href="results/g7-omit.tsv">Remove one leaf</a></div></section>
<section id="repeat"><h2>Which repeats survive correction?</h2>
<p>I counted distinct strings of 3–9 signs on at least two separate leaf groups. I counted whole indexed runs, then all windows inside a mapped line regardless of the run boundaries. Overlapping windows share evidence. The two rows measure different things and should be read separately.</p>
<div class="scroll"><table><thead><tr><th>Where counted</th><th>Before</th><th>Updated</th><th>Gained</th><th>Lost</th><th>Disputes excluded</th><th>◆ as ● ●</th></tr></thead><tbody>{recap}</tbody></table></div>
<p>For example, <span class="mark">■ ● ● ★ ✚</span> rises from 816 to 866 occurrences in mapped lines on the new reading. With disputed locations masked, 817 remain. Unreadable signs, tentative readings and features interrupt the search. No string crosses a line break. Whole runs do not assume that spaces identify words.</p>
<p>The illustrated dictionary gave usable readings for 106 of the first 148 uncertain cases, including 16 changes. One comparison case also changed. The wider review started from that edition and examined 32,869 indexed ◆ and ● in 21,739 stretches across 203 scans. Two readers supported the starting reading in 18,710 stretches. They agreed with reservations in 1,094 and differed in 766. Their 1,169 shared challenges led to 527 corrections after checking the ink, with 642 left open. The 2,841 question marks retain their earlier categories. This review cannot find all mislabelled or unindexed shapes.</p>
<div class="navline"><a href="../alternation/cups/index.html#pending">42 earlier open cases</a><a href="index.html#revised">Changed readings</a><a href="index.html#open">Open proposals</a><a href="index.html#different">Disagreements</a><a href="index.html#tentative">Reservations</a><a href="results/repeat-summary.tsv">By length</a><a href="results/repeats.tsv.gz">All repeat counts · gzip</a><a href="results/largest-changes.tsv">Largest changes</a><a href="results/change-locations.tsv">Their locations</a></div>
</section><section id="gaps"><h2>Which part predicts the space?</h2>
<p>After finding the twelve signs, I set the two leaf groups aside. Of the 74 other occurrences of <span class="mark">◆ ● ▲ ★ ✚</span> with a readable next sign, 68 leave at least 15 pixels and 52 leave at least 25. But <b>none of the 59 with seven readable following signs repeats the whole continuation.</b> The gap travels better than the rest of the passage.</p>
<p>The strongest counterexample to a special boundary after these five signs is the shorter ending <span class="mark">★ ✚</span>. The table uses the longest matching ending only, so the rows do not overlap. It requires five readable preceding signs including the ending and a readable next sign. It uses the same exclusion of the two leaf groups throughout.</p>
<div class="scroll"><table><thead><tr><th>Longest ending shared</th><th>At least 15 px</th><th>At least 25 px</th><th>Median gap</th></tr></thead><tbody>
<tr><th>Other final sign</th><td>11,523 / 108,295</td><td>7,445 / 108,295</td><td>−1 px</td></tr>
<tr><th>✚</th><td>5,041 / 6,878</td><td>3,629 / 6,878</td><td>26 px</td></tr>
<tr><th>★ ✚</th><td>3,781 / 4,487</td><td>2,611 / 4,487</td><td>27 px</td></tr>
<tr><th>▲ ★ ✚</th><td>272 / 324</td><td>210 / 324</td><td>29 px</td></tr>
<tr><th>● ▲ ★ ✚</th><td>270 / 290</td><td>216 / 290</td><td>32 px</td></tr>
<tr><th>◆ ● ▲ ★ ✚</th><td>68 / 74</td><td>52 / 74</td><td>31 px</td></tr></tbody></table></div>
<p class="call"><b>Use ✚ G75 as a candidate for locating breaks.</b> The shorter endings already predict space. On the very same lines, other groups ending ★ ✚ have a median gap of 32 pixels versus 30 for the five signs. Guide overlap gives a negative value. The index may already reflect what its maker thought was a space, and the long descending stroke could require room. The next check should measure spacing directly in the photographs without the existing run divisions.</p>
<div class="navline"><a href="results/suffix.tsv">All endings and thresholds</a><a href="results/boundaries.tsv">After △, ■ and others</a><a href="results/boundary-sites.tsv">Locations and gaps</a></div></section>
<footer>Beinecke MS 408 · Ordinary Yale colour scans · <a href="design/sources.tsv">Local sources, Yale URLs and checksums</a> · <a href="README.md">Methods and scope</a></footer>
</main></body></html>"""
    Path('findings.html').write_text(html)
if __name__=='__main__':main()
