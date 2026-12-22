"""Oriented reading windows at original pixel scale from ordinary Yale full colour scans."""
from common import *
from PIL import Image
import hashlib,math
def main():
    pp=pages()
    by_id={m.ink:(i,l) for lines in pp.values() for l in lines for i,m in enumerate(l)}
    book={r['code']:r['symbol'] for r in rows(ROOT/'analysis/parallel/groups.tsv') if r['symbol']}
    raw=json.loads((ROOT/'analysis/parallel/book.js').read_text().strip().removeprefix('const book=').rstrip(';'))
    book.update({k:v.get('symbol') or book[k[:-1]] for k,v in raw['variants'].items()})
    sources={int(r['order']):r for r in rows(HERE.parent/'readings-g7/sources.tsv')}
    rotation={int(r['word']):int(r['rotation'] or 0) for r in rows(VIS/'words.tsv') }
    wheel={int(r['run']):r['folio'] for r in rows(HERE.parent/'grounding/centres/rings.tsv')}
    configs=[('Arc',130207001,8),('Paragraph',121081001,13),('Comparison',121100005,5),
      ('Vervain I',7020024,5),('Vervain II',43014027,7),('Open drawing',45004024,5),('Borage',46001021,7),('Dragon arum',55001014,5),
      ('First line end',191016044,5),('Next entry',191018042,5),('Earlier row',191014044,3),
      ('Cancer outside',130163001,8),('Archer',134047001,3),
      ('Starred copy',193035031,6),('Earlier entry',193032051,4),
      ('Water lily',6001023,3),('Yarrow and daisy',160012008,3),('Maidenhair panel',178014079,3),
      ('First leaf',7002006,3),('Second leaf',43006016,3),('Houseleek',93004011,3)]
    configs.extend([('Upper single',115004016,9),('Lower double',115028012,14),
      ('Taurus once or twice',130024013,9),('Gemini once',130120006,7),
      ('Upper entry row',191021019,7),('Lower entry row',191022016,9),
      ('Taurus I',130045022,3),('Taurus II',130061001,7),('Gemini I',130089007,4),
      ('Gemini II',130116005,3),('Virgo III',131154001,3),('Libra I',132010007,3),
      ('Mercury plant',49006005,4),('Lily first row',6001014,3),('Vervain high',43002019,3),
      ('Vervain low',43020017,3),('Two copies',178016016,6)])
    configs.extend([('First gap',161102001,4),('Second gap',161103001,5),('Tuber',182104001,5),
      ('Outer row',121114001,14),('Middle row',121115001,11),('Opposite row',121090001,12),
      ('Plantain end',50005027,5),('Mercury paragraph',121094001,7),('Moon outer',121102001,12),
      ('Moon middle',121103001,8),('Tenth paragraph',121110001,7),('Tenth inside',121113001,6),
      ('Second vervain',43020013,7),('Five leaf panel',178017023,6),('Five leaf label',179101001,7)])
    # Keep the twelve lines on the centre side of the faces distinct from the seven outer ones.
    changes={r['ink']:r['proposed'] for r in rows(HERE/'nineteen/changes.tsv')}
    for r in rows(HERE/'nineteen/inscriptions.tsv'):
        if not r['place'].startswith('face') or r['sector']=='8':continue
        inks=r['ink'].split()
        configs.append(('Inner '+r['sector'],int(inks[0]),len(inks)))
    configs.extend([('First line A',16001007,8),('First line B',23001019,8),('Lower eight',172010003,8),
      ('Upper five',172003001,5),('Comfrey five',102003001,5),('Comfrey six',102003015,6),
      ('Comfrey first',102001007,7),('Elecampane end',61010033,6),('Earlier hook',12003006,8),
      ('Other hook',100007013,6),('Virgo label',131114001,6),('Gemini label',130128001,6),
      ('Leo label',131038001,6),('Pisces label',127047001,6),('Wormwood early',172004020,6),
      ('Wormwood late',172007042,6),('Vervain third',43003001,8),('Vervain last',7024017,6),
      ('Vervain lower',7017026,5),('Peony first',168005021,3),('Peony second',168009010,3)])
    configs.extend([('Three groups',196042016,13),('Fern line one',178012005,5),('Fern line two',178013051,6),
      ('Four cups',180006032,5),('Last line',172013009,3),('Two and one',196042021,12),
      ('Two repeats',196042029,13),('One and two',196017006,10),('Reversed',196018018,10),
      ('Herb label',181119001,7),('Three blades',177115001,6),('At the pool',149113001,6),
      ('The first pair',191034031,6),('On the reverse',192032016,6),('Reverse order',189046031,12),
      ('Looped pair',155014026,8),('In the baths',143032004,15),('Cypress',178113001,8),
      ('Ivy row',23006018,10),('Later pair',115030021,8),('Tree ivy panel',179007003,4),
      ('Two free points',200022001,6),('None and one',199009021,8),
      ('One on each side',183010023,11),('Loop then point',100010001,6)])
    configs.extend([('First bull',130026001,6),('Second bull',130045010,7),
      ('Fish arc',127028001,6),('Crab arc',130208001,6),('Scales arc',132030001,6),
      ('Fish next',127028007,6),('Star above',199006011,7),('Two flowers',96005001,7)])
    configs.extend([["Capsules",88012005,13],
        ["Crowned plants",178017032,12],
        ["Black bryony",34013006,13],
        ["Houseleek control",93007012,12],
        ["Opening at left",88012001,4],
        ["Repeat at right",88012018,6],
        ["Large poppy I",13005009,4],
        ["Large poppy II",164024039,4],
        ["Altered order",202016029,11],
        ["Below the fold",178017044,12],
        ["Beside the small plant",53012003,17],
        ["Above the double",178011004,17],
        ["Crossing and one",53012013,7],
        ["Crossing by the jar",178011014,7],
        ["Nettle passage",177003040,10],
        ["Nettle label",177103001,5],
        ["Wild ginger label",178103001,5],
        ["Second ring",178011037,8],
        ["Top spiral",175119001,4],
        ["Second spiral",175128001,4],
        ["Side by side",178006010,9],
        ["Higher on f100v",178004001,5],
        ["Crossed on f6r",13007011,4],
        ["Inside a run",86003009,7],
        ["Two plants",86011036,4],
        ["Two parts",58018001,4],
        ["Line over the label",175004027,6],
        ["Caption by the fan",175121001,6],
        ["First line below",175005010,4],
        ["Alternative by the root",175129001,6],
        ["Three cups",46002018,6],
        ["Three cups at left",111002001,6],
        ["Second copy",111010013,6],
        ["After the double",112003005,14],
        ["One oval",46011014,5],
        ["Pale oval",111015005,5],
        ["Review the split",111015010,6],
        ["Clearer ending",111013012,3],
        ["Looped",111002024,4],
        ["Free left",111008013,4],
        ["Blunt left",111009008,4],
        ["Diagonal on tip",111011011,4]])
    configs.extend([["Beside the lid",161107001,6],
        ["Below the next tier",161011027,6],
        ["Before the two forms",164012011,10],
        ["Second form",164012021,7],
        ["Before the blue flowers",108009018,6],
        ["On the following row",108010012,13],
        ["First crossing",108009004,5],
        ["Shorter crossing",108011003,4],
        ["Under the scalloped blade",162316001,6],
        ["The spiny head",163112001,6],
        ["Orange fibres",175112001,5],
        ["Knotted brush",175113001,6],
        ["Bent fork",176024001,4],
        ["Under the large blade",161106001,5],
        ["Next to the narrow stem",178109001,5],
        ["Beside the fringed blade",180108001,4],
        ["Right of the root",160113001,5],
        ["End of the upper block",178015070,8],
        ["One slant beside the root",160014005,6],
        ["Below the paragraph break",178016032,6],
        ["Upper two slants",178016005,9],
        ["Double pair of slants",178016016,11],
        ["Daisy line",160014007,8],
        ["Below the blue cups",178013074,11],
        ["Early inscription",163001001,11],
        ["Pale second line",163002001,7],
        ["Striped root row four",175016029,3],
        ["Striped root row five",175017001,8],
        ["In the houseleek text",93011009,2],
        ["Wormwood passage",172003009,2],
        ["Pale root label",163105001,4],
        ["Three rounded stocks",163104001,6],
        ["Next label",163106001,6],
        ["First seven",163001003,7],
        ["Star opening",196015001,10],
        ["Under the star opening",196016001,12],
        ["A different start",162045006,9],
        ["Before the next star",196017001,15],
        ["Across the bath row",145032009,16],
        ["Another crossing below",145033013,11],
        ["Daisy opening",160013001,5],
        ["Book of roots",164009027,8],
        ["The parallel on f99v",176030026,10],
        ["Beside the star on f114r",201025042,11],
        ["Upper daisy group",160108004,7],
        ["Before the high hooks",178015066,7],
        ["The tall flourish",178016027,7],
        ["Between the Virgo figures",131129001,12],
        ["Across the bull",130073004,9],
        ["An earlier pair",140030013,15],
        ["Inside the bathing text",150004001,15],
        ["A bar without a hook",143043005,12],
        ["A third pair",146008016,20],
        ["Last pages",203043005,11]])
    configs.extend([
        ("Under the inner arch",150112001,6),
        ("Under the outer arch",150111001,6),
        ("The two together",150001013,14),
        ("At the striped arch",150104001,6),
        ("Between the first two mouths",139003001,5),
        ("Before the red strokes",139005001,4),
        ("Both below the tube",139011015,14),
        ("Above the red end",150102001,5),
        ("By the fork",150108001,4),
        ("Together on the fourth row",150004025,20),
        ("Without the points",141011018,9),
        ("Two open cups on f75v",136064001,12),
        ("Two open cups on f84r",153025001,12),
        ("First of four",140005023,9),
        ("Second of four",140006018,9),
        ("A raised mark in the third",140007025,9),
        ("Fourth of four",140008037,9),
        ("Bare then marked",150006015,18),
        ("An arch beside the crossing",139044010,13),
        ("The other sheet",144005009,13),
        ("Three tips below",150101001,7),
        ("A band by the ram",129012001,7),
        ("Right on the wheel",156096011,7),
        ("Left on the wheel",156097021,7),
        ("Across the rim",140107001,7),
        ("Above the hand",140008001,7),
        ("Sixth row",120006005,5),
        ("Seventh row",120007007,5),
        ("Eighth row",120008008,5),
        ("Ninth row",120009005,5),
        ("After the possible root",120008013,12),
        ("Under the green star",162310001,5),
        ("By the pale bulb",162309001,4),
        ("By the sweeping root",162311001,5),
        ("At the red star",186017031,11),
        ("Another ring or an open cup",186017042,12),
        ("Roots on f99r",175007004,5),
        ("Roots on f99v",176032020,5),
        ("Roots on f102r2",180038021,5),
        ("Above the first alternation",150005043,6),
        ("Fourth term",150007020,5),
        ("Uncertain descent",150007039,6),
        ("Sixth term",150009032,5),
        ("Last in the alternation",150012001,6),
        ("One curl beside the tube",136018002,4),
        ("Bare bar beside the tube",136019004,4),
        ("A descent from the line above",136020006,4),
        ("Another raised curl",136021003,4),
    ])
    configs.extend([
        ("Above the channel",149008012,6),
        ("Above at the right",149008031,9),
        ("Below the channel",149010007,6),
        ("Below at the right",149010032,9),
        ("After a two-cup group",149012019,6),
        ("Open or closed",149013005,5),
        ("Six positions on row fourteen",149014010,6),
        ("Inside the cross tube",149101001,9),
        ("Alongside the falling lines",149102001,5),
        ("Left under the blue arch",151101001,6),
        ("Right under the blue arch",151102001,4),
        ("By the dotted spray",151106001,8),
        ("At the opposite spray",151107001,7),
        ("Before the two figures",151023006,21),
        ("Immediately below the pair",151024011,9),
        ("At the inlet",154102001,7),
        ("Beside the pool below",154107001,8),
        ("A three-position ending on f57v",114001001,6),
        ("At a fork on f99v",176008001,4),
        ("Beside lobes on f102v2",181113001,5),
        ("Near the end of the line",139044026,4),
        ("Another two slants",155028017,12),
    ])
    for r in rows(HERE/'nineteen/ending-sites.tsv'):
        if r['mode']=='index' and r['folio']:
            ink=r['ink'].split()
            configs.append((r['planet']+' · '+r['sign'],int(ink[0]),len(ink)))
    for s,indices in spots.items():
        for p,n in zip(order,indices):
            l=next(l for l in pp[s] if l[0].line==n)
            configs.append((p+str(s),l[0].ink,len(l)))
    meta={};register=[];current=0;used=set()
    (D/'plates').mkdir(exist_ok=True)
    for k,i,n in sorted(configs,key=lambda t:t[1]):
        start,l=by_id[i]
        u=l[start:start+n]
        assert len(u)==n
        s=u[0].scan;r=sources[s]
        original=HERE.parent/'readings-g7'/r['file']
        if s!=current:
            assert hashlib.file_digest(original.open('rb'),'sha256').hexdigest()==r['sha256']
            image=Image.open(original)
            current=s
        x,y,a,b=map(int,boxes(u).split())
        cx,cy=int((x+a)/2),int((y+b)/2)
        angle=rotation.get(u[0].word,0)
        if i==130207001:angle=-21
        if i==131129001:angle=170
        if i==130073004:angle=0
        if i in (130024013,130120006,130061001):angle={130024013:-90,130120006:180,130061001:130}[i]
        angle={121090001:47,121114001:-126,121115001:-126,121102001:143,121103001:143}.get(i,angle)
        if angle>180:angle-=360
        width=max(250,int(math.hypot(a-x,b-y))+76)
        height=260 if i==178016027 else 166 if width<=350 else 190
        radius=max(400,width//2+2)
        rect=[cx-radius,cy-radius,cx+radius,cy+radius]
        view=image.crop(rect).convert('RGB')
        if angle:view=view.rotate(angle,Image.Resampling.BICUBIC)
        detail=view.crop((radius-width//2,radius-height//2,radius+width//2,radius+height//2))
        filename=f'{i}-{u[-1].ink}.png' if k=='Double pair of slants' else f'{i}.png'
        dest=D/'plates'/filename
        assert dest not in used and k not in meta,(k,dest)
        used.add(dest)
        detail.save(dest)
        entries=[dict(id=m.ink,code=m.strict,codes=stretch([m]),cut=m.after,trial=m.trial,box=m.box) for m in u]
        for entry in entries:
            key=str(entry['id'])
            if key in changes:entry['revision']=changes[key]
            if key+'+' in changes:entry['add']=changes[key+'+']
        photo=dict(name=k,**location(u),angle=angle,source=str(original.resolve().relative_to(ROOT)),
              site=r['yale_original_url'],folio={121:'67r2',130:'71v' if i<130045000 else '72r1' if i<130089000 else '72r2' if i<130143000 else '72r3',
                                              131:('72v3' if i==131038001 else '72v2'),132:'72v1',127:'70v2',172:'95v1',168:'93v',
                                              155:'85r1',162:'89r2',163:'89v2',164:'89v1' if i in (164009027,164012011,164012021) else '90r1',178:'100v' if i in (178113001,178103001,178004001,178006010,178109001) else '101r',179:'101v',180:'101v',181:'102v2',182:'102v1'}.get(s,r['yale_label']),
              plate=str(dest.relative_to(D)),reading_square=string(map(str,rect)),width=detail.width,height=detail.height,
              institution=r['institution'],retrieved=r['retrieved'],version=r['image_id'],sha256=r['sha256'],
              crop_hash=hashlib.sha256(dest.read_bytes()).hexdigest())
        if i in (180033015,180038021):photo['folio']='102r2'
        if s==156:photo['folio']='85–86 foldout'
        if u[0].word in wheel:photo['folio']=wheel[u[0].word]
        register.append(photo)
        meta[k]=dict(photo,items=entries)
    save(D/'photos.tsv',register)
    (D/'photos.js').write_text('const shots='+json.dumps(meta,ensure_ascii=False)+'\nconst glyphs='+json.dumps(book,ensure_ascii=False)+'\n')
if __name__=='__main__':main()
