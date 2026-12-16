import sys, shutil; sys.path.insert(0,'.')
from lib import *
import os
R=os.environ.get('R','work'); P1A=os.environ.get('P1A','1')=='1'; shutil.rmtree(R, ignore_errors=True); shutil.copytree('orig', R)
# kaynaklari uretilmis .fbs'ten geri kur (kaynak dosyalar S-737'yi kaybetmisti)
t,_=read(f'{R}/src/codegen/js/runtime/js_runtime_embedded_generated.fbs'); write(f'{R}/runtime/js/common/ux_runtime_core.js', rev_embed(t), True)
t,_=read(f'{R}/src/codegen/wasm/runtime/wasm_value_runtime_generated.fbs'); write(f'{R}/runtime/wasm/ux_value_runtime.js', rev_embed(t), False)
VAL_JS = Path('/home/claude/gen/uxbval.js').read_text().strip('\n')
old_js_case = '''        case "VAL": {
          const text = String(a[0] ?? '').replace(/^[ \\t\\n\\r\\v\\f]+/, '');
          if (text[0] === '&') {
            const base = { h: 16, o: 8, b: 2 }[(text[1] || '').toLowerCase()];
            if (!base) return 0;
            let acc = 0n;
            for (let i = 2; i < text.length; i++) {
              const digit = '0123456789abcdef'.indexOf(text[i].toLowerCase());
              if (digit < 0 || digit >= base) break;
              acc = (acc * BigInt(base) + BigInt(digit)) & 0xFFFFFFFFFFFFFFFFn;
            }
            return Number(BigInt.asIntN(64, acc));
          }
          const found = /^[+-]?(?:\\d+\\.?\\d*|\\.\\d+)(?:[eEdD][+-]?\\d+)?/.exec(text);
          return found ? Number(found[0].replace(/[dD]/, 'e')) : 0;
        }
'''
ind = lambda s,n: '\n'.join((' '*n+l) if l else l for l in s.split('\n'))
hdr = '// TIP-P0 (D1+D8): VAL hic rakam yoksa NaN; &H/&O/&B 64 bit isaretli; 0x/0o/0b (rakam yoksa ondalik yola duser).\n// native uxb_val_parse ve C referansi (tests/claude_val_ref_20261117) ile 220041 girdide bit esit.\n'
edit(R,'runtime/js/common/ux_runtime_core.js',[
 (old_js_case, '        case "VAL": return uxbVal(a[0]);\n'),
] + ([('    if (Number.isNaN(value)) return "nan";\n    if (!Number.isFinite(value)) return value < 0 ? "-inf" : "inf";\n',
  '    if (Number.isNaN(value)) return "NAN";\n    if (!Number.isFinite(value)) return value < 0 ? "-INF" : "INF";\n')] if P1A else []) + [
 ('  const formatNumber = (value) => formatSignificantNumber(value, 16);\n',
  ind(hdr+VAL_JS,2)+'\n\n  const formatNumber = (value) => formatSignificantNumber(value, 16);\n'),
])
old_w = old_js_case.replace('        case "VAL": {','    case 33: {').replace("String(a[0] ?? '')","String(text(a))").replace('const text =','const source =').replace('text[0]','source[0]').replace('text[1]','source[1]').replace('text.length','source.length').replace('text[i]','source[i]').replace('.exec(text)','.exec(source)')
old_w = '\n'.join(l[4:] if l.startswith('        ') else l for l in old_w.split('\n'))
edit(R,'runtime/wasm/ux_value_runtime.js',[
 (old_w, '    case 33: return uxbVal(text(a));\n'),
] + ([('    if (Number.isNaN(value)) return "nan";\n    if (!Number.isFinite(value)) return value < 0 ? "-inf" : "inf";\n',
  '    if (Number.isNaN(value)) return "NAN";\n    if (!Number.isFinite(value)) return value < 0 ? "-INF" : "INF";\n')] if P1A else []) + [
 ('// Included inside the generated WASM host closure.', hdr+VAL_JS+'\n\n// Included inside the generated WASM host closure.'),
])
gen_js(R); gen_wasm(R)
# native: dunku P0 dosyasi + yazdirma metni
shutil.copy('/mnt/user-data/outputs/p0/uxb_runtime_mir.cpp', f'{R}/native/uxb_runtime/uxb_runtime_mir.cpp')
if P1A: edit(R,'native/uxb_runtime/uxb_runtime_mir.cpp',[
 ('    if (std::isnan(value)) return "nan";\n    if (std::isinf(value)) return value < 0 ? "-inf" : "inf";\n',
  '    if (std::isnan(value)) return "NAN";\n    if (std::isinf(value)) return value < 0 ? "-INF" : "INF";\n'),
 ('"inf" / "-inf" / "nan", and','"INF" / "-INF" / "NAN" (K-A), and')])
shutil.copy('/mnt/user-data/outputs/p0/uxb_val_text.fbs', f'{R}/src/common/uxb_val_text.fbs')
if P1A: edit(R,'src/common/float_text.fbs',[
 ('            If Left(s, 1) = "-" Then Return "-inf"\n            Return "inf"\n        End If\n        Return "nan"\n',
  '            If Left(s, 1) = "-" Then Return "-INF"\n            Return "INF"\n        End If\n        Return "NAN"\n'),
 ('''    ' S-691: the UCRT spells them "inf", "-inf", "nan" and "-nan(ind)" (no '#'); every engine prints inf / -inf / nan.
    Dim lowerText As String = LCase(s)
    If InStr(lowerText, "nan") > 0 Then Return "nan"
    If InStr(lowerText, "inf") > 0 Then Return IIf(Left(s, 1) = "-", "-inf", "inf")
''','''    ' S-691: the UCRT spells them "inf", "-inf", "nan" and "-nan(ind)" (no '#').
    ' TIP-P1a (K-A): every engine prints NAN / INF / -INF -- the same spelling as the NAN / INF keywords.
    Dim lowerText As String = LCase(s)
    If InStr(lowerText, "nan") > 0 Then Return "NAN"
    If InStr(lowerText, "inf") > 0 Then Return IIf(Left(s, 1) = "-", "-INF", "INF")
'''),
 ('''infinities
' and NaN read "inf", "-inf", "nan";''','''infinities
' and NaN read "INF", "-INF", "NAN" (K-A);'''),
])
print('ok')
