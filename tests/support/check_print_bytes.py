"""S-776 / KAPSAM-016. Run with the native host compiler or Linux run_uxb.sh."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import tempfile


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('compiler', type=Path)
    compiler = parser.parse_args().compiler.resolve()
    eol = os.linesep.encode('ascii')
    expected = eol.join([b'a\r\nb', b'c\nd', b'e\rf', b'', b'g'])
    with tempfile.TemporaryDirectory() as temp:
        work = Path(temp)
        (work / 'probe.uxb').write_bytes(b'''PRINT "a" + CHR(13) + CHR(10) + "b"
PRINT "c" + CHR(10) + "d"
PRINT "e" + CHR(13) + "f"
PRINT ""
PRINT "g";
''')
        for backend in ('AST', 'MIR', 'BOTH'):
            output = work / (backend + '.bin')
            report = work / (backend + '.json')
            subprocess.run([str(compiler), 'probe.uxb', '--execmem',
                            '--interpreter-backend', backend, '--console-mode', 'CAPTURE',
                            '--program-output-out', output.name,
                            '--interpreter-compare-json-out', report.name],
                           cwd=work, check=True, timeout=30)
            actual = output.read_bytes()
            if actual != expected:
                raise AssertionError(f'{backend}: {actual!r} != {expected!r}')
            if backend == 'BOTH':
                data = json.loads(report.read_text(encoding='utf-8-sig'))
                if data['status'] != 'PASS' or data['stdout_match'] is not True:
                    raise AssertionError(data)
            print(f'PASS {backend} {actual.hex()}')


if __name__ == '__main__':
    main()
