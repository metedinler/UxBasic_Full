# uXBasic

[Türkçe](README.tr.md) · version **0.2.0** (see `VERSION.json`)

uXBasic is a modern, statically typed BASIC dialect and compiler for Windows x64, written mainly in FreeBASIC with small C/C++ helper DLLs. One source program can run in an interpreter or be compiled to a native executable, JavaScript or WebAssembly, and every route is expected to print the same result.

```basic
TYPE Point
    X AS I32
    Y AS I32
END TYPE

FUNCTION Sum(p AS Point) AS I32
    RETURN p.X + p.Y
END FUNCTION

DIM p AS Point
p.X = 3 : p.Y = 4
PRINT Sum(p)
```

## Execution routes

| Route | Command | What it does |
|---|---|---|
| AST interpreter | `uxb run prog.uxb` | Walks the syntax tree (fastest start, reference behaviour) |
| MIR interpreter | `uxb run prog.uxb -e mir` | Runs the typed intermediate representation (MIR) |
| Native x64 | `uxb bld prog.uxb -o prog.exe --run` | MIR → NASM → linked Windows x64 executable |
| JavaScript | `uxb js prog.uxb -o prog.js` | MIR → JavaScript (Node.js or browser) |
| WebAssembly | `uxb wasm prog.uxb -o prog.wasm` | MIR → WAT → WASM |

MIR is the common middle layer: the native, JavaScript and WebAssembly back ends are all generated from MIR. The legacy AST-x64 code generator is kept for comparison (`-x ast`).

Inspection verbs show every stage: `pp` (preprocessor), `lex`, `par`, `ast`, `sem`, `hir`, `mir` — for example `uxb mir prog.uxb --dump mir`. Run `uxb hlp --all` for every option.

Not implemented yet (exit code 30): `fmt`, `doc`, `rel`. The 32-bit x86 target was retired.

## Language overview

- Explicit sized types: `I8 I16 I32 I64 U8 … U64 F32 F64 F80`, `BOOLEAN`, `STRING`, `WSTRING`; conversions are written as `I32(x)`, `F64(x)` …
- `TYPE`, `UNION`, `ENUM`, `CLASS` with inheritance, interfaces, properties and operators
- Arrays with real bounds, `REF TO` array references, `PTR TO` typed pointers
- `LIST`, `DICT`, `SET` collections and `FOR EACH`
- `TRY / CATCH / FINALLY`, routine contracts (`REQUIRES`, `ENSURES`, `OLD`, `RESULT`)
- Tasks: `SPAWN`, `AWAIT`, `TASKGROUP`, `LOCK`, `ATOMIC`, `MUTEX`
- `DATA / READ / RESTORE` with labels, a full preprocessor (`#DEFINE`, `#IF`, `#INCLUDE` …)
- Foreign function interface (`DECLARE … LIB`) and a library system of wrapped C/C++ libraries

The full language definition and the design documents live in `doc/` and `docs/` (summary index: `docs/BELGE_OZETLERI.md`).

## Build

Requirements: Windows 10/11 x64, FreeBASIC 1.10.1 (64 bit) — bundled under `tools/`, NASM and a MinGW-w64 toolchain for native executables, Node.js for the JavaScript/WebAssembly tests.

```powershell
pwsh -NoProfile -File tools/claude/uxb_build.ps1 -Name my_build    # -> bin\uxb_my_build.exe
pwsh -NoProfile -File tools/uxb_arac_bul.ps1                       # find external tools, write config/uxb_araclar.json
```

The compiler has no hard-coded tool paths. External tools are located through `config/uxb_araclar.json` (written by `tools/uxb_arac_bul.ps1`) or environment variables such as `UXB_HOME`, `UXB_CC`, `UXB_ASM`.

## Tests

```powershell
pwsh -NoProfile -File tests/uxb_test.ps1 -KatalogYenile             # rebuild the test catalogue (tests/TEST_KATALOGU.md)
pwsh -NoProfile -File tests/uxb_test.ps1 -Uxb bin\uxb.exe -Paket 'r2_*' -Paralel 4
pwsh -NoProfile -File tests/kv_kapanis/run_kv_kapanis_tests.ps1 -Uxb bin\uxb.exe -Paralel 4
```

Each package has positive and negative cases with expected output files. `kv_kapanis` runs every program on all six routes (AST, MIR, native x64, legacy AST-x64, JavaScript, WebAssembly) and compares the output.

## Project status

uXBasic is under active development (version 0.x: the language surface may still change). Open issues are tracked in `ai_koordinasyon/SORUN_TAKIP.md`; version history is in `VERSION.json`.

## License

uXBasic is released under the **uXBasic Source-Available License 1.0** (`LICENSE.md`, Turkish: `LICENSE-TR.md`). It allows free personal, educational and scientific use. Commercial use and publishing modified versions require written permission. Third-party components keep their own licenses (`THIRD_PARTY_NOTICES.md`).

## Sponsorship

If uXBasic is useful to you, you can support its development. Sponsorship, commercial licensing and permission requests are handled through the official repository: <https://github.com/metedinler/uXBasic>. What a sponsorship includes is stated in a separate written agreement (see section 3 of the license).
