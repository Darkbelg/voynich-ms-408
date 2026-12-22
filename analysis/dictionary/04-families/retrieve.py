"""Directed visual comparisons for 04 v1. No reader notes or answers used."""
import argparse, csv, json, math
from pathlib import Path
import numpy as np
from PIL import Image
from build_index import HERE, GRID, COLS, table, rows, contrast, raw_view, sample


def unpack(line):
    r=dict(zip(COLS,line.split('\t')))
    return dict(id=r['id'],scan=int(r['scan']),image_id=r['image_id'],parent=r['parent'],
                scale=r['scale'],box=[int(r[k]) for k in ('x0','y0','x1','y1')],
                rect=[int(r[k]) for k in ('u0','v0','u1','v1')],
                angle=float(r['ccw']) if r['ccw'] else None, flags=r['flags'].split(',') if r['flags'] else [],
                block=r['block'],offset=int(r['offset']))


def normalize(m):
    return m / np.maximum(1e-8, np.sqrt(np.einsum('ij,ij->i',m,m)))[:,None]


def residual(delta):
    k=int(np.argmax(delta))
    if delta[k]<0.00001:
        return None
    return [k%GRID,k//GRID,round(float(delta[k]),5)]


class Index:
    def __init__(self, base):
        self.groups={int(r['scan']):r['group'] for r in table(HERE.parent/'coordination/split.csv')}
        self.data=(base/'catalogue.tsv').read_text().splitlines()
        assert self.data.pop(0).split('\t')==COLS
        self.ids={}
        self.padding={line.split('\t')[0] for line in (base/'padding.tsv').read_text().splitlines()}
        positions=[]
        shape=[]
        for i,line in enumerate(self.data):
            r=line.split('\t')
            assert i==int(r[-1]) and r[0] not in self.ids
            self.ids[r[0]]=i
            if not r[-2] and r[0] not in self.padding:
                positions.append(i)
                shape.append((int(r[11])-int(r[9]))/(int(r[12])-int(r[10])))
        self.pos=np.asarray(positions)
        self.ratio=np.log2(np.asarray(shape,dtype=np.float32))
        self.raw=np.fromfile(base/'grid.u8',dtype=np.uint8).reshape((len(self.data),GRID**2))
        self.matrix=normalize(self.raw[self.pos].astype(np.float32))

    def get(self,key):
        result=unpack(self.data[self.ids[key]])
        if key in self.padding:
            result['block']='white-margin'
        return result

    def rank(self,q,vec,ratio,k):
        vector=normalize(vec.reshape(1,-1).astype(np.float32))[0]
        if not vector.max():
            return dict(status='flat',hits=[],exclusions=[])
        cos=np.einsum('ij,j->i',self.matrix,vector)
        scores=np.round(cos-0.09*np.abs(self.ratio-math.log2(ratio)),6)
        if not np.isfinite(scores).all():
            raise ValueError('nonfinite score')
        # Include every tie at the shortlist edge. Widen if distinct groups run out.
        n=min(len(scores),max(64,k*4))
        while True:
            cutoff=scores[np.argpartition(-scores,n-1)[n-1]]
            ids=np.flatnonzero(scores>=cutoff)
            ids=sorted(ids,key=lambda i:(-float(scores[i]),self.data[self.pos[i]].split('\t',1)[0]))
            accepted={self.groups.get(q['scan'],q['scan']):q['id']}
            hits, exclusions=[],[]
            for i in ids:
                hit=unpack(self.data[self.pos[i]])
                group=self.groups[hit['scan']]
                if group in accepted:
                    exclusions.append(dict(id=hit['id'],against=accepted[group],reason='same-group'))
                    continue
                accepted[group]=hit['id']
                delta=vector-self.matrix[i]
                hit.update(score=round(float(scores[i]),6),cosine=round(float(cos[i]),6),
                           query_excess=residual(delta),hit_excess=residual(-delta))
                hits.append(hit)
                if len(hits)==k:
                    break
            if len(hits)==k or n==len(scores):
                return dict(status='ranked' if hits else 'no_eligible_hit',hits=hits,exclusions=exclusions)
            n=min(len(scores),2*n)

    def run(self,manifest,k):
        seen=set()
        for row in rows(manifest):
            key=row['id']
            if key in seen:
                raise ValueError('duplicate query ID '+key)
            seen.add(key)
            if 'source' not in row:
                q=self.get(key)
                u,v,U,V=q['rect']
                ratio=(U-u)/(V-v)
                angles=row.get('turns',[0])
                for turn in angles:
                    if turn not in (0,90,180,270):
                        raise ValueError('indexed turns must be quarter turns')
                    vec=np.rot90(self.raw[q['offset']].reshape(GRID,GRID),turn//90)
                    angle=(q['angle']+turn)%360 if q['angle'] is not None else None
                    yield dict(query_id=key,query_angle=angle,turn=turn,query=q,
                               **self.rank(q,vec,ratio if turn%180==0 else 1/ratio,k))
            else:
                scan=int(row['scan'])
                with Image.open(manifest.parent/row['source']) as im:
                    x,y,X,Y=row.get('box',[0,0,*im.size])
                    if not (all(type(v) is int for v in [x,y,X,Y]) and 0<=x<X<=im.width and 0<=y<Y<=im.height):
                        yield dict(query_id=key,query_angle=None,status='outside',hits=[],exclusions=[])
                        continue
                    angles=row.get('angles',[0])
                    for angle in angles:
                        if not math.isfinite(angle):
                            raise ValueError('invalid angle')
                        q=dict(id=key,scan=scan,source=row['source'],box=[x,y,X,Y],angle=angle)
                        patch=contrast(raw_view(im,q['box'],angle))
                        vec=np.frombuffer(sample(patch,[0,0,*patch.size]),dtype=np.uint8)
                        yield dict(query_id=key,query_angle=angle,query=q,
                                   **self.rank(q,vec,patch.width/patch.height,k))
            if not angles or len(set(angles))!=len(angles):
                raise ValueError('missing or duplicate query turns')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('manifest',type=Path)
    parser.add_argument('output',type=Path)
    parser.add_argument('--index',type=Path,default=HERE/'development')
    parser.add_argument('--k',type=int,default=5)
    args=parser.parse_args()
    if args.k<1:
        parser.error('k must be positive')
    index=Index(args.index)
    with args.output.open('x') as out:
        for record in index.run(args.manifest,args.k):
            print(json.dumps(record,separators=(',',':'),allow_nan=False),file=out)
