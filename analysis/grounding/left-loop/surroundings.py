"""Re-join the index after scoring. All distances are approximations from original boxes."""
from prepare import *
from statistics import median
def surroundings():
 data=read('merged.tsv')
 lines=defaultdict(list)
 whole=read(src)
 for r in whole:lines[r['scan'],r['segment']].append(r)
 table={r['run']:r for r in whole}
 stream=subprocess.check_output(['node',base/'display.cjs',*map(str,range(1,214))])
 assert hashlib.sha256(stream).hexdigest()==(src.parent/'projection.sha256').read_text().split()[0]
 boxes=defaultdict(list);byline=defaultdict(list)
 for m in csv.reader(stream.decode().splitlines(),delimiter='\t'):
  k=m[1]
  if k not in table:continue
  r=table[k];z=(m[2],m[5],*map(int,m[7:11]))
  boxes[k].append(z);byline[r['scan'],int(r['segment'])].append(z)
 heights=defaultdict(list)
 for r in data:
  l,t,a,b=map(int,r['box'].split())
  heights[r['scan']].append(b-t)
 for r in data:
  w=r['run'];x=r['scan'];seg=int(r['segment']);j=int(r['at'])
  mark=boxes[w][j]
  assert mark[0]==r['ink']
  rr=lines[x,r['segment']];i=rr.index(table[w])
  prev=''.join(a['signs'] if a['use']=='1' else '?' for a in rr[:i])+r['prefix']
  lefttwo=prev[-2:]
  r['continuous']='◇▲' if lefttwo=='◇▲' else '▲' if prev.endswith('▲') and lefttwo!='?▲' else 'other'
  r['nextfree']=(r['suffix'] or ''.join(a['signs'] if a['use']=='1' else '?' for a in rr[i+1:]) or '|')[0]
  r['first_on_line']=int(i==0)
  r['segment_bin']=seg//5
  r['x_quarter']=int(mark[2]*4/int(sources[x]['width']))
  side=byline[x,seg];idx=side.index(mark)
  height=median(heights[x]);above=byline[x,seg-1]
  r['prevgap']=r['ringwidth']=r['freeleft']=r['overhead']=''
  r['interference']=r['ring_bin']=r['space_bin']='-'
  if r['angle']=='0' and idx>0:
   p=side[idx-1]
   r['prevgap']=mark[2]-p[4]
   # Define the overhead area from the preceding oval, without using the target's width.
   if p[1]=='▲':
    r['ringwidth']=p[4]-p[2];r['ring_bin']=int(r['ringwidth']*3/height)
    candidates=[q[5] for q in above if q[4]>=p[4]-.4*height and q[2]<=p[4]+.35*height]
    r['overhead']=round((p[5]-max(candidates))/height,2) if candidates else ''
    r['interference']=int(bool(candidates) and r['overhead']<=1.12)
    if idx>1:
     r['freeleft']=p[4]-side[idx-2][4]
     r['space_bin']=int(r['freeleft']>.65*height)
  r['g54']='loop' if r['last']=='□' else 'oval' if r['last']=='▲' else 'other'
  r['rightpair']='bar' if r['next']=='◆' else 'cup' if r['next']=='●' else 'other'
  r['altend']='bar' if r['suffix'].startswith('◆') else 'cup' if r['suffix'].startswith('●●') else 'other'
  r['tail']=r['suffix'][1:] if r['next']=='◆' else r['suffix'][2:] if r['suffix'].startswith('●●') else ''
  r['after1']=r['suffix'][1:]
  r['drop']='D' if r['prefix']=='◇▲' else 'O' if r['prefix']=='▲' else ''
  r['ending']=r['exact'][-1:] or '-'
 save('sites.tsv',data)
if __name__=='__main__':surroundings()
