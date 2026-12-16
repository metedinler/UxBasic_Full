"""Compile fixtures to MIR in isolation. A negative case requires its diagnostic."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
CASES = ROOT / 'tests/compiler_consolidation/mir_cases.tsv'


def check(compiler, case):
    source, expected = case
    with tempfile.TemporaryDirectory() as work:
        (Path(work) / 'libsx').symlink_to(ROOT / 'libsx', target_is_directory=True)
        try:
            result = subprocess.run([compiler, 'mir', ROOT / source], cwd=work,
                                    stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                    encoding='utf-8', errors='replace', timeout=30)
        except subprocess.TimeoutExpired:
            return False, 'timeout'
    output = result.stdout
    if expected == 'OK':
        passed = result.returncode == 0 and 'MIR hazir ve dogrulandi' in output
    else:
        passed = result.returncode in (1, 2, 11) and expected in output
    return passed, f'{result.returncode} {output.strip()}'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--compiler', type=Path, default=ROOT / 'linux/run_uxb.sh')
    args = parser.parse_args()
    compiler = args.compiler.resolve(strict=True)
    cases = [line.split('\t', 1) for line in CASES.read_text(encoding='utf-8').splitlines()]
    if not cases or len({p for p, _ in cases}) != len(cases) or any(not e for _, e in cases):
        parser.error('Empty, duplicate or incomplete cases')
    passed = rejected = failed = 0
    with ThreadPoolExecutor(3) as pool:
        results = pool.map(lambda case: check(compiler, case), cases)
        for (source, expected), (ok, details) in zip(cases, results):
            if not ok:
                failed += 1
                print(f'FAIL {source} expected {expected}\n{details}')
            elif expected == 'OK':
                passed += 1
            else:
                rejected += 1
    print(f'MIR={passed} EXPECTED_DIAGNOSTIC={rejected} FAIL={failed}')
    return int(failed != 0)


if __name__ == '__main__':
    raise SystemExit(main())
