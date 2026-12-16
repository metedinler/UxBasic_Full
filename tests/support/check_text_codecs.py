"""PCRE2 byte offsets and Zstandard binary round trips via the public C ABI."""
import ctypes as c
from pathlib import Path
from tempfile import TemporaryDirectory

H, I, S, P = c.c_uint64, c.c_int32, c.c_char_p, c.c_void_p


def expect(actual, wanted):
    if actual != wanted:
        raise ValueError(f"expected {wanted!r}, got {actual!r}")


def check_codecs(call):
    def rx(name, ret, sig, *args):
        return call("uxregex", "uxregex_"+name, ret, sig, *args)

    if not rx("version", S, []):
        raise ValueError("missing PCRE2 version")
    expect(rx("compile", H, [S, c.c_uint32], b"(", 0), 0)
    if b"offset" not in rx("error", S, [H], 0):
        raise ValueError("missing pattern diagnostic")
    subject = "çay 42".encode()
    h = rx("compile", H, [S, c.c_uint32], rb"(*UTF)(.ay) (a)?([0-9]+)", 0)
    if not h:
        raise ValueError(rx("error", S, [H], 0))
    try:
        match = [H, S, H, c.c_uint32]
        expect(rx("match", I, match, h, subject, 0, 0), 4)
        expect(rx("group_count", I, [H], h), 4)
        for index, lo, hi, text in [(0, 0, 7, subject), (1, 0, 4, subject[:4]),
                                    (2, -1, -1, b""), (3, 5, 7, b"42"), (4, -1, -1, b"")]:
            expect(rx("group_start", c.c_int64, [H, I], h, index), lo)
            expect(rx("group_end", c.c_int64, [H, I], h, index), hi)
            expect(rx("group_text", S, [H, S, I], h, subject, index), text)
        expect(rx("group_text", S, [H, S, I], h, b"x", 3), b"")
        for bad, offset in [(None, 0), (subject, 1)]:
            if rx("match", I, match, h, bad, offset, 0) >= 0 or not rx("error", S, [H], h):
                raise ValueError("missing match diagnostic")
            expect(rx("group_start", c.c_int64, [H, I], h, 0), -1)
        expect(rx("is_match", I, [H, S], h, subject), 1)
        expect(rx("error", S, [H], h), b"")
        ptr = rx("group_text", P, [H, S, I], h, subject, 0)
        expect(rx("group_text", S, [H, P, I], h, ptr, 1), subject[:4])
    finally:
        rx("free", None, [H], h)

    def z(name, ret, sig, *args):
        return call("uxcompress", "ux"+name, ret, sig, *args)

    def error():
        return z("compress_error", S, [])

    def blob(h):
        if not h:
            raise ValueError(error())
        return z("compress_blob_data", P, [H], h), z("compress_blob_size", H, [H], h)

    if not z("compress_version", S, []):
        raise ValueError("missing zstd version")
    expect(z("decompress_buffer", H, [P, H, H], b"bad", 3, 0), 0)
    expect(error(), b"invalid zstd frame")
    for data in [b"", bytes(range(256))*32, subject]:
        packed = z("compress_buffer", H, [P, H, I], data, len(data), 3)
        try:
            src, size = blob(packed)
            expect(error(), b"")
            if len(data) > 1:
                expect(z("decompress_buffer", H, [P, H, H], src, size, 1), 0)
            plain = z("decompress_buffer", H, [P, H, H], src, size, 0)
            try:
                expect(c.string_at(*blob(plain)), data)
                expect(error(), b"")
            finally:
                z("compress_blob_free", None, [H], plain)
        finally:
            z("compress_blob_free", None, [H], packed)
    with TemporaryDirectory() as tmp:
        src, dst, out = [Path(tmp)/name for name in ("girdi", "paket", "çıktı")]
        sig = [S, S, I]
        expect(z("compress_file", I, sig, bytes(src), bytes(dst), 3), 0)
        expect(error(), b"cannot read source file")
        for data in (b"", subject+b"\0"+bytes(range(256))):
            src.write_bytes(data)
            expect(z("compress_file", I, sig, bytes(src), bytes(dst), 3), 1)
            expect(z("decompress_file", I, [S, S], bytes(dst), bytes(out)), 1)
            expect(out.read_bytes(), data)
        if Path("/dev/full").is_char_device():
            expect(z("compress_file", I, sig, bytes(src), b"/dev/full", 3), 0)
            expect(error(), b"cannot write target file")
    print("PASS uxregex and uxcompress")
