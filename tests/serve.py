import http.server,json,sys
from pathlib import Path
headers=json.loads(Path('vercel.json').read_text())['headers'][0]['headers']
class Handler(http.server.SimpleHTTPRequestHandler):
 def __init__(self,*args,**kwargs):super().__init__(*args,directory='dist',**kwargs)
 def end_headers(self):
  for h in headers:self.send_header(h['key'],h['value'])
  super().end_headers()
http.server.ThreadingHTTPServer(('127.0.0.1',int(sys.argv[1])),Handler).serve_forever()
