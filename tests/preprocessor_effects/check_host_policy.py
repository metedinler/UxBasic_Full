"""Run focused preprocessor and interop contracts in disposable working directories."""
import argparse
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory

from run_effects import BROWSER, CASES, MANIFEST, case, run_case

EXISTING = {
    'asset_copy_to_target', 'asset_file_default_target_is_source_path', 'asset_kinds_are_recorded',
    'asset_space_separator_is_rejected', 'asset_missing_is_a_warning', 'asset_require_missing_is_an_error',
    'require_asset_missing_is_an_error', 'require_asset_present_is_copied',
    'data_json_from_set_and_array', 'data_json_file_name_is_chosen', 'json_block_is_written',
    'json_block_invalid_is_rejected', 'markdown_block_renders_html', 'style_entry_is_a_linked_file',
    'script_entry_is_a_linked_file', 'browser_entry_renames_the_page', 'outdir_moves_the_package',
    'outdir_nested_folder',
    'gen_file_without_block_is_created_empty', 'bundle_in_page_and_manifest',
    'gen_block_lands_in_the_package', 'gen_file_with_block_gets_its_text',
    'gen_file_json_valid', 'gen_file_json_invalid', 'manifest_set_nested',
    'source_tag_comments_in_page', 'custom_page_path_keeps_the_package_beside_it',
    'asset_root_is_searched', 'path_alias_in_asset_sources', 'copy_dir_copies_the_tree',
    'copy_dir_missing_is_a_warning', 'sandbox_root_allows_inside_inputs',
    'sandbox_root_blocks_outside_inputs', 'path_alias_config_file',
    'path_alias_embedtext', 'path_alias_hashfile',
}


def contracts(cross):
    baseline = [spec for spec in CASES if spec['name'] in EXISTING]
    assert len(baseline) == len(EXISTING)
    start = len(CASES)
    for value in ('OFF', 'FALSE', '0', 'invalid'):
        case('required_' + value, f'%%SAFE_PATHS {value}\nPRINT 1\n', error='SAFE_PATHS_REQUIRED')
    case('nested_gen', '%%SAFE_PATHS ON\n%%GEN_BLOCK "data set/info.txt"\nhello\n%%GEN_END\nPRINT 1\n',
         verb=BROWSER, out_text_has=[('**/web/generated/data set/info.txt', 'hello')])
    case('bad_name', '%%GEN_BLOCK "item?.txt"\nhello\n%%GEN_END\nPRINT 1\n',
         verb=BROWSER, error='SAFE_PATH_BLOCKED', out_files_absent=['**/generated/*.txt'])
    case('private_metadata',
         '%%ENV "UXB_TEST_LABEL" AS BUILD_LABEL\n%%CONFIG_FILE "local.cfg"\n'
         '%%DEFINE INTERNAL buildmarker\n%%MANIFEST_SET label = "public"\nPRINT 1\n',
         files={'local.cfg': b'LOCAL_VALUE=configmarker\n'}, verb=BROWSER,
         out_json=[(MANIFEST, ['meta', 'label'], 'public')],
         out_text_lacks=[(MANIFEST, key) for key in
                         ('envmarker', 'configmarker', 'buildmarker', 'UXB_TEST_LABEL', 'local.cfg')])
    directory = Path(__file__).resolve().parents[1] / 'x86_emeklilik'
    inline = (directory / 'inline_x64.uxb').read_text(encoding='utf-8-sig')
    case('inline_retired', (directory / 'inline_arch_politika.uxb').read_text(encoding='utf-8-sig'),
         verb=('bld',), error='retired 32-bit (x86) target')
    for key in ('CC', 'CPP_PATH', 'ASM_COMPILER', 'TOOLCHAIN_LINK'):
        case('inline_host_' + key, inline.replace('shadow=32', f'shadow=32;{key}=default'),
             verb=('bld',), error='INLINE_HOST_TOOLCHAIN_REQUIRED')
    if not cross:
        case('inline_x64', inline, verb=('bld',))
    case('read_local_values', '%%ENV "UXB_TEST_LABEL" AS BUILD_LABEL\n%%CONFIG_FILE "local.cfg"\n'
         'PRINT BUILD_LABEL\nPRINT LOCAL_VALUE\n', files={'local.cfg': b'LOCAL_VALUE=configmarker\n'},
         expanded='PRINT envmarker\nPRINT configmarker')
    return baseline + CASES[start:]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--compiler', required=True, type=Path)
    parser.add_argument('--cross', action='store_true',
                        help='Run the positive INLINE fixture via the Windows cross toolchain')
    args = parser.parse_args()
    compiler = args.compiler.resolve()
    os.environ['UXB_TEST_LABEL'] = 'envmarker'
    failed = 0
    specs = contracts(args.cross)
    for spec in specs:
        with TemporaryDirectory() as scratch:
            work = Path(scratch)
            fixtures = work / 'inputs'
            fixtures.mkdir()
            proc, _, checks, _ = run_case(compiler, work, spec, fixtures)
            if spec['name'] == 'private_metadata':
                files = list((work / 'out').glob('**/web/**/*'))
                checks['package'] = any(f.is_file() for f in files) and all(
                    marker not in f.read_bytes() for f in files if f.is_file()
                    for marker in (b'envmarker', b'configmarker', b'buildmarker'))
            ok = all(checks.values())
            failed += int(not ok)
            print('PASS' if ok else 'FAIL', spec['name'], proc.returncode, json.dumps(checks), flush=True)
            if not ok:
                print((proc.stdout + proc.stderr)[-900:])
    if args.cross:
        import subprocess
        import sys
        tests = Path(__file__).resolve().parents[1]
        with TemporaryDirectory() as scratch:
            run = subprocess.run([sys.executable, '-B', tests / 'support/run_six_engine_parity.py',
                                  '--compiler', compiler, '--suite', tests / 'x86_emeklilik',
                                  '--only', 'inline_x64', '--out', Path(scratch) / 'run',
                                  '--engines', 'MIR-x64', '--exact-lines', '--response-artifacts'],
                                 timeout=180)
            report = json.loads((Path(scratch) / 'run/results.json').read_text())
            ok = run.returncode == 0 and report['passed'] == 1 and report['failed'] == 0
            print('INLINE cross', json.dumps(report['cases']), flush=True)
            failed += int(not ok)
            specs.append({'name': 'inline_x64_cross'})
    print(f'Total {len(specs) - failed}/{len(specs)}')
    return int(failed > 0)


if __name__ == '__main__':
    raise SystemExit(main())
