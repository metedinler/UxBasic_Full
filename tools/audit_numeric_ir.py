"""Scan tracked source files for regressions in numeric AST and MIR dispatch."""
from collections import Counter
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
EXTENSIONS = {'.bas', '.fbs', '.bi', '.uxbh', '.uxmh', '.uxb', '.js', '.c', '.h', '.cpp', '.py', '.ps1', '.sh'}
# Match decisions, excluding assignments in the body of a one-line If.
TAG = r'(?:[A-Z0-9_]+_(?:STMT|EXPR|DECL)|(?:GENERIC|TYPE)_(?:PARAM|ARG)|MIR_[A-Z0-9_]+|WHILE_WEND|(?:DO|LOOP)_(?:WHILE|UNTIL)|ANDALSO|ORELSE|&&|\|\|)'
CASE = re.compile(r'^case\s+(?:"[^"]+"\s*,\s*)*"' + TAG + '"', re.I)
COMPARE = re.compile(r'(?:<>|=)\s*"(' + TAG + ')"', re.I)
BRANCH = re.compile(r'^(?:if|elseif|while|do while|return)\s+', re.I)
RECORD = re.compile(r'\b(?:ASTNode|ASTPool|MIRIRInstruction|UXBMIRInstructionRecord|UXB_OPID_\w+|UXB_AST_KIND_\w+)\b', re.I)


# Only names in the catalogs identify compiler dispatch. Similar prefixes
# occur in layer labels, artifact names and source metadata.
def names_in(relative):
    return set(re.findall(r'"([^"\n]+)"', (ROOT / relative).read_text(encoding='utf-8')))


AST = names_in('src/parser/ast_kind_table.fbs') | names_in('src/parser/ast_legacy_keys.bi')
OPS = names_in('src/mir/mir_opcode_catalog.bi') | names_in('src/mir/op_legacy_keys.bi')
FIELD = re.compile(r'(?:\.|->)(kind|opcode|op)\)*\s*(?:=|<>)\s*"([^"]+)"', re.I)


CHILD_LOOKUP = re.compile(
    r'\b\w*(?:FirstChildByKind|FindChildByKind)(?:CI)?\s*\([^"\n]*?,\s*"([^"]+)"\s*\)', re.I)


LEGACY_KIND = re.compile(
    r'\bcase\s+ASTK_|\b\w*ChildByKind\s*\([^"\n]*?,\s*ASTK_|(?:<>|=)\s*ASTK_', re.I)


# Recovering an ID via an AST or MIR spelling property adds a lookup to every visit.
RELOOKUP = re.compile(
    r'\bUXB(?:AstExactKind|ExactOpcode)Id\(\s*(?:(?:UCase|Trim|X64Upper|SemTnUp)\(\s*)*'
    r'[\w.]+(?:\([\w.()]+\))?(?:\.|->)(?:kind|op|opcode)\s*\)', re.I)


def inspect(name, text):
    # Join FreeBASIC continuations without changing the first line number.
    pending = ''
    for number, line in enumerate(text.splitlines(), 1):
        if not pending:
            start = number
        line = pending + line.strip()
        if line.endswith(' _'):
            pending = line[:-1]
            continue
        pending = ''
        if not line or line.startswith("'"):
            continue
        branch = re.split(r'\s+then\b', line, maxsplit=1, flags=re.I)[0]
        # Round-trip tests intentionally exercise the public spelling API.
        if name.startswith('src/') and 'exact' in line.lower():
            for lookup in RELOOKUP.finditer(line):
                yield 'dispatch', f'{name}:{start}: {lookup.group()}'
        if name.startswith('src/') and 'childbykind' in line.lower():
            if any(k.strip().upper() in AST for k in CHILD_LOOKUP.findall(line)):
                yield 'dispatch', f'{name}:{start}: {line[:180]}'
        if name.startswith('src/') and 'astk_' in branch.lower():
            if (BRANCH.match(branch) or re.match(r'^case\s+', branch, re.I)) and LEGACY_KIND.search(branch):
                yield 'dispatch', f'{name}:{start}: {branch[:180]}'
            elif 'childbykind' in branch.lower() and LEGACY_KIND.search(branch):
                yield 'dispatch', f'{name}:{start}: {branch[:180]}'
        if CASE.match(line):
            tags = re.findall(r'"(\w+)"', branch.split(':', 1)[0])
        elif BRANCH.match(branch) or re.search(r'\bIIf\s*\(', branch, re.I):
            tags = COMPARE.findall(branch)
            for field, key in FIELD.findall(branch):
                if field.lower() == 'kind' and '.nodes(' not in branch.lower():
                    continue  # other records include tokens and ABI fields
                if key in (AST if field.lower() == 'kind' else OPS):
                    tags.append(key)
        else:
            continue
        if tags:
            category = 'dispatch' if any(k in AST or k in OPS for k in tags) else 'review'
            # Keep the reviewed boundaries visible. The parser for source
            # metadata consumes text and the round-trip test asserts its output.
            if name.endswith('/mir_instruction_record.fbs') and ': sourceTag = UXB_SOURCE_' in line:
                category = 'metadata'
            elif name.endswith('/parser_expr.fbs') and re.fullmatch(
                    r'If tk\.(?:tokKind = TOK_OPERATOR|kind = "OP") And tk\.lexeme = "(?:&&|\|\|)"', branch, re.I):
                category = 'source-token'
            elif name == 'src/surface/uxb_surface_registry.fbs' and line.startswith('Case "AND", "ANDALSO", "ORELSE",'):
                category = 'source-keyword'
            elif name == 'tests/compiler_consolidation/numeric_ir.bas' and ('canonical.opcode <>' in line or 'a.op <>' in line):
                category = 'roundtrip'
            yield category, f'{name}:{start}: {branch[:180]}'


# Candidates for review, not proof of a dispatch violation. A local may be
# reassigned, or may need its original spelling for diagnostics as well.
LOCAL_KIND = re.compile(
    r'\b(\w+)(?:\s+As\s+String)?\s*=\s*(?:(?:UCase|Trim|X64Upper)\(\s*)*'
    r'(?:Step3NodeKind\(|(?:\w+\.ast\.nodes\([^)]*\)|\w+)\.kind\b)', re.I)
LOCAL_ID = re.compile(r'\bUXBAstExactKindId\(\s*(\w+)\s*\)', re.I)


def indirect_lookups(name, text):
    origins = {}
    for number, line in enumerate(text.splitlines(), 1):
        code = line.split("'", 1)[0]
        if re.match(r'^\s*end\s+(function|sub|property)\b', code, re.I):
            origins.clear()
        if match := LOCAL_KIND.search(code):
            origins[match[1].lower()] = number
        for key in sorted(set(LOCAL_ID.findall(code))):
            if key.lower() in origins:
                yield 'indirect', f'{name}:{number}: {key} from line {origins[key.lower()]}'


def main():
    from hashlib import sha256
    frozen = {}
    if '--archive-baseline' in sys.argv:
        for line in (ROOT / 'tools/numeric_ir_archive.sha256').read_text().splitlines():
            digest, name = line.split('  ', 1)
            if not name.startswith('tests/'):
                raise ValueError(name)
            frozen[name] = digest
    counts = Counter()
    matches = []
    raw = subprocess.check_output(['git', 'ls-files', '-z'], cwd=ROOT)
    for name in raw.decode().split('\0'):
        if not name:
            continue
        counts['tracked'] += 1
        path = ROOT / name
        if path.is_symlink() or not path.is_file():
            counts['non_regular'] += 1
            continue
        data = path.read_bytes()
        if data.startswith((b'\xff\xfe', b'\xfe\xff')):
            text = data.decode('utf-16', errors='replace')
        elif b'\x00' in data and path.suffix.lower() not in EXTENSIONS:
            counts['binary'] += 1
            continue
        else:
            text = data.decode('utf-8-sig', errors='replace')
        counts['text'] += 1
        if RECORD.search(text):
            counts['record_references'] += 1
        if path.suffix.lower() in EXTENSIONS:
            counts['source'] += 1
        if path.suffix.lower() in {'.bas', '.fbs', '.bi'}:
            counts['freebasic'] += 1
            archived = False
            if name in frozen:
                archived = sha256(data.replace(b'\r\n', b'\n')).hexdigest() == frozen.pop(name)
                if not archived:
                    matches.append(('dispatch', name + ': archive checksum changed'))
            for category, location in inspect(name, text):
                matches.append(('archive' if archived and category == 'dispatch' else category, location))
            if '--indirect' in sys.argv and name.startswith('src/'):
                matches.extend(indirect_lookups(name, text))
    matches.extend(("dispatch", name + ": missing archive file") for name in frozen)
    totals = Counter(category for category, _ in matches)
    print(dict(counts), 'dispatch', totals['dispatch'], 'archive', totals['archive'], 'other', len(matches) - totals['dispatch'] - totals['archive'])
    if '--indirect' in sys.argv:
        print('indirect', totals['indirect'])
    for category, location in matches:
        print(category, location)
    return int(bool(totals['dispatch']) and '--strict' in sys.argv)


if __name__ == '__main__':
    sys.exit(main())
