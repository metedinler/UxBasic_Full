"""Build a traceable cloud training package from current, grouped source data."""
from __future__ import annotations
import argparse
from collections import Counter
from datetime import datetime, timezone
import hashlib
import json
import math
from pathlib import Path
import re
import subprocess
import zipfile
import sqlite3
import os
from contextlib import closing
from concurrent.futures import ThreadPoolExecutor, as_completed

ROOT = Path(__file__).resolve().parents[2]
WORKSPACE = ROOT.parent
DATA = ROOT / 'tekdosyaklsoru/egitim'
CLOUD = DATA / 'bulut'
SYSTEM = ('Sen uXBasic ve onun FreeBASIC ile yazılmış derleyicisi üzerinde çalışan bir kodlayıcısın. '
          'Kaynak kodu ile hedef tasarımı ayır. Bir özelliği ancak yürütme kanıtı varsa çalışıyor diye sun. '
          'Tasarım ve deneysel öneriler uygulanması gereken hedeflerdir; mevcut destek iddiası değildir. '
          'Yer tutucu veya sahte başarı üretme. İstenen dil ile derleyicinin uygulama dilini karıştırma.')
DATED_REFERENCE_KIND = 'tarihli_proje_bilgisi'
DATED_REFERENCE_DOCUMENTS = (
    'doc/tasarim/UXB_P11_P12_UYGULAMA_VE_CANLI_KANIT_20261116.md',
    'doc/tasarim/UXB_EACH_20261116_KANIT/P13_HAZIRLIK.md',
    'ai_koordinasyon/CODEX_CLAUDE_CL01_UYGULAMA_20261117.md',
)
REFERENCE_NOTICE = ('Bu metin tarihli bir proje kaydıdır. Tasarım kararları, açık işler ve ölçüm iddiaları '
                    'kendi tarih/aday/hash/kapsamlarıyla okunmalıdır. Eski oracle veya PASS sayısı güncel '
                    'dil yasallığı değildir; bu paketleyici rapordaki çalıştırmaları yeniden doğrulamamıştır.\n\n')

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def dump(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding='utf-8')


def current_reference_records(snapshot, counts, secret, root=None, workspace=None):
    """Admit only named project references; never turn report prose into programs."""
    root, workspace = Path(root or ROOT).resolve(), Path(workspace or WORKSPACE).resolve()
    records = []
    for relative in DATED_REFERENCE_DOCUMENTS:
        path = (root / relative).resolve()
        if not path.is_relative_to(root) or not path.is_relative_to(workspace) or not path.is_file():
            counts['excluded:reference_missing_provenance'] += 1
            continue
        raw = path.read_bytes()
        try:
            text = raw.decode('utf-8-sig')
        except UnicodeError:
            counts['excluded:reference_invalid_encoding'] += 1
            continue
        if not text.strip():
            counts['excluded:reference_empty'] += 1
            continue
        if secret.search(text):
            counts['excluded:reference_credential_pattern'] += 1
            continue
        source = path.relative_to(workspace).as_posix()
        digest = hashlib.sha256(raw).hexdigest()
        if snapshot.setdefault(source, digest) != digest:
            raise RuntimeError('Stale generated source: ' + source)
        for part in re.split(r'(?m)(?=^#{2,4} )', text):
            if not part.strip():
                continue
            if len(part) < 100 or len(REFERENCE_NOTICE) + len(part) > 16000 or '{{' in part:
                counts['excluded:reference_section_bounds_or_template'] += 1
                continue
            title = part.splitlines()[0].lstrip('# ')
            records.append({'messages': [{'role': 'system', 'content': SYSTEM},
                            {'role': 'user', 'content': f'{source} belgesinin {title} bölümünü tarih, aday/hash, '
                             'tasarım kararı, raporlanan ölçüm ve açık iş ayrımını koruyarak açıkla; '
                             'örnekleri güncel yasal pozitif program veya yeniden doğrulanmış test sayma.'},
                            {'role': 'assistant', 'content': REFERENCE_NOTICE + part}],
                            'tur': DATED_REFERENCE_KIND, 'kaynak': source, 'source_sha256': digest,
                            'profile': 'dated_status_design_measurement_reference',
                            'validation': {'source': 'current', 'runtime': 'not_claimed'}})
    return records


def export_reference_package(output, inventory_dir):
    """Extend the existing education documents without replacing SFT data/model files.

    Read documents from the existing context index and retain file-level provenance.
    Source excerpts are reference material, never labelled positive test programs.
    No model, embedding, cloud or external API calls are made.
    """
    output, inventory_dir = output.resolve(), inventory_dir.resolve()
    if not output.is_relative_to(DATA) or not inventory_dir.is_relative_to(ROOT):
        raise ValueError('Reference output must stay under tekdosyaklsoru/egitim; inventory under uxb')
    if output == CLOUD or output == DATA:
        raise ValueError('Use a separate reference output directory, not existing SFT datasets')
    output.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')
    previous = [p for p in output.iterdir() if p.is_file()]
    if previous:
        backup = ROOT / 'reports/egitim_20261206/onceki_basvuru'
        backup.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(backup / (stamp + '.zip'), 'x', zipfile.ZIP_DEFLATED) as archive:
            for path in previous:
                archive.write(path, path.name)
    database = ROOT / 'reports/context_index/documents.sqlite3'
    with closing(sqlite3.connect(f'{database.as_uri()}?mode=ro', uri=True)) as db:
        docs = list(db.execute('SELECT path,hash,start,end,heading,body FROM chunks ORDER BY path,start'))
    tools = json.loads((inventory_dir / 'tools.json').read_text(encoding='utf-8'))
    language = json.loads((inventory_dir / 'inventory.json').read_text(encoding='utf-8'))
    counts, snapshot, seen, omitted, records = Counter(), {}, set(), [], []
    secret = re.compile(r'(?:sk-[A-Za-z0-9_-]{24,}|AIza[0-9A-Za-z_-]{30,}|ghp_[A-Za-z0-9]{25,}|gsk_[A-Za-z0-9]{25,})')
    source_text = {}

    def load(path):
        path = path.resolve()
        source = path.relative_to(WORKSPACE).as_posix()
        raw = path.read_bytes()
        digest = hashlib.sha256(raw).hexdigest()
        if source in snapshot and snapshot[source] != digest:
            raise RuntimeError('Source changed while exporting: ' + source)
        snapshot[source] = digest
        value = raw.decode('utf-8-sig', errors='replace')
        source_text[source] = value
        return source, digest, value

    def admit(source, digest, start, end, title, text, kind, priority):
        if not text.strip():
            return
        if secret.search(text):
            omitted.append({'source': source, 'start': start, 'reason': 'credential_pattern'})
            return
        # Deduplicate identical passages only within the same semantic class.
        identity = (kind, hashlib.sha256(text.encode()).hexdigest())
        if identity in seen:
            counts['duplicate_sections'] += 1
            return
        seen.add(identity)
        records.append(dict(source=source, source_sha256=digest, start_line=start, end_line=end,
                            title=title, text=text, kind=kind, authority=priority,
                            line_coordinate='extracted_paragraph_text' if source.lower().endswith('.docx') else 'text_line',
                            validation={'runtime': 'not_reexecuted', 'source': 'sha256_checked'},
                            training_policy='reference_only_not_positive_program'))
        counts[kind] += 1

    for source, indexed_hash, start, end, title, body in docs:
        path = WORKSPACE / source
        if not path.is_file():
            raise RuntimeError('Indexed document missing: ' + source)
        if source not in snapshot:
            load(path)
        if snapshot[source] != indexed_hash:
            raise RuntimeError('Rebuild context index before export: ' + source)
        priority = 'historical_or_supporting'
        if '/UXB_20261201_TASARIM_FINAL_R2/' in source and '/TEMEL_' not in source:
            priority = 'final_r2_design_target'
        elif '/ai_koordinasyon/' in source:
            priority = 'dated_coordination_latest_explicit_decision_wins'
        elif source.endswith('SON_DAGITIM_DERLEME_VE_TEST_REHBERI_20260729_TR.md'):
            priority = 'current_tool_reference_with_dated_evidence'
        admit(source, indexed_hash, start, end, title, body, 'document_reference', priority)

    candidates = set()
    excluded = {'.git', '__pycache__', 'node_modules', 'third_party', 'eski_surumler',
                'build', 'bin', 'dist', 'out', '.venv', 'venv', 'history', 'backups'}
    extensions = {'.fbs', '.fb', '.bas', '.bi', '.uxb', '.uxmh', '.uxh', '.uxbh', '.inc',
                  '.c', '.cc', '.cpp', '.cxx', '.h', '.hh', '.hpp', '.hxx', '.js',
                  '.py', '.ps1', '.bat', '.cmd', '.md', '.txt', '.tsv', '.csv', '.json', '.jsonl', '.wat'}
    folders = [(ROOT / n, 'live_source_reference') for n in
               ('src', 'include', 'libsx', 'libs', 'compiler', 'native', 'runtime_ext', 'runtime')]
    folders += [(ROOT / 'tools/kitap/kilavuz_v2', 'manual_template_reference'),
                (ROOT / 'docs/kitaplar/_ortak/ornekler', 'manual_example_not_reexecuted'),
                (WORKSPACE / 'UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/tools', 'rag_tool_source'),
                (WORKSPACE / 'UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON/scripts', 'rag_launcher_source')]
    for folder, kind in folders:
        for directory, names, files in os.walk(folder):
            names[:] = sorted(n for n in names if n not in excluded)
            for name in files:
                path = Path(directory) / name
                if path.suffix.lower() in extensions and not name.startswith('~$'):
                    candidates.add((path, kind))
    for row in tools['records']:
        path = (ROOT / row['path']).resolve()
        if sha(path) != row['sha256']:
            raise RuntimeError('Rebuild tool inventory: ' + row['path'])
        candidates.add((path, 'tool_or_test_runner_source'))
    rag_root = WORKSPACE / 'UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON'
    for pattern in ('*.md', '*.txt'):
        for path in rag_root.glob(pattern):
            candidates.add((path, 'rag_manual_dated_reference'))
    architecture = ROOT / '.claude/skills/uxb-harita/MIMARI.md'
    if architecture.is_file():
        candidates.add((architecture, 'development_architecture_reference'))
    tek = ROOT / 'tekdosyaklsoru'
    # Generated descriptions are drafts, not normative instruction answers.
    # Snapshot the structural/source package artifacts separately from SFT data.
    for folder in ('envanter', 'kod_analiz', 'paketler', 'kutuphane_paketleri', 'haritalar', 'analiz'):
        for path in (tek / folder).rglob('*'):
            if path.is_file() and path.suffix.lower() in extensions:
                candidates.add((path, 'generated_snapshot_unverified_description'))
    # Keep the latest RAG source/context export, not every old embedding float array.
    for pattern in ('rag_context_*.txt', 'rag_data_*.json', 'rag_pipeline_config.json'):
        matches = sorted((tek / 'rag').glob(pattern))
        if matches:
            candidates.add((matches[-1], 'generated_snapshot_unverified_description'))
    print(f'Reference documents: {len(docs)} sections; additional files: {len(candidates)}', flush=True)
    for path in tek.glob('*'):
        if path.is_file() and path.suffix.lower() in extensions:
            candidates.add((path, 'generated_snapshot_unverified_description'))
    guide = CLOUD / 'KILAVUZ_BULUT_EGITIM.md'
    candidates.add((guide, 'education_guide'))
    for name in ('tools.json', 'inventory.json', 'design_requirements.json', 'coordination/status.json'):
        path = inventory_dir / name
        if path.is_file():
            candidates.add((path, 'source_inventory_not_runtime_acceptance'))
    physical = ROOT / 'reports/r2_20261206/directory_inventory.json'
    if physical.is_file():
        candidates.add((physical, 'dated_physical_inventory_not_semantic_review'))
    for path in (DATA / 'degisiklik_notlari').glob('*.jsonl'):
        candidates.add((path, 'dated_change_reference'))
    for sequence, (path, kind) in enumerate(sorted(candidates, key=lambda item: (str(item[0]), item[1])), 1):
        if sequence % 1000 == 0:
            print(f'Reference file {sequence}/{len(candidates)}: {path.relative_to(WORKSPACE).as_posix()}', flush=True)
        source, digest, text = load(path)
        # Preserve all lines, including large generated lines. No silent truncation.
        lines = text.splitlines(keepends=True)
        for offset in range(0, len(lines), 65):
            admit(source, digest, offset+1, min(offset+65, len(lines)), path.name,
                  ''.join(lines[offset:offset+65]), kind,
                  'source_at_read_not_runtime_proof' if not kind.startswith('generated') else 'dated_generated_draft_check_live_source')
    print(f'Reference sections: {len(records)}; building API catalog', flush=True)

    explanations = {}
    for line in (ROOT / 'tools/kitap/kilavuz_v2/veri/islev_aciklamalari.txt').read_text(encoding='utf-8-sig').splitlines():
        fields = line.split(' :: ')
        if len(fields) == 3:
            explanations[fields[0]] = fields[2]
    library_explanations = {}
    for line in (ROOT / 'tools/kitap/kilavuz_v2/veri/kutuphaneler.txt').read_text(encoding='utf-8-sig').splitlines():
        fields = line.split(' :: ')
        if len(fields) == 4 and not line.startswith('#'):
            library_explanations[fields[0]] = fields[3]
    catalog = ['# uXBasic dil ve kütüphane kaynak başvurusu', '',
               'Kaynak imzası/kayıt politikası çalışma garantisi değildir. R2 kararı üstündür. '
               'Aşağıdaki açıklamalar mevcut kılavuz metnidir; çelişkide canlı kaynak ve yeni karar incelenir. '
               'Katalogdaki kaynak kod parçaları uXBasic kullanım örneği olarak etiketlenmez.', '']
    missing = []
    for row in language['rows']:
        catalog += [f"## {row['category']} / {row['name']}", '']
        if row['name'] in explanations:
            catalog += [explanations[row['name']], '']
        catalog += ['Kayıt sözleşmesi: `' + json.dumps(row['metadata'], ensure_ascii=False) + '`.', '']
        for registration in row['registrations']:
            path = ROOT / registration['path']
            source = path.relative_to(WORKSPACE).as_posix()
            if source not in source_text:
                load(path)
            if snapshot[source] != registration['sha256']:
                raise RuntimeError('Rebuild language inventory: ' + source)
            lines = source_text[source].splitlines()
            number = registration['line']
            comments = []
            cursor = number - 2
            while cursor >= 0 and lines[cursor].lstrip().startswith(("'", '//', '#')):
                comments.insert(0, lines[cursor]); cursor -= 1
            # Continuation lines are part of the signature, not separate functions.
            signature = [lines[number-1]]
            cursor = number
            while signature[-1].rstrip().endswith('_') and cursor < len(lines):
                signature.append(lines[cursor]); cursor += 1
            catalog += [f"Kaynak: `{source}:{number}`; SHA256 `{snapshot[source]}`.", '',
                        '```text', *comments, *signature, '```', '']
            if row['category'] == 'library_declaration':
                library = Path(registration['path']).parts[1]
                if library in library_explanations:
                    catalog += ['Kütüphane bağlamı (mevcut kılavuz): ' + library_explanations[library], '']
                body = []
                if not re.match(r'\s*(?:PUBLIC\s+)?DECLARE\b', signature[0], re.I):
                    cursor = number
                    while cursor < len(lines):
                        body.append(lines[cursor])
                        if re.match(r'\s*END\s+(?:FUNCTION|SUB)\b', lines[cursor], re.I):
                            break
                        cursor += 1
                for call in re.finditer(r'CALL\s*\(\s*DLL\s*,\s*"([^"]+)"\s*,\s*"([^"]+)"\s*,\s*(\w+)\s*,\s*(\w+)', '\n'.join(body), re.I):
                    dll, symbol, result, convention = call.groups()
                    catalog += [f'Kaynak davranışı: bu sarmalayıcı `{dll}` içindeki `{symbol}` simgesini '
                                f'`{convention}` çağrı kuralıyla, native dönüş türü `{result}` olacak şekilde çağırır. '
                                'Gerçek argüman sırası ve dönüş dönüşümü aşağıdaki gövdededir. '
                                'Dış fonksiyonun başarılı çalıştığı bu kayıttan çıkarılamaz.', '']
                if body:
                    catalog += ['Uygulama (wrapper parametrelerinin native çağrıya nasıl aktarıldığı):', '',
                                '```text', *body, '```', '']
            if row['category'] == 'library_declaration' and not comments:
                missing.append({'name': row['name'], 'source': source, 'line': number,
                                'gap': 'No adjacent prose explanation; inspect implementation and library manual in corpus'})
    catalog_path = output / 'DIL_API_KATALOGU.md'
    catalog_path.write_text('\n'.join(catalog), encoding='utf-8')
    # This is a reference corpus, not a frozen build tree. Other authorized
    # development continues while files are read. Preserve exactly what was
    # read and disclose subsequent changes rather than relabelling old text
    # with the new hash or claiming a globally atomic/current snapshot.
    changed_since_read = []
    for source, digest in snapshot.items():
        path = WORKSPACE / source
        observed = sha(path) if path.is_file() else None
        if observed != digest:
            changed_since_read.append({'source': source, 'exported_sha256': digest,
                                       'observed_at_seal_sha256': observed})
    changed_paths = {row['source'] for row in changed_since_read}
    for record in records:
        if record['source'] in changed_paths:
            record['validation']['source'] = 'read_snapshot_changed_before_seal'
        record['validation']['snapshot'] = 'per_file_read_not_atomic_build_tree'
    with (output / 'basvuru.jsonl').open('w', encoding='utf-8', newline='\n') as stream:
        for record in records:
            stream.write(json.dumps(record, ensure_ascii=False) + '\n')
    with (output / 'UXB_EGITIM_BASVURU_TAM.md').open('w', encoding='utf-8', newline='\n') as stream:
        stream.write('# Genişletilmiş uXBasic eğitim başvuru belgeleri\n\n'
                     'Bu paket dosya başına okuma anlık görüntüsüdür; tek atomik compiler/build snapshot değildir. '
                     f'Okumadan mühürleme kontrolüne kadar değişen kaynak: {len(changed_since_read)}. '
                     'Tam eski/yeni SHA listesi KAPSAM.json/changed_since_read alanındadır.\n\n' + guide.read_text(encoding='utf-8') + '\n\n')
        stream.write('\n'.join(catalog) + '\n\n')
        for record in records:
            stream.write(f"\n## {record['source']}:{record['start_line']}-{record['end_line']}\n\n")
            stream.write('Tür: ' + record['kind'] + '; öncelik: ' + record['authority'] +
                         '; SHA256: ' + record['source_sha256'] + '\n\n')
            stream.write('~~~~text\n' + record['text'] + '\n~~~~\n')
    dump(output / 'source_snapshot.json', snapshot)
    coverage = dict(schema='uxb.training_reference.v1', created_at=datetime.now(timezone.utc).isoformat(),
                    records=len(records), sources=len(snapshot), counts=dict(counts),
                    language_counts=language['counts'], tool_count=tools['count'],
                    tool_parse_errors=[{'path': r['path'], 'errors': r['errors']} for r in tools['records'] if r['errors']],
                    library_explanation_gaps=missing, omitted=omitted,
                    snapshot_policy='per-file read snapshot; not an atomic compiler build or a promise of latest source',
                    changed_since_read=changed_since_read,
                    limitations=['Document extraction reuses the existing context index: Markdown/text and extracted DOCX paragraph text; PDF/legacy DOC/ZIP contents are not extracted.',
                                 'Physical directory inventory is dated and is not a semantic review of every directory.',
                                 'Only the latest historical RAG data/context export is included; old embedding arrays and archived repetitions are preserved on disk but excluded from this text corpus.',
                                 'Generated map purposes and name-based call relations are drafts; library signatures do not prove exports, ABI, or successful execution.',
                                 'All runtime claims in source documents remain dated reports and were not reexecuted by this exporter.'],
                    policy='Reference corpus only; not SFT positive examples; no new runtime/GPU acceptance',
                    gpu_training_executed=False, existing_sft_datasets_replaced=False)
    dump(output / 'KAPSAM.json', coverage)
    # Payload hashes seal the exported text, not the later mutable source tree.
    payloads = ('UXB_EGITIM_BASVURU_TAM.md', 'DIL_API_KATALOGU.md', 'basvuru.jsonl',
                'source_snapshot.json', 'KAPSAM.json')
    manifest = {name: sha(output / name) for name in payloads}
    dump(output / 'SHA256.json', manifest)
    with zipfile.ZipFile(output / 'uxbasic_egitim_basvuru.zip', 'w', zipfile.ZIP_DEFLATED) as archive:
        for name in (*payloads, 'SHA256.json'):
            archive.write(output / name, name)
    coverage['zip_sha256'] = sha(output / 'uxbasic_egitim_basvuru.zip')
    print(json.dumps({k:v for k,v in coverage.items() if k not in ('library_explanation_gaps', 'omitted', 'tool_parse_errors')}, ensure_ascii=False, indent=2))


def build(compiler, report_dir=None, semantic_workers=1):
    CLOUD.mkdir(parents=True, exist_ok=True)
    evidence = Path(report_dir) if report_dir else ROOT / 'reports/knowledge_20261018'
    evidence.mkdir(parents=True, exist_ok=True)
    compiler = compiler.resolve()
    compiler_hash = sha(compiler)
    cache_path = evidence / 'semantic_checks.json'
    cache = json.loads(cache_path.read_text(encoding='utf-8')) if cache_path.exists() else {}
    snapshot, checks, counts, records = {}, {}, Counter(), []
    secret = re.compile(r'(?:sk-[A-Za-z0-9_-]{24,}|AIza[0-9A-Za-z_-]{30,}|ghp_[A-Za-z0-9]{25,}|gsk_[A-Za-z0-9]{25,})')
    kept_types = {'program', 'rutin_yaz', 'kural', 'dil_yasak'}

    def admit(row):
        kind = row.get('tur', '')
        if kind not in kept_types:
            counts['excluded:unverified_description_or_card'] += 1
            return
        source = row.get('kaynak', '').replace('\\', '/')
        path = WORKSPACE / source
        if not path.is_file():
            path = ROOT / source
        messages = row.get('messages', [])
        if len(messages) != 3 or [m.get('role') for m in messages] != ['system','user','assistant']:
            counts['excluded:invalid_messages'] += 1
            return
        if any(not isinstance(m.get('content'), str) or not m['content'].strip() for m in messages):
            counts['excluded:empty_message'] += 1
            return
        if secret.search(json.dumps(messages, ensure_ascii=False)):
            counts['excluded:credential_pattern'] += 1
            return
        if kind != 'dil_yasak' and not path.is_file():
            counts['excluded:missing_provenance'] += 1
            return
        if path.is_file():
            source = path.resolve().relative_to(WORKSPACE).as_posix()
            digest = snapshot.setdefault(source, sha(path))
            if row.get('source_sha256') and row['source_sha256'] != digest:
                raise RuntimeError('Stale generated source: ' + source)
        else:
            digest = None
        validation = {'source': 'current', 'runtime': 'not_claimed'}
        if kind in ('program', 'dil_ornek'):
            # BAS can be FreeBASIC or a library module; never label it a tested
            # uXBasic program merely because it occurs in a source directory.
            if path.suffix.lower() != '.uxb' or path.stat().st_size > 4000:
                counts['excluded:not_bounded_uxb_program'] += 1
                return
            source_text = path.read_text(encoding='utf-8', errors='replace')
            if re.search(r'(?im)^\s*(?:INCLUDE|IMPORT|LIBTYPE)\b|CALL\s*\(\s*(?:DLL|API)\b', source_text):
                counts['excluded:external_dependency_program'] += 1
                return
            key = compiler_hash + ':' + source + ':' + digest
            if key not in cache:
                try:
                    p = subprocess.run([str(compiler),'sem',str(path),'--out-root',str(evidence/'sem_build')],
                                       cwd=ROOT, capture_output=True, encoding='utf-8', errors='replace', timeout=25)
                    cache[key] = {'exit': p.returncode, 'detail': (p.stdout+'\n'+p.stderr)[-600:]}
                except subprocess.TimeoutExpired:
                    cache[key] = {'exit': -999, 'detail': 'semantic validation timeout'}
                dump(cache_path, cache)
            checks[source] = cache[key]
            if cache[key]['exit'] != 0:
                counts['excluded:semantic_rejection'] += 1
                return
            validation['semantic'] = 'passed'
        answer = messages[-1]['content']
        if kind == 'rutin_yaz' and re.search(r'\b(?:noop|dummy|placeholder|stub)\b', messages[1]['content'], re.I):
            counts['excluded:placeholder_routine'] += 1
            return
        records.append({'messages': [{'role':'system','content':SYSTEM}, messages[1], messages[2]],
                        'tur':kind,'kaynak':source,'source_sha256':digest,'validation':validation})

    input_rows = []
    for split in ('train', 'valid'):
        with (DATA / (split + '.jsonl')).open(encoding='utf-8') as stream:
            input_rows.extend(json.loads(line) for line in stream)
    pending={}
    for row in input_rows:
        if row.get('tur')!='program': continue
        path=WORKSPACE/row.get('kaynak','')
        if not path.is_file(): path=ROOT/row.get('kaynak','')
        if not path.is_file() or path.suffix.lower()!='.uxb' or path.stat().st_size>4000: continue
        if re.search(r'(?im)^\s*(?:INCLUDE|IMPORT|LIBTYPE)\b|CALL\s*\(\s*(?:DLL|API)\b',path.read_text(encoding='utf-8',errors='replace')): continue
        source=path.resolve().relative_to(WORKSPACE).as_posix()
        key=compiler_hash+':'+source+':'+sha(path)
        if key not in cache: pending[key]=path
    def precheck(item):
        key,path=item
        destination=evidence/'sem_build'/hashlib.sha256(key.encode()).hexdigest()[:16]
        try:
            result=subprocess.run([str(compiler),'sem',str(path),'--out-root',str(destination)],cwd=ROOT,capture_output=True,encoding='utf-8',errors='replace',timeout=25)
            return key,{'exit':result.returncode,'detail':(result.stdout+'\n'+result.stderr)[-600:]}
        except subprocess.TimeoutExpired:
            return key,{'exit':-999,'detail':'semantic validation timeout'}
    with ThreadPoolExecutor(max_workers=semantic_workers) as pool:
        futures=[pool.submit(precheck,item) for item in pending.items()]
        for i,future in enumerate(as_completed(futures),1):
            key,value=future.result(); cache[key]=value
            if i%20==0: dump(cache_path,cache)
            if i%100==0: print(f'Semantic validation {i}/{len(futures)}',flush=True)
    dump(cache_path,cache)
    for row in input_rows: admit(row)
    # Current V2 templates replace the old, stale rule book. Their status notes
    # remain in the response; a design target is never converted to support.
    for name in ('03_program_yapisi.md','11_nesne.md','23_kararlar.md'):
        path = ROOT/'tools/kitap/kilavuz_v2/sablon'/name
        source = path.relative_to(WORKSPACE).as_posix()
        snapshot[source] = sha(path)
        for part in re.split(r'(?m)(?=^#{2,4} )', path.read_text(encoding='utf-8')):
            if not 100 <= len(part) <= 16000 or '{{' in part:
                continue
            title = part.splitlines()[0].lstrip('# ')
            records.append({'messages':[{'role':'system','content':SYSTEM},
                            {'role':'user','content':f'Güncel uXBasic V2 kılavuzunda {title} bölümünü, mevcut durum ve uygulama hedeflerini ayırarak anlat.'},
                            {'role':'assistant','content':part}], 'tur':'hedef_tasarim','kaynak':source,
                            'source_sha256':snapshot[source],'validation':{'source':'current','runtime':'not_claimed'}})
    records.extend(current_reference_records(snapshot, counts, secret))
    # Connected components prevent leakage through the same file OR an identical
    # response reused under a different path. Split decisions are deterministic.
    parent = {}
    def find(x):
        parent.setdefault(x,x)
        if parent[x] != x:
            parent[x] = find(parent[x])
        return parent[x]
    def union(a,b):
        a,b = find(a),find(b)
        if a != b:
            parent[max(a,b)] = min(a,b)
    for r in records:
        response = hashlib.sha256(re.sub(r'\s+',' ',r['messages'][-1]['content']).strip().encode()).hexdigest()
        r['response_sha256'] = response
        union('source:'+r['kaynak'], 'response:'+response)
    essential = {find('source:'+r['kaynak']) for r in records
                 if r['tur'] in ('dil_yasak','kural','hedef_tasarim',DATED_REFERENCE_KIND)}
    splits = {'train':[], 'valid':[]}
    seen = set()
    for r in records:
        key = hashlib.sha256(json.dumps(r['messages'], ensure_ascii=False, sort_keys=True).encode()).hexdigest()
        if key in seen:
            counts['excluded:duplicate_conversation'] += 1
            continue
        seen.add(key)
        group = find('source:'+r['kaynak'])
        split = 'valid' if group not in essential and int(hashlib.sha256(group.encode()).hexdigest()[:8],16)%20 == 0 else 'train'
        r['group_id'] = hashlib.sha256(group.encode()).hexdigest()
        splits[split].append(r)
        counts[split+':'+r['tur']] += 1
    assert splits['train'] and splits['valid'], 'Empty training/validation split'
    for field in ('kaynak','response_sha256','group_id'):
        assert not {r[field] for r in splits['train']} & {r[field] for r in splits['valid']}, field+' leakage'
    for source,digest in snapshot.items():
        assert sha(WORKSPACE/source) == digest, 'Source changed during preparation: '+source
    for split,rows in splits.items():
        with (CLOUD/(split+'.jsonl')).open('w',encoding='utf-8',newline='\n') as f:
            for row in rows:
                f.write(json.dumps(row,ensure_ascii=False)+'\n')
    dump(CLOUD/'source_snapshot.json',snapshot)
    report = {'schema':'uxb.cloud_training.v2','created_at':datetime.now(timezone.utc).isoformat(),
              'compiler':str(compiler),'compiler_sha256':compiler_hash,'counts':dict(counts),
              'train':len(splits['train']),'valid':len(splits['valid']),
              'source_files':len({r['kaynak'] for values in splits.values() for r in values if (WORKSPACE/r['kaynak']).is_file()}),
              'audited_source_files':len(snapshot),
              'semantic_sources_checked':len(checks),'semantic_sources_passed':sum(c['exit']==0 for c in checks.values()),
              'semantic_workers':semantic_workers,
              'source_overlap':0,'response_overlap':0,'group_overlap':0,'gpu_training_executed':False,
              'files':{name:sha(CLOUD/name) for name in ('train.jsonl','valid.jsonl','source_snapshot.json')}}
    dump(CLOUD/'OZET.json',report)
    with zipfile.ZipFile(CLOUD/'egitim_bulut.zip','w',zipfile.ZIP_DEFLATED) as z:
        for name in ('train.jsonl','valid.jsonl','source_snapshot.json','OZET.json'):
            z.write(CLOUD/name,name)
    report['zip_sha256'] = sha(CLOUD/'egitim_bulut.zip')
    dump(evidence/'cloud_training.json',report)
    print(json.dumps({k:v for k,v in report.items() if k != 'files'},ensure_ascii=False,indent=2))

if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--compiler',type=Path)
    p.add_argument('--reference-only', action='store_true', help='Export source-traced education references; preserve existing SFT/model artifacts; no compiler/model execution')
    p.add_argument('--reference-output', type=Path, default=DATA/'basvuru', help='Reference artifact directory, under tekdosyaklsoru/egitim')
    p.add_argument('--inventory-dir', type=Path, default=ROOT/'reports/egitim_20261206', help='Current acceptance/tool inventory directory')
    p.add_argument('--report-dir',type=Path)
    p.add_argument('--semantic-workers',type=int,choices=range(1,5),default=1,
                   help='Concurrent semantic checks (default: 1 for background use).')
    args=p.parse_args()
    if args.reference_only:
        export_reference_package(args.reference_output, args.inventory_dir)
    else:
        if args.compiler is None:
            p.error('--compiler is required unless --reference-only is selected')
        build(args.compiler,args.report_dir,args.semantic_workers)
