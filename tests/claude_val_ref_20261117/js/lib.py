import re, subprocess, shutil, os, sys, importlib.util
from pathlib import Path
def read(p):
    b = Path(p).read_bytes().decode('utf-8')
    crlf = '\r\n' in b
    return b.replace('\r\n', '\n'), crlf
def write(p, text, crlf):
    Path(p).parent.mkdir(parents=True, exist_ok=True)
    Path(p).write_bytes((text.replace('\n', '\r\n') if crlf else text).encode('utf-8'))
def edit(root, rel, pairs):
    t, crlf = read(f'{root}/{rel}')
    for old, new in pairs:
        n = t.count(old)
        if n != 1:
            sys.exit(f'CAPA HATASI {rel}: {n} eslesme\n---\n{old[:300]}')
        t = t.replace(old, new)
    write(f'{root}/{rel}', t, crlf)
def rev_embed(fbs_text):
    out = []
    for line in fbs_text.split('\n'):
        m = re.match(r'^    s &= "(.*)" & Chr\(10\)$', line)
        if m: out.append(m.group(1).replace('""', '"'))
    return '\n'.join(out) + '\n'
def gen_js(root):
    # gercek ureticiyi calistir (Linux'ta LF yazar), sonra hedefin satir sonuna cevir
    subprocess.run([sys.executable, '-I', f'{root}/tools/js_runtime/generate_js_runtime_fbs.py', '--root', root], check=True, capture_output=True)
    p = f'{root}/src/codegen/js/runtime/js_runtime_embedded_generated.fbs'
    t = Path(p).read_bytes().decode('utf-8').replace('\r\n', '\n')
    write(p, t, True)
def gen_wasm(root):
    spec = importlib.util.spec_from_file_location('g', f'{root}/tools/maintenance/uxb_wasm_value_runtime.py')
    g = importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
    g.ROOT = Path(root); g.source = Path(root) / 'runtime/wasm/ux_value_runtime.js'
    write(f'{root}/src/codegen/wasm/runtime/wasm_value_runtime_generated.fbs', g.generate(), True)
