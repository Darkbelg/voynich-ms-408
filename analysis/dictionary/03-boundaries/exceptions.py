"""Secondary probes after visual review of all untracked development views."""
from extract import *
from spans import observations

# Only these manually located horizontal probes have a defensible comparison band.
# z0,z1 are view columns. Trim the frame, paint boundary or white padding.
bands={'s030-001':(40,95,42,82),'s130-039':(33,130,38,53),
       's163-022':(20,225,62,93),'s180-022':(3,185,86,107),'s180-025':(15,176,57,86)}
notes={
 's003-011':'Very faint upright and diffuse curved shading near centre. No clear flanks.',
 's004-002':'Tiny dark angles on green. Cannot distinguish drawing or separated traces.',
 's023-005':'Very low contrast horizontal bands and greenish shading. No reliable facing edges.',
 's023-006':'Same box as s023-005. Retain the alternative display record only.',
 's030-001':'Pale curved and straighter near-vertical traces. Possible transfer, do not count as independent.',
 's060-003':'Mottled short diagonal and dark patch. No resolved adjacent course.',
 's064-006':'Narrow streak with faint crossing. Neighbour unclear.',
 's107-006':'Arcing stain or outline with dark fleck toward lower right. No repeated run resolved.',
 's130-039':'Small dark bends seen through a hole. Probe interior only to avoid white padding. Underlying exposure uncertain.',
 's131-050':'A long thin curving outline and partial features on the crop edge. Nearby rows in the TIFF cannot be assigned to this cutout.',
 's163-005':'Thin vertical traces beside the end of a horizontal outline and green fill. No defensible separate row.',
 's163-022':'Low curls, high returning arc and tall pale traces beside the plant outline. Transfer or drawing still possible.',
 's180-022':'Dark low turns on red paint and a detached-looking arch near upper right. Vessel borders excluded from probe.',
 's180-025':'Two tall dark areas, faint middle and right curve on dark red paint. Central marks depend strongly on contrast.',
 's182-015':'Faint upright and diagonal shading, no reliable interval.',
 's204-006':'Isolated dark specks and a short slash on a much longer strip. Alignment does not identify a row.'}


def probes():
    seen=set()
    for r in observations():
        if r['lines']: continue
        k=r['parent_ids'][0]
        seen.add(k)
        out={f:r[f] for f in ('scan','image_id','panel','parent_ids','box','source','view','ccw')}
        out.update(id='review-'+k,note=notes[k],probes=[])
        if k in bands:
            a,b,t,z=bands[k]
            out['view_box']=[a,t,b,z]
            with Image.open(r['view']) as original:
                gray=original.convert('L')
            diff=np.asarray(gray.filter(ImageFilter.BoxBlur(12)),dtype=np.int16)-np.asarray(gray.filter(ImageFilter.BoxBlur(2)))
            for minimum in (7,9,11):
                spans=[[a+x,a+y] for x,y in intervals((diff[t:z,a:b]>=minimum).sum(axis=0)>=3) if y-x>=2]
                gaps=[q[0]-p[1] for p,q in zip(spans,spans[1:])]
                assert all(a<=x<y<=b for x,y in spans) and all(g>0 for g in gaps)
                out['probes'].append(dict(minimum=minimum,spans=spans,gaps=gaps))
        yield out
    assert seen==notes.keys()


if __name__=='__main__':
    with Path('development/exceptions.jsonl').open('w') as stream:
        for record in probes():
            stream.write(json.dumps(record,separators=(',',':'))+'\n')
