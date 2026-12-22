"""Generate offline links, check authorized inputs against the six version-one lists."""
from sites import *
released=Path('../coordination/development-v1.sha256')
assert sha(released.read_bytes())=='226794b902cd8ea03370f24aa2d45ea15ead70fec81f6eb904f0ac0b3ccfedd0'
def pairs(path):
    for line in path.read_text().splitlines():
        h,f=line.split(maxsplit=1)
        yield h,f.strip()
inputs=[str(released),'../coordination/development-v1.md','../10-checks/protocol.md','../10-checks/READY.md','../../../index.csv']
teams=['coverage.csv report.md changes.csv intervals.csv lines.csv assignment.csv','coverage.csv report.md sources.csv assignment.csv gap-strips.csv','coverage.csv assignment.csv gaps.md exposure.md','coverage.csv gaps.md folds.md tiles-coverage.csv','coverage.csv gaps.csv bands.csv','coverage.csv gaps.csv handoff.md lines.csv sources.csv assignment.csv']
for i,(digest,name) in enumerate(pairs(released)):
    path=Path('..')/name
    assert sha(path.read_bytes())==digest
    inputs.append(str(path))
    if i<6:
        allowed={n:h for h,n in pairs(path)}
        for part in teams[i].split():
            p=path.parent/part
            assert sha(p.read_bytes())==allowed[part],p
            inputs.append(str(p))
lines=['# Offline sources · 2026-12-17','','[Yale University Library, Beinecke MS 408](https://collections.library.yale.edu/catalog/2002046), original TIFFs as indexed. Local access and checksum verification 2026-12-17. The index supplies no original retrieval date or revision. No new download. [Image register](sources.csv) gives full hashes, panels and exact coverage rectangles. [Coordinates](map.csv) join by scan.','','| Scan | Panel | TIFF | Original |','|---|---|---|---|']
for r in rows('sources.csv'):
    f=r['file']
    assert Path(f).is_file()
    lines.append(f"| {r['scan']} | {r['panel']} | [Offline]({f}) | [Yale]({r['url']}) |")
lines+=['','## Local release','', 'Project reading teams 01–06 and coordination, development v1, 2026-12-17. Internal files have no public URL. [Input hashes](inputs.sha256) include the six frozen file lists. Checked the release and the specific entries used for geometry or method checks. No recursive inspection of unused evidence. The index is metadata, filtered by split before opening any indexed file.','']
for s in inputs:lines.append(f'- [{s}]({s})')
Path('sources.md').write_text('\n'.join(lines)+'\n')
with open('inputs.sha256','w') as stream:
    for s in inputs:print(sha(Path(s).read_bytes()),' '+s,file=stream)
    for r in rows('sources.csv'):print(r['sha256'],' '+r['file'],file=stream)
