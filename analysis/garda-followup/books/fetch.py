"""Archive the comparisons used for the workshop test. Keep complete source bytes."""
import subprocess,sys,csv
from pathlib import Path
from datetime import datetime,timezone
from concurrent.futures import ThreadPoolExecutor
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parents[1]/'foldout-castle'))
sys.dont_write_bytecode=True
import sources
sources.root=root
items=[
('paolini.html','https://iris.unitn.it/handle/11572/373511','Adriana Paolini, Università di Trento','Erbario di Trento. Scheda codicologica, 2012, pp. 239–242, catalogue abstract'),
('thesis.pdf','https://unitesi.unive.it/retrieve/a40d53e4-7c90-4551-b4ab-8c26b72e76cc/815538-97551.pdf','Università Ca’ Foscari Venezia','815538-97551'),
('farmacia.pdf','https://assets.unifarco.it/museo/it/Assets/riviste/documenti/rivfarm_dic_2013.pdf','Ernesto Riva, Unifarco','rivfarm dicembre 2013'),
('plebani.pdf','https://bibliotecanazionalemarciana.cultura.gov.it/sites/default/files/pagine/rossi-2013-3.pdf','Tiziana Plebani, Biblioteca Nazionale Marciana','Saperi d’erbe e di biblioteca, in Giornata di studio, 2013, section at pp. 118–125'),
('plebani-new.pdf','https://bibliotecanazionalemarciana.cultura.gov.it/wp-content/uploads/2026/01/Giornata-di-studio-Rossi-Minutelli-2013.pdf','Tiziana Plebani, Biblioteca Nazionale Marciana','New host of Giornata di studio, 2013, section at pp. 118–125')]
def collect(t):
    name,url,who,version=t
    f=root/'originals'/name
    f.parent.mkdir(exist_ok=True,parents=True)
    if f.is_file():return sources.fetch(t)
    ret=subprocess.run(['curl','-sSLf','--max-time','125','--connect-timeout','76',url],capture_output=True)
    if ret.returncode or not ret.stdout or (name.endswith('.pdf') and not ret.stdout.startswith(b'%PDF')):
        print(name,ret.stderr[:120],flush=True)
        return ['originals/'+name,url,who,version,datetime.now(timezone.utc).date(),'unavailable',ret.stderr.decode().strip() or 'empty or wrong media']
    f.write_bytes(ret.stdout)
    print(name,len(ret.stdout),flush=True)
    return sources.fetch(t)
def save_group(items, filename):
    with ThreadPoolExecutor(5) as pool:
        rows=list(pool.map(collect,items))
        rows+=list(pool.map(collect,[a for t in items for a in sources.figures(t)]))
    with (root/filename).open('w') as stream:
        writer=csv.writer(stream)
        writer.writerow(['file','url','creator_or_provider','version','retrieved_UTC','sha256','notes'])
        writer.writerows(rows)

if __name__ == '__main__':
    save_group(items,'sources.csv')
