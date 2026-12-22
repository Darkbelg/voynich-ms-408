"""Extract four archived botanical lists. Keep the corpus line numbering."""
from hashlib import sha256
import json
from pathlib import Path
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
ITEMS = {12248:'botanical-2012',14162:'don-3',18404:'don-1',19078:'don-2'}


def letters(archive):
    with ZipFile(archive) as z, z.open('texts-00001-of-00003.jsonl') as stream:
        for i,line in enumerate(stream):
            if i in ITEMS:
                msg = json.loads(line)
                name = ITEMS[i]
                text = msg.pop('body')
                assert sha256(text.encode()).hexdigest()==msg['sha256']
                path = HERE/(name+'.txt')
                path.write_bytes(text.encode())
                yield path,msg,i
            if i==max(ITEMS):
                break

if __name__=='__main__':
    for file,msg,i in letters(HERE.parents[1]/'voynich-ninja/originals/voynich-library-texts-jsonl.zip'):
        print(file.name,i,msg['source_ref'])


def register(archive,sources,add,by_folio,fragments,date):
    import re
    for path,msg,row in letters(archive):
        who = msg['author'] if row==12248 else 'Don of Tallahassee'
        sources[path] = [who,msg['source_url'],date,
                         f"{msg['source_ref']}, Corpus Voynichianum shard 1 row {row}",msg['sha256']]
        lines = path.read_text().split('\n')
        if row!=12248:
            assert 'Don of Tallahassee' in lines
            for n,line in enumerate(lines,1):
                m = re.fullmatch(r'(\d+)\.\s+Folio (\d+[rv])( \(right hand plant\))? [-–] (.*)',line)
                if not m or (row==19078 and n>=101) or (row==14162 and n in (7,11)):
                    continue
                number,side,right,names = m.groups()
                folio = 'f'+side
                taxon,common = names.split(',',1)
                common = common.strip().split('.  ')[0].split('. Links:')[0].split('. This may')[0].split('. The worms')[0]
                note = 'Item '+number+'.'
                targets=by_folio[folio]
                if right:
                    note+=' Right-hand drawing.'
                    targets=['H087']
                if number=='15':
                    note+=' Possibly a variety or relative.'
                if number=='19':
                    note+=' Part 3 corrects f85v to f95v. Panel unresolved.'
                    targets=['H131','H132']
                if number=='20':
                    note+=' Part 3 adds redberry bryony.'
                if number=='29':
                    common,note2=common.split(', leaves')
                    note+=' Leaves '+note2.strip()+'.'
                if number=='30':
                    common,note2=common.split(', flower')
                    note+=' Flower '+note2.strip()+'.'
                add(f'don-{int(number):02}','Voynich mailing list',who,'2011',folio,targets,
                    common,taxon,note,path,n)
        else:
            # First plain-text rendering of the message. The second repeats it.
            starts = [n for n in range(16,93) if re.match(r'^\s*\d+\s*[rv][: ]',lines[n-1])]
            for n,end in zip(starts,starts[1:]+[94]):
                entry = ' '.join(' '.join(lines[n-1:end-1]).split())
                number,side,words = re.fullmatch(r'(\d+)\s*([rv]):? (.*)',entry).groups()
                folio = 'f'+number+side
                words = re.sub(r' (?:Nov|Apr|March|Mar |May|Dec|Feb|July).*20\d\d.*$','',words)
                targets = by_folio[folio] if folio!='f90r' else ['H121','H122']
                note = 'The contributor interprets these drawings as composites.'
                if len(targets)>1:
                    note += ' Individual drawing unresolved.'
                add(f'botanical-{n}','Voynich mailing list',who,'2012',folio,targets,
                    words,'',note,path,n)
            for n,end in ((100,101),(103,104),(106,108),(109,111)):
                words = ' '.join(' '.join(lines[n-1:end-1]).split())
                code = words.split(' ')[0]
                note = 'Reported as '+code+'. Panel and individual location unresolved.'
                if n==106:
                    note = 'Follows 101v-ii with a blank location. Association tentative.'
                add(f'botanical-{n}','Voynich mailing list',who,'2012','f101v',
                    [k for k,v in fragments.items() if v=='f101v'],words.split(' ',1)[1],'',note,path,n)
