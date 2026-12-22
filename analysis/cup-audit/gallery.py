"""Generate the searchable offline inspection desk for every tested span."""
from inventory import *
def main():
    rows=load()
    observed={r['site']:r for r in read('results/observations.tsv')} if Path('results/observations.tsv').exists() else {}
    src={r['order']:[r['yale_label'],r['file'],r['yale_original_url']] for r in read('design/sources.tsv')}
    layout=json.loads(Path('../parallel/lines/map.js').read_text().removeprefix('const lineMap=').rstrip(';\n'))
    lines={(s,str(w)):int(i) for s,p in layout.items() for i,words in p['rows'].items() for w in words}
    key={d['code']:d['symbol'] for d in read('../parallel/groups.tsv')}
    entries=[]
    decisions={r['site']:r for r in read('results/verdicts.tsv')}
    edits=read('../parallel/audit-cups.tsv')
    assert edits==read('results/edits.tsv')
    changed={x for e in edits for x in [e['ink'],e['also']] if x}
    assert len(edits)==sum(v['outcome']=='revised' for v in decisions.values())
    aliases={e['also']:e['ink'] for e in edits if e['also']}
    divisions={e['ink']:json.loads(e['parts']) for e in edits}
    codes={r['group']:r['code'] for r in read('../parallel/groups.tsv')}
    panels={}
    for path in Path('editor').glob('*.tsv'):
        for i,q in enumerate(read(path)):
            panels[q['site']]=[str(path.with_suffix(''))+'-'+str(1+i//30)+'.png',1+i%30]

    for d,r in zip(read('design/sites.tsv'),read('results/screen.tsv'),strict=True):
        site=d['site']
        assert site==r['site'] and int(site)==len(entries)+1
        n=d['scan']
        z=observed.get(site,{})
        notes=[[z[c+'_reading'],z[c+'_confidence'],z[c+'_observation']] if z.get(c+'_reading') else None for c in 'ab']
        a=int(d['pos']);b=a+len(d['ids'].split())
        cx,cy,w,h,ang=[float(d[k]) for k in ('cx','cy','w','h','angle')]
        u,v=math.cos(math.radians(ang)),math.sin(math.radians(ang))
        step=max(1,(w+66)/204,(h+54)/106)
        marks=[]
        for j in range(max(0,a-1),min(len(rows),b+1)):
            m=rows[j]
            if str(m['scan'])!=n:continue
            l,t,x,y=[m[k] for k in ('left','top','right','bottom')]
            dx,dy=(l+x)/2-cx,(t+y)/2-cy
            xx,yy=107+(dx*u+dy*v)/step,59+(-dx*v+dy*u)/step
            if (j<a or j>=b) and (not (11<xx<203 and 14<yy<104) or (j<a and xx>105) or (j>=b and xx<109)):continue
            width,height=math.hypot((x-l)*u,(y-t)*v)/step,math.hypot((x-l)*v,(y-t)*u)/step
            marks.append([m['ink'],m['part'],m['sign'],m['code']+('?' if m['tentative'] else ''),int(a<=j<b),*[round(q,1) for q in (xx,yy,width,height)]])
        assert sum(m[4] for m in marks)==b-a
        result=None
        if site in decisions:
            v=decisions[site]
            if v['outcome']=='revised':assert changed.intersection(d['ids'].split())
            now=[]
            if v['outcome']=='revised':
                for id in dict.fromkeys(aliases.get(m,m) for m in d['ids'].split()):
                    if id in divisions:
                        for part,bounds in enumerate(divisions[id],1):
                            code=codes[bounds[0]]
                            now.append([id,part,key[code],code])
                    else:
                        now.extend(m[:4] for m in marks if m[0]==id and m[4])
                if v['proposal']!='NONE':
                    assert '+'.join(m[3].rstrip('?') for m in now)==v['proposal'],(site,v,now)
            result=[v['outcome'],v['note'],*panels[site],now]
        entries.append([int(n),lines.get((n,d['run'])),marks,r['priority'],r['flags'],r['joint'],r['individual'],round(float(r['alternative_share']),3),round(cx),round(cy),ang,z.get('case',''),notes,result])
    assert len(entries)==21739
    js=lambda obj:json.dumps(obj,ensure_ascii=False,separators=(',',':'))
    Path('entries.js').write_text('const refs='+js(src)+'\nconst signNames='+js(key)+'\nconst survey=[\n'+',\n'.join(map(js,entries))+'\n]\n')
    print(len(observed),'locations with reader reports')
if __name__=='__main__':main()
