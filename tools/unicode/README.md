# LEN(GRAPHEME, text)

The interpreters, Win64 runtime, JS and WASM use the same Unicode 17.0.0
extended grapheme cluster rules. Rebuild the compiler and native runtime
together. Older runtime libraries lack the new length entry points.

Place the following files from [Unicode 17.0.0](https://www.unicode.org/Public/17.0.0/ucd/)
in one directory, keeping their base names. See [LICENSE](LICENSE).

* auxiliary/GraphemeBreakProperty.txt
* auxiliary/GraphemeBreakTest.txt
* emoji/emoji-data.txt
* DerivedCoreProperties.txt

From the repository root, set UCD to this directory and run

```sh
python3 tools/unicode/grapheme.py "$UCD"
python3 tools/js_runtime/generate_js_runtime_fbs.py --root . --force
python3 tools/maintenance/uxb_wasm_value_runtime.py --root . --target value --force
```

The generator checks each input hash and tests individual break decisions
before emitting the tables. To test actual counts, set COMPILER to the
rebuilt compiler and OUT to a fresh output directory.

```sh
python3 tools/unicode/emit_conformance.py "$UCD" "$OUT/suites"
for group in text nul; do
    python3 tests/support/run_six_engine_parity.py --compiler "$COMPILER" \
      --suite "$OUT/suites/$group" --out "$OUT/$group" --exact-lines \
      --engines AST MIR AST-x64 MIR-x64 JS WASM || exit 1
done
```

The 692 ordinary sequences and 74 containing U+0000 run separately to
detect truncation of strings containing embedded zero bytes.
