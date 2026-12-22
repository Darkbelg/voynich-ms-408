import json,subprocess,concurrent.futures,pathlib
def get(kv):
 k,v=kv
 path=pathlib.Path('originals/'+k+'.jpg')
 if not path.exists():
  if subprocess.call(['curl','-LsS','--fail','--max-time','60','--retry','1',v[3],'-o',str(path)]):print(k,'failed',flush=True)
with concurrent.futures.ThreadPoolExecutor(4) as pool:list(pool.map(get,json.load(open('../../historical/auslasser.json')).items()))
