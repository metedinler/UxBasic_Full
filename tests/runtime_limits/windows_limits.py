"""Execute Win64 extension checks under the guarded Wine runner."""
from http.server import BaseHTTPRequestHandler, HTTPServer
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from threading import Thread
from zipfile import ZipFile


class Fixture(BaseHTTPRequestHandler):
    def do_GET(self):
        data = {'/8': b'12345678', '/9': b'123456789', '/3': b'123'}[self.path]
        self.send_response(200)
        self.send_header('Content-Length', str(len(data)))
        self.end_headers()
        self.wfile.write(data)


def execute(exe, folder, *args):
    subprocess.run([os.environ['WINE'], exe, *args], cwd=folder, check=True, timeout=20,
                   env=dict(os.environ, NO_PROXY='127.0.0.1', no_proxy='127.0.0.1'))


def main(directory):
    with TemporaryDirectory() as scratch:
        folder = Path(scratch)
        execute(directory / 'zstd.exe', folder)
        for name, lengths in [('ok', (3, 5)), ('bytes', (4, 5)), ('entries', (1, 1, 1))]:
            (folder / name).mkdir()
            with ZipFile(folder / (name + '.zip'), 'w') as z:
                for i, size in enumerate(lengths):
                    z.writestr(f'{i}.txt', b'a' * size)
        execute(directory / 'archive.exe', folder)
        assert (folder / 'ok/1.txt').read_bytes() == b'aaaaa'
        assert not (folder / 'bytes/1.txt').exists()
        assert not (folder / 'entries/2.txt').exists()
        with HTTPServer(('127.0.0.1', 0), Fixture) as server:
            thread = Thread(target=server.serve_forever)
            thread.start()
            try:
                execute(directory / 'http.exe', folder, f'http://127.0.0.1:{server.server_port}')
            finally:
                server.shutdown()
                thread.join()


if __name__ == '__main__':
    main(Path(sys.argv[1]).resolve())
