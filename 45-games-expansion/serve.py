"""Local-only preview server. No score submission, analytics or ad service."""
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from urllib.parse import urlparse, unquote
import webbrowser, argparse
ROOT=Path(__file__).resolve().parent.parent
class Handler(SimpleHTTPRequestHandler):
    def __init__(self,*args,**kwargs):super().__init__(*args,directory=str(ROOT),**kwargs)
    def allowed(self):
        path=unquote(urlparse(self.path).path)
        return '..' not in path.split('/') and (path.startswith('/games/') or path=='/44-interactive-launch/index.html') and path.lower().endswith(('.html','.css','.js','.svg','.png','.webp'))
    def do_GET(self):
        path=unquote(urlparse(self.path).path)
        if path=='/':self.send_response(302);self.send_header('Location','/games/index.html');self.end_headers();return
        if not self.allowed():
            self.send_error(404);return
        super().do_GET()
    def do_HEAD(self):
        if not self.allowed():self.send_error(404);return
        super().do_HEAD()
    def list_directory(self,path):self.send_error(404);return None
    def end_headers(self):
        self.send_header('X-Content-Type-Options','nosniff');self.send_header('Referrer-Policy','no-referrer');self.send_header('Cache-Control','no-store');super().end_headers()
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--port',type=int,default=8787);parser.add_argument('--no-open',action='store_true');args=parser.parse_args()
    server=ThreadingHTTPServer(('127.0.0.1',args.port),Handler)
    url='http://127.0.0.1:'+str(args.port)+'/games/index.html'
    print('Slipstream Arcade: '+url+'\nLocal browser scores only. Press Ctrl+C to stop.',flush=True)
    if not args.no_open:webbrowser.open(url)
    try:server.serve_forever()
    except KeyboardInterrupt:pass
    finally:server.server_close()
