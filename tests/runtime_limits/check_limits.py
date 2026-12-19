"""Exercise the C extensions at small policy boundaries using local fixtures."""
import ctypes as c
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[2] / 'runtime_ext'
S, H, I, N = c.c_char_p, c.c_uint64, c.c_int32, c.c_int64


def library(folder, name, *args):
    so = folder / (name + str(len(list(folder.glob('*.so')))) + '.so')
    subprocess.run([os.environ.get('CC', 'cc'), '-shared', '-fPIC', '-Wall', '-Wextra', '-Werror',
                    ROOT / name / (name + '.c'), '-o', so, *args], check=True, timeout=60)
    return c.CDLL(str(so))


def bind(lib, name, result, *arguments):
    f = getattr(lib, name)
    f.restype, f.argtypes = result, arguments
    return f


def archive_checks(folder):
    flags = ['-DUXARCHIVE_MAX_ENTRIES=2', '-DUXARCHIVE_MAX_BYTES=8', '-larchive']
    lib = library(folder, 'uxarchive', *flags)
    extract = bind(lib, 'uxarchive_extract_all', N, S, S)
    count = bind(lib, 'uxarchive_count', N, S)
    error = bind(lib, 'uxarchive_error', S)
    for name, lengths, message in [('ok', [3, 5], b''), ('bytes', [4, 5], b'output limit'),
                                   ('entries', [1, 1, 1], b'entry limit')]:
        path = folder / (name + '.zip')
        dest = folder / name
        dest.mkdir()
        with ZipFile(path, 'w') as z:
            for i, size in enumerate(lengths):
                z.writestr(f'{i}.txt', b'a' * size)
        assert count(bytes(path)) == (2 if len(lengths) == 2 else -1)
        assert extract(bytes(path), bytes(dest)) == (-1 if message else 2), error()
        assert message in error()
        assert sum(p.stat().st_size for p in dest.iterdir()) <= 8
        if message:
            assert not (dest / f'{len(lengths)-1}.txt').exists()
        else:
            assert (dest / '1.txt').read_bytes() == b'aaaaa'
    timed = library(folder, 'uxarchive', *flags, '-DUXARCHIVE_MAX_MS=0')
    assert bind(timed, 'uxarchive_count', N, S)(bytes(path)) == -1
    assert b'time limit' in bind(timed, 'uxarchive_error', S)()
    print('PASS archive boundary, byte budget, entry budget, deadline')


def zstd_checks(folder):
    lib = library(folder, 'uxcompress', '-DUXCOMPRESS_MAX_OUTPUT=8', '-lzstd')
    pack = bind(lib, 'uxcompress_buffer', H, S, H, I)
    unpack = bind(lib, 'uxdecompress_buffer', H, c.c_void_p, H, H)
    size = bind(lib, 'uxcompress_blob_size', H, H)
    data = bind(lib, 'uxcompress_blob_data', c.c_void_p, H)
    free = bind(lib, 'uxcompress_blob_free', None, H)
    for n, hint in [(8, 0), (8, 9), (9, 0), (9, 8)]:
        blob = pack(b'b' * n, n, 1)
        assert blob
        result = unpack(data(blob), size(blob), hint)
        if n == 8 and not hint:
            assert result and c.string_at(data(result), size(result)) == b'b' * n
            free(result)
        else:
            assert not result and b'output limit' in bind(lib, 'uxcompress_error', S)()
        free(blob)
    print('PASS Zstandard boundary, declared and inferred size checks')


def http_checks(folder):
    lib = library(folder, 'uxhttp', '-DUXHTTP_MAX_RESPONSE=8', '-lcurl',
                  '-include', 'strings.h', '-D_stricmp=strcasecmp')
    handle = bind(lib, 'uxhttp_open', H)()
    assert handle
    url = bind(lib, 'uxhttp_set_url', I, H, S)
    run = bind(lib, 'uxhttp_perform', I, H)
    size = bind(lib, 'uxhttp_response_size', H, H)
    text = bind(lib, 'uxhttp_response_text', S, H)
    path = folder / 'response.txt'
    for n in (8, 9, 3):
        path.write_bytes(b'c' * n)
        assert url(handle, path.as_uri().encode())
        if n > 8:
            assert run(handle) != 0 and size(handle) == 0 and text(handle) == b''
            assert b'response limit' in bind(lib, 'uxhttp_error', S, H)(handle)
            assert not bind(lib, 'uxhttp_save_response', I, H, S)(handle, bytes(folder / 'partial'))
        else:
            assert run(handle) == 0 and size(handle) == n and text(handle) == b'c' * n
    bind(lib, 'uxhttp_close', None, H)(handle)
    print('PASS libcurl local transfer boundary, rejection, handle reuse')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    with TemporaryDirectory() as tmp:
        for check in (http_checks, zstd_checks, archive_checks):
            check(Path(tmp))
