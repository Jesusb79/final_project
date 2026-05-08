from http.server import SimpleHTTPRequestHandler, HTTPServer
import os

PORT = int(os.environ.get('PORT', 3000))
DIRECTORY = os.path.dirname(os.path.abspath(__file__))

class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)

if __name__ == '__main__':
    with HTTPServer(('0.0.0.0', PORT), Handler) as httpd:
        print(f'Server running at http://localhost:{PORT}')
        httpd.serve_forever()
