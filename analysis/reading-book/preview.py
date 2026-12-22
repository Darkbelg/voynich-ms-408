"""Optional loopback preview of the local book. The offline HTML also works directly."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ALLOWED = [ROOT / path for path in ('analysis/reading-book', 'analysis/parallel',
            'analysis/font','analysis/dictionary/10-review/visual/symbols', 'images')]

class Preview(SimpleHTTPRequestHandler):
    def __init__(self,*args,**kwargs):
        super().__init__(*args,directory=str(ROOT),**kwargs)

    def send_head(self):
        path = Path(self.translate_path(self.path)).resolve()
        if (not path.is_file() or not any(root in path.parents for root in ALLOWED)
            or path.suffix not in {'.html','.css','.js','.jpg','.png','.ttf','.svg','.tif','.woff2','.json'}):
            self.send_error(404)
            return
        return super().send_head()

    def end_headers(self):
        self.send_header('Cache-Control', 'no-store')
        super().end_headers()

if __name__=='__main__':
    with ThreadingHTTPServer(('127.0.0.1',8408), Preview) as server:
        print('http://127.0.0.1:8408/analysis/reading-book/index.html',flush=True)
        server.serve_forever()
