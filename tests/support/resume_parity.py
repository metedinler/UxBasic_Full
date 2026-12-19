"""Serial Linux six-engine batches. Run under guard_linux.py, one fixed output per suite."""
import argparse
import fcntl
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

RUNNER = Path(__file__).with_name('run_six_engine_parity.py').resolve()


def digest(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def inventory(root):
    return {str(p.relative_to(root)): digest(p) for p in sorted(root.rglob('*')) if p.is_file()}


def atomic(path, data):
    tmp = path.with_suffix('.tmp')
    tmp.write_text(json.dumps(data, indent=2), encoding='utf8')
    tmp.replace(path)


def validate_result(report, source, record, args):
    data = json.loads(report.read_text())
    cases = data['cases']
    expected_exe = {'path': str(args.exe.resolve()),
                    'sha256': record['tools'][str(args.exe.absolute())]}
    passed = sum(c['passed'] is True for c in cases)
    if (data['compilerExecutable'] != expected_exe
            or data['compilerSha256'] != record['tools'][str(args.compiler.absolute())]
            or len(cases) != 6 or {c['engine'] for c in cases} !=
            {'AST', 'MIR', 'AST-x64', 'MIR-x64', 'JS', 'WASM'}
            or any(c['sourceSha256'] != record['inputs'][source.name]
                   or c['source'] != str(source) or type(c['passed']) is not bool for c in cases)
            or data['passed'] != passed or data['failed'] != 6 - passed):
        raise ValueError('Eksik ya da tutarsız sonuç')
    return passed != 6


def batch(args):
    suite, out = args.suite.resolve(), args.out.resolve()
    if Path(os.environ.get('UXB_COMPILER_EXE', args.exe)).resolve() != args.exe.resolve():
        raise ValueError('Çalışan EXE ile --exe uyuşmuyor')
    env = dict(os.environ, UXB_COMPILER_EXE=str(args.exe.resolve()))
    if out.is_relative_to(suite) or suite.is_relative_to(out):
        raise ValueError('Kaynak ve çıktı ağaçları ayrı olmalı')
    sources = sorted(suite.glob('*.uxb'))
    if not sources:
        raise ValueError('Test kaynağı yok')
    runtime = Path(os.environ['UXB_NATIVE_RUNTIME_DIR']).resolve()
    tools = [RUNNER, Path(__file__), args.compiler, args.exe]
    for key, default in [('WINE', 'wine'), ('NASM', 'nasm'), ('CCWIN', 'x86_64-w64-mingw32-gcc'),
                         ('NODE', 'node'), ('WAT2WASM', 'wat2wasm')]:
        tools.append(Path(shutil.which(os.environ.get(key, default)) or default))
    if args.runtime_errors:
        tools.append(args.runtime_errors)
    record = {'suite': str(suite), 'inputs': inventory(suite),
              'tools': {str(p.absolute()): digest(p) for p in tools},
              'runtime': {str(p): digest(p) for pat in ('*.dll', '*.dll.a') for p in runtime.glob(pat)},
              'workers': os.environ.get('UXB_TASK_WORKERS'), 'exact': args.exact_lines}
    out.mkdir(parents=True, exist_ok=True)
    with (out / '.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        state = out / 'inputs.json'
        if not state.exists():
            if any(p.name != '.lock' for p in out.iterdir()):
                raise ValueError('Mevcut çıktı dizini bu koşuya ait değil')
            atomic(state, record)
        if json.loads(state.read_text()) != record:
            raise ValueError('Girdiler değişti. Eski kanıtı arşivleyip temiz koşu başlatın.')
        errors = json.loads(args.runtime_errors.read_text()) if args.runtime_errors else {}
        if set(errors) - {s.stem for s in sources}:
            raise ValueError('Hata listesinde kaynağı eksik örnek var')
        failed = new = 0
        for index, source in enumerate(sources):
            target = out / f'case-{index:04d}'
            if not (target / 'checkpoint.json').is_file():
                if args.batch and new >= args.batch:
                    print(f'Kaydedildi {index}/{len(sources)}')
                    return 75
                marker = target / '.incomplete'
                if target.exists():
                    if target.is_symlink() or marker.read_text() != source.name:
                        raise ValueError('Tanımsız dizin korunuyor')
                    if (target / 'run').exists():
                        shutil.rmtree(target / 'run')
                else:
                    target.mkdir()
                    marker.write_text(source.name)
                cmd = [sys.executable, '-B', str(RUNNER), '--compiler', str(args.compiler),
                       '--suite', str(suite), '--out', str(target / 'run'), '--only', source.stem]
                if args.exact_lines:
                    cmd.append('--exact-lines')
                if source.stem in errors:
                    atomic(target / 'error.json', {source.stem: errors[source.stem]})
                    cmd.extend(['--runtime-errors', str(target / 'error.json')])
                rc = subprocess.run(cmd, env=env).returncode
                report = target / 'run/results.json'
                if rc not in (0, 1) or not report.is_file():
                    raise RuntimeError(f'Koşu tamamlanmadı: {source}')
                if validate_result(report, source, record, args) != bool(rc):
                    raise ValueError('Sonuç ve çıkış kodu uyuşmuyor')
                atomic(target / 'checkpoint.json', {'failed': bool(rc), 'source': source.name,
                                                     'files': inventory(target / 'run')})
                marker.unlink()
                new += 1
            entry = json.loads((target / 'checkpoint.json').read_text())
            if entry['source'] != source.name or entry['files'] != inventory(target / 'run'):
                raise ValueError('Kayıtlı test kanıtı değişmiş')
            if validate_result(target / 'run/results.json', source, record, args) is not entry['failed']:
                raise ValueError('Kayıtlı başarı durumu sonuçla uyuşmuyor')
            failed += entry['failed']
        print(f"Toplam {len(sources)} program, yeni {new}, başarısız {failed}")
        return int(bool(failed))


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    for name in ('compiler', 'exe', 'suite', 'out', 'runtime-errors'):
        p.add_argument('--' + name, type=Path, required=name != 'runtime-errors')
    p.add_argument('--batch', type=int, default=0)
    p.add_argument('--exact-lines', action='store_true')
    sys.exit(batch(p.parse_args()))
