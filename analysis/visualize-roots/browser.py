"""Offline smoke tests and screenshots in a disposable, local Chrome profile."""
import os,subprocess,tempfile,sys
from pathlib import Path
here=Path(__file__).resolve().parent
os.chdir(here)
with tempfile.TemporaryDirectory(dir=here.parents[1]) as folder:
    env=dict(os.environ,TMPDIR=folder)
    args=['/usr/bin/google-chrome-stable','--headless','--disable-background-networking','--no-default-browser-check','--no-first-run','--disable-dev-shm-usage','--disable-gpu','--hide-scrollbars','--user-data-dir='+folder,'--virtual-time-budget=30000']
    def run(url,extra):
        result=subprocess.run(args+extra+[url],env=env,capture_output=True,text=True,timeout=100)
        if result.returncode:raise RuntimeError(result.stderr[-800:])
        return result.stdout
    if 'audit' in sys.argv:
        # Render the same SVG overlays used on the site, in batches for visual inspection.
        with tempfile.NamedTemporaryFile(mode='w',suffix='.html',dir=here) as page:
            page.write(Path('index.html').read_text().replace('</body>','<script defer src="parts/audit.js"></script></body>'))
            page.flush()
            for i in range(30):
                run(Path(page.name).as_uri()+'?audit='+str(i),['--window-size=1440,1760','--screenshot='+str(here/f'view-parts{i}.png')])
                print(i,flush=True)
    elif 'check' in sys.argv:
        with tempfile.NamedTemporaryFile(mode='w',suffix='.html',dir=here) as page:
            page.write(Path('index.html').read_text().replace('</body>','<script defer src="test.js"></script></body>'))
            page.flush()
            for width in [1400,1000,600,500]:
                dom=run(Path(page.name).as_uri(),['--window-size='+str(width)+',934','--dump-dom'])
                title=dom.partition('<title>')[2].partition('</title>')[0][:500]
                print(width,title,flush=True)
                assert title.startswith('PASS'),title
    else:
        for i,spec in enumerate(sys.argv[1:] or ['1400,932#212/H033','1250,970#69/H080/botany','580,1080#73/H090']):
            size,_,key=spec.partition('#')
            run((here/'index.html').as_uri()+'#'+key,['--window-size='+size,'--screenshot='+str(here/f'view{i}.png')])
            print(i,spec,flush=True)
