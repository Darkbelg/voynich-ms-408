"""Rebuild Old Czech samples from the archived Vienna transcription (stdlib)."""
from pathlib import Path
from zipfile import ZipFile
from hashlib import sha256
import csv

BASE = Path(__file__).resolve().parent
ORIG = BASE/'originals'
VERSION = 'fc8df6e047191eb9f2fe367cf2849dda3a46cf5e'
BOOKS = [(24,27,'Genesis'),(215,219,'Joshua'),(502,504,'Judith'),(567,570,'Psalms'),
         (841,844,'Ezekiel'),(1044,1048,'Luke'),(1149,1151,'Hebrews'),(1206,1208,'Revelation')]
HEADERS = {24,25,26,27,502,503,504,567,841,842,843,844,1044,1045,1046,1047,1048,1149,1150,1206,1207,1208}
SIGNATURES = {(1045,96):'ddiiii',(1047,97):'dd v'}


def save(name, rows):
    with (BASE/name).open('w', encoding='utf8', newline='') as fp:
        csv.writer(fp, delimiter='\t', lineterminator='\n').writerows(rows)


def sources():
    files = [
        ('Bible_prazska_1488.zip','Zenodo 14524858 v1.0','https://zenodo.org/api/records/14524858/files/Bible_prazska_1488-20241219T111644Z-001.zip/content'),
        ('zenodo14524858.json','Zenodo 14524858 v1.0','https://zenodo.org/api/records/14524858'),
        ('2024.zip',VERSION,'https://codeload.github.com/HTR-School-Vienna/2024--medieval-czech/zip/'+VERSION),
        ('2024.json',VERSION,'https://api.github.com/repos/HTR-School-Vienna/2024--medieval-czech/commits/main'),
        ('2025.json','8154da180839d4e849cd59ffc386acff434ed024','https://api.github.com/repos/HTR-School-Vienna/2025--medieval-czech/commits/main'),
        ('zenodo10589561.json','Zenodo 10589561','https://zenodo.org/api/records/10589561'),
    ]
    rows = [['path','credit','version','url','retrieved_utc','sha256']]
    for name,version,url in files:
        credit = 'Vienna HTR Winter School'
        if name in ('Bible_prazska_1488.zip','zenodo14524858.json','2024.zip','2024.json'):
            credit += ' 2024, Anna Michalcová et al.'
        rows.append(['originals/'+name,credit,version,url,'2026-12-23',sha256((ORIG/name).read_bytes()).hexdigest()])
    if (BASE/'sources.tsv').exists():
        assert list(csv.reader((BASE/'sources.tsv').read_text(encoding='utf8').splitlines(), delimiter='\t')) == rows
    else:
        save('sources.tsv',rows)


def main():
    sources()
    printed, joined = [], []
    locations = [['book','file','first_output_line','last_output_line','omitted_header','omitted_signature']]
    count = 0
    with ZipFile(ORIG/'Bible_prazska_1488.zip') as archive:
        members = {int(n[-8:-4]):n for n in archive.namelist() if '/txt/' in n}
        assert sorted(members) == [i for lo,hi,_ in BOOKS for i in range(lo,hi+1)]
        for lo,hi,book in BOOKS:
            pending = None
            if printed:
                printed.append([])
                joined.append([])
            for page in range(lo,hi+1):
                name = members[page]
                source = archive.read(name).decode('utf8').splitlines()
                start = len(printed)+1
                header = signature = ''
                for no, line in enumerate(source,1):
                    if no==1 and page in HEADERS:
                        header = line
                        continue
                    if (page,no) in SIGNATURES:
                        assert line==SIGNATURES[page,no]
                        signature = line
                        continue
                    words = [w for w in line.split() if any(c.isalnum() for c in w)]
                    printed.append(words)
                    current = words.copy()
                    if pending is not None and current:
                        joined[pending][-1] = joined[pending][-1][:-1] + current.pop(0)
                        count += 1
                        if not joined[pending][-1].endswith('¬'):
                            pending = None
                    if current and current[-1].endswith('¬'):
                        assert pending is None
                        pending = len(joined)
                    joined.append(current)
                locations.append([book,name,start,len(printed),header,signature])
    save('pages.tsv',locations)
    works = [['id','language','work','genre','layer','source']]
    for layer,lines in [('printed',printed),('joined',joined)]:
        key = 'czech_prague1488_'+layer
        path = 'data/'+key+'.txt'
        (BASE/path).write_text(''.join(' '.join(row)+'\n' for row in lines),encoding='utf8')
        works.append([key,'Old Czech','Prague Bible, 1488 (ÖNB Ink 13.C.5)','biblical selections',layer,path])
        print(key, len(lines), sum(map(len,lines)))
    assert sum(map(len,printed))-sum(map(len,joined)) == count
    print(count,'joins')
    save('works.tsv', works)


if __name__ == '__main__':
    main()
