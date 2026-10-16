from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from urllib.parse import urlsplit, unquote
from pathlib import Path
root=Path.cwd()
class Handler(SimpleHTTPRequestHandler):
 def do_GET(self):
  path=unquote(urlsplit(self.path).path)
  allowed=path in ['/jobs.html','/home.html','/index.html'] or (path.startswith('/roles/') and Path(path).suffix=='.html' and '..' not in path)
  if not allowed: self.send_error(404);return
  super().do_GET()
 def log_message(self,*args): pass
ThreadingHTTPServer(('127.0.0.1',8766),Handler).serve_forever()
