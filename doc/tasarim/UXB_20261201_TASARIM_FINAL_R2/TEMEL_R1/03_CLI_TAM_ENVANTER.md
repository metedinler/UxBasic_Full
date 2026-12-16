# CLI ve araç yüzeyi — kaynak envanteri

`src/cli/cli_registry_adim41.fbs` kayıtları, kaynak satırıyla. Sayaç fonksiyonu 171, indeksler 0..171; 172 dolu kayıt ayrıştırıldı. `isRemoved` ve metinler statik kayıt; yardım/parse/dispatch gerçek eşliği test edilecek. Kaldırılmış Türkçe alias ve x86 için kayıt bulunması yeniden etkinleştirme yetkisi vermez.

| ID | Uzun | Kısa | Değer | Dosya | Katman | Ext | Kaynak status | Removed | Satır | Hedef |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | --format-check | fmt | 0 | 0 | CLI / Genel | yok / parametre | Canonical/korunacak | 0 | 55 | Mevcut registry; route, exit ve artifact testi |
| 1 | --help | hlp | 0 | 0 | CLI / Genel | yok / parametre | Canonical/korunacak | 0 | 66 | Mevcut registry; route, exit ve artifact testi |
| 2 | --version | ver | 0 | 0 | CLI / Genel | yok / parametre | Canonical/korunacak | 0 | 77 | Mevcut registry; route, exit ve artifact testi |
| 3 | --target | tgt | 1 | 0 | CLI / Genel | yok / parametre | Canonical/korunacak | 0 | 88 | Mevcut registry; route, exit ve artifact testi |
| 4 | --stop-after | stp | 1 | 0 | CLI / Genel | yok / parametre | Canonical/korunacak | 0 | 99 | Mevcut registry; route, exit ve artifact testi |
| 5 | --json-out | jsn | 1 | 1 | Web / JS / WASM | .json | Canonical/korunacak | 0 | 110 | Mevcut registry; route, exit ve artifact testi |
| 6 | --diag-format | dgf | 1 | 0 | CLI / Genel | yok / parametre | Canonical/korunacak | 0 | 121 | Mevcut registry; route, exit ve artifact testi |
| 7 | --error-limit | erl | 1 | 0 | CLI / Genel | yok / parametre | Canonical/korunacak | 0 | 132 | Mevcut registry; route, exit ve artifact testi |
| 8 | --emit-nasm | ens | 0 | 0 | Native backend | yok / parametre | Canonical/korunacak | 0 | 143 | Mevcut registry; route, exit ve artifact testi |
| 9 | --emit-js | ejs | 0 | 0 | Web / JS / WASM | yok / parametre | Canonical/korunacak | 0 | 154 | Mevcut registry; route, exit ve artifact testi |
| 10 | --emit-wat | ewt | 0 | 0 | Web / JS / WASM | yok / parametre | Canonical/korunacak | 0 | 165 | Mevcut registry; route, exit ve artifact testi |
| 11 | --emit-wasm | ewm | 0 | 0 | Web / JS / WASM | yok / parametre | Canonical/korunacak | 0 | 176 | Mevcut registry; route, exit ve artifact testi |
| 12 | --dump-ast | das | 0 | 0 | AST | yok / parametre | Canonical/korunacak | 0 | 187 | Mevcut registry; route, exit ve artifact testi |
| 13 | --dump-mir | dmi | 0 | 0 | MIR | yok / parametre | Canonical/korunacak | 0 | 198 | Mevcut registry; route, exit ve artifact testi |
| 14 | --strict | str | 0 | 0 | CLI / Genel | yok / parametre | Canonical/korunacak | 0 | 209 | Mevcut registry; route, exit ve artifact testi |
| 15 | --time-passes | tim | 0 | 0 | CLI / Genel | yok / parametre | Canonical/korunacak | 0 | 220 | Mevcut registry; route, exit ve artifact testi |
| 16 | --debug-token-dump | tdp | 0 | 0 | Lexer / Preprocessor | yok / parametre | Canonical/korunacak | 0 | 231 | Mevcut registry; route, exit ve artifact testi |
| 17 | --token-json-out | tkj | 1 | 1 | Lexer / Preprocessor | .json | Legacy/uyum: canonical --tokens-json-out | 0 | 242 | Mevcut registry; route, exit ve artifact testi |
| 18 | --parse-only | par | 0 | 0 | CLI / Genel | yok / parametre | Canonical/korunacak | 0 | 253 | Mevcut registry; route, exit ve artifact testi |
| 19 | --parser-json-out | pjo | 1 | 1 | Parser | .json | Canonical/korunacak | 0 | 264 | Mevcut registry; route, exit ve artifact testi |
| 20 | --ast-contract-check | acc | 0 | 0 | AST | yok / parametre | Canonical/korunacak | 0 | 275 | Mevcut registry; route, exit ve artifact testi |
| 21 | --ast-json-out | ajo | 1 | 1 | AST | .json | Canonical/korunacak | 0 | 286 | Mevcut registry; route, exit ve artifact testi |
| 22 | --semantic | sem | 0 | 0 | Semantic / HIR / Type | yok / parametre | Canonical/korunacak | 0 | 297 | Mevcut registry; route, exit ve artifact testi |
| 23 | --semantic-json-out | sjo | 1 | 1 | Semantic / HIR / Type | .json | Canonical/korunacak | 0 | 308 | Mevcut registry; route, exit ve artifact testi |
| 24 | --hir-json-out | hjo | 1 | 1 | Semantic / HIR / Type | .json | Canonical/korunacak | 0 | 319 | Mevcut registry; route, exit ve artifact testi |
| 25 | --mir-verify | mvf | 0 | 0 | MIR | yok / parametre | Canonical/korunacak | 0 | 330 | Mevcut registry; route, exit ve artifact testi |
| 26 | --codegen-source | cgs | 1 | 0 | CLI / Genel | .c/.cpp/.asm/.js/.wat | Canonical/korunacak | 0 | 341 | Mevcut registry; route, exit ve artifact testi |
| 27 | --mir-full-json-out | mfj | 1 | 1 | MIR | .json | Canonical/korunacak | 0 | 352 | Mevcut registry; route, exit ve artifact testi |
| 28 | --execmem | exm | 0 | 0 | Runtime / Interpreter | yok / parametre | Canonical/korunacak | 0 | 363 | Mevcut registry; route, exit ve artifact testi |
| 29 | --interpreter-backend | ibk | 1 | 0 | Runtime / Interpreter | yok / parametre | Canonical/korunacak | 0 | 374 | Mevcut registry; route, exit ve artifact testi |
| 30 | --run-report-json-out | rrj | 1 | 1 | Web / JS / WASM | .json | Canonical/korunacak | 0 | 385 | Mevcut registry; route, exit ve artifact testi |
| 31 | --emit-x64-nasm | x6e | 0 | 0 | Native backend | yok / parametre | Canonical/korunacak | 0 | 396 | Mevcut registry; route, exit ve artifact testi |
| 32 | --emit-x64-nasm-out | x6o | 1 | 1 | Native backend | .asm/.nasm | Canonical/korunacak | 0 | 407 | Mevcut registry; route, exit ve artifact testi |
| 33 | --x64-codegen-policy-json-out | x6p | 1 | 1 | Native backend | .json | Canonical/korunacak | 0 | 418 | Mevcut registry; route, exit ve artifact testi |
| 34 | --emit-x86 | x86 | 0 | 0 | Native backend (retired) | yok / parametre | Emekli - x86 kod uretimi kaldirildi, x64 kullanin | 1 | 429 | Emekli/reddedilen; kaynak ile F30/S-666/ADIM44 uzlaştır |
| 35 | --backend-report-json-out | brj | 1 | 1 | Web / JS / WASM | .json | Canonical/korunacak | 0 | 440 | Mevcut registry; route, exit ve artifact testi |
| 36 | --js-out | jso | 1 | 1 | Web / JS / WASM | .js | Canonical/korunacak | 0 | 451 | Mevcut registry; route, exit ve artifact testi |
| 37 | --wasm-wat-out | wto | 1 | 1 | Web / JS / WASM | .wat | Canonical/korunacak | 0 | 462 | Mevcut registry; route, exit ve artifact testi |
| 38 | --build-x64 | bx6 | 0 | 0 | Native backend | yok / parametre | Canonical/korunacak | 0 | 473 | Mevcut registry; route, exit ve artifact testi |
| 39 | --build-x64-out | bxo | 1 | 1 | Native backend | .exe | Canonical/korunacak | 0 | 484 | Mevcut registry; route, exit ve artifact testi |
| 40 | --validate-all | val | 0 | 0 | Tooling / VSCode / Gate | yok / parametre | Canonical/korunacak | 0 | 495 | Mevcut registry; route, exit ve artifact testi |
| 41 | --validate-all-report-json-out | vaj | 1 | 1 | Web / JS / WASM | .json | Canonical/korunacak | 0 | 506 | Mevcut registry; route, exit ve artifact testi |
| 42 | --source-map | smp | 0 | 0 | Tooling / VSCode / Gate | yok / parametre | Canonical/korunacak | 0 | 517 | Mevcut registry; route, exit ve artifact testi |
| 43 | --source-map-json-out | smj | 1 | 1 | Web / JS / WASM | .json | Canonical/korunacak | 0 | 528 | Mevcut registry; route, exit ve artifact testi |
| 44 | --doc | doc | 0 | 0 | Tooling / VSCode / Gate | yok / parametre | Canonical/korunacak | 0 | 539 | Mevcut registry; route, exit ve artifact testi |
| 45 | --doc-json-out | djo | 1 | 1 | Web / JS / WASM | .json | Canonical/korunacak | 0 | 550 | Mevcut registry; route, exit ve artifact testi |
| 46 | --release-gate | rel | 0 | 0 | Tooling / VSCode / Gate | yok / parametre | Canonical/korunacak | 0 | 561 | Mevcut registry; route, exit ve artifact testi |
| 47 | --release-json-out | rjo | 1 | 1 | Web / JS / WASM | .json | Canonical/korunacak | 0 | 572 | Mevcut registry; route, exit ve artifact testi |
| 48 | --tokens-json-out | tjs | 1 | 1 | Lexer / Preprocessor | .json | Canonical/korunacak | 0 | 583 | Mevcut registry; route, exit ve artifact testi |
| 49 | --lexer-diagnostics-json-out | ldj | 1 | 1 | Lexer / Preprocessor | .json | Canonical/korunacak | 0 | 594 | Mevcut registry; route, exit ve artifact testi |
| 50 | --preprocessed-out | pre | 1 | 1 | Lexer / Preprocessor | .bas/.uxb | Canonical/korunacak | 0 | 605 | Mevcut registry; route, exit ve artifact testi |
| 51 | --parser-diagnostics-json-out | pdj | 1 | 1 | Parser | .json | Canonical/korunacak | 0 | 616 | Mevcut registry; route, exit ve artifact testi |
| 52 | --symbol-table-json-out | syj | 1 | 1 | Semantic / HIR / Type | .json | Canonical/korunacak | 0 | 627 | Mevcut registry; route, exit ve artifact testi |
| 53 | --type-table-json-out | tyj | 1 | 1 | Semantic / HIR / Type | .json | Canonical/korunacak | 0 | 638 | Mevcut registry; route, exit ve artifact testi |
| 54 | --layout-report-json-out | lrj | 1 | 1 | Semantic / HIR / Type | .json | Canonical/korunacak | 0 | 649 | Mevcut registry; route, exit ve artifact testi |
| 55 | --hir-inventory-json-out | hij | 1 | 1 | Semantic / HIR / Type | .json | Canonical/korunacak | 0 | 660 | Mevcut registry; route, exit ve artifact testi |
| 56 | --semantic-diagnostics-json-out | sdj | 1 | 1 | Semantic / HIR / Type | .json | Canonical/korunacak | 0 | 671 | Mevcut registry; route, exit ve artifact testi |
| 57 | --mir-opt-report-json-out | mor | 1 | 1 | MIR | .json | Canonical/korunacak | 0 | 682 | Mevcut registry; route, exit ve artifact testi |
| 58 | --stdout-out | sto | 1 | 1 | Runtime / Interpreter | .txt | Canonical/korunacak | 0 | 693 | Mevcut registry; route, exit ve artifact testi |
| 59 | --stderr-out | ste | 1 | 1 | Runtime / Interpreter | .txt | Canonical/korunacak | 0 | 704 | Mevcut registry; route, exit ve artifact testi |
| 60 | --runtime-trace-json-out | rtj | 1 | 1 | Web / JS / WASM | .json | Canonical/korunacak | 0 | 715 | Mevcut registry; route, exit ve artifact testi |
| 61 | --wat-out | wat | 1 | 1 | Web / JS / WASM | .wat | Canonical/korunacak | 0 | 726 | Mevcut registry; route, exit ve artifact testi |
| 62 | --wasm-out | wsm | 1 | 1 | Web / JS / WASM | .wasm | Canonical/korunacak | 0 | 737 | Mevcut registry; route, exit ve artifact testi |
| 63 | --html-out | htm | 1 | 1 | Web / JS / WASM | .html | Canonical/korunacak | 0 | 748 | Mevcut registry; route, exit ve artifact testi |
| 64 | --manifest-out | man | 1 | 1 | Web / JS / WASM | .json | Canonical/korunacak | 0 | 759 | Mevcut registry; route, exit ve artifact testi |
| 65 | --debug | dbg | 0 | 0 | CLI / Genel | yok / parametre | Canonical/korunacak | 0 | 770 | Mevcut registry; route, exit ve artifact testi |
| 66 | --ayikla | ayk | 0 | 0 | CLI / Genel | yok / parametre | KALDIR: İngilizce karşılığı --debug | 1 | 781 | Emekli/reddedilen; kaynak ile F30/S-666/ADIM44 uzlaştır |
| 67 | --quiet | qui | 0 | 0 | CLI / Genel | yok / parametre | Canonical/korunacak | 0 | 792 | Mevcut registry; route, exit ve artifact testi |
| 68 | --sessiz | sez | 0 | 0 | CLI / Genel | yok / parametre | KALDIR: İngilizce karşılığı --quiet | 1 | 803 | Emekli/reddedilen; kaynak ile F30/S-666/ADIM44 uzlaştır |
| 69 | --trace | trc | 0 | 0 | Tooling / VSCode / Gate | yok / parametre | Canonical/korunacak | 0 | 814 | Mevcut registry; route, exit ve artifact testi |
| 70 | --log-out | log | 1 | 1 | Tooling / VSCode / Gate | .log | Canonical/korunacak | 0 | 825 | Mevcut registry; route, exit ve artifact testi |
| 71 | --debug-log-out | dlo | 1 | 1 | Tooling / VSCode / Gate | .log | Canonical/korunacak | 0 | 836 | Mevcut registry; route, exit ve artifact testi |
| 72 | --message-lang | mlg | 1 | 0 | CLI / Genel | yok / parametre | Canonical/korunacak | 0 | 847 | Mevcut registry; route, exit ve artifact testi |
| 73 | --language | lng | 1 | 0 | CLI / Genel | yok / parametre | Canonical/korunacak | 0 | 858 | Mevcut registry; route, exit ve artifact testi |
| 74 | --session-live-json-out | slj | 1 | 1 | Web / JS / WASM | .json | Canonical/korunacak | 0 | 869 | Mevcut registry; route, exit ve artifact testi |
| 75 | --layer-timing-json-out | ltj | 1 | 1 | Web / JS / WASM | .json | Canonical/korunacak | 0 | 880 | Mevcut registry; route, exit ve artifact testi |
| 76 | --hook-trace | htr | 0 | 0 | Tooling / VSCode / Gate | yok / parametre | Canonical/korunacak | 0 | 891 | Mevcut registry; route, exit ve artifact testi |
| 77 | --trace-json | tjx | 0 | 1 | Web / JS / WASM | .json | Canonical/korunacak | 0 | 902 | Mevcut registry; route, exit ve artifact testi |
| 78 | --semantik | smt | 0 | 0 | Semantic / HIR / Type | yok / parametre | KALDIR: İngilizce karşılığı --semantic | 1 | 913 | Emekli/reddedilen; kaynak ile F30/S-666/ADIM44 uzlaştır |
| 79 | --interop | ino | 0 | 0 | CLI / Genel | yok / parametre | Canonical/korunacak | 0 | 924 | Mevcut registry; route, exit ve artifact testi |
| 80 | --x64gen | x6g | 0 | 0 | Native backend | yok / parametre | Legacy/uyum: canonical --emit-x64-nasm / --emit-x64-nasm-out | 0 | 935 | Mevcut registry; route, exit ve artifact testi |
| 81 | --target-x86 | tx6 | 0 | 0 | Native backend (retired) | yok / parametre | Emekli - x86 kod uretimi kaldirildi, x64 kullanin | 1 | 946 | Emekli/reddedilen; kaynak ile F30/S-666/ADIM44 uzlaştır |
| 82 | --codegen | cod | 0 | 0 | CLI / Genel | yok / parametre | Canonical/korunacak | 0 | 957 | Mevcut registry; route, exit ve artifact testi |
| 83 | --x64 | x64 | 0 | 0 | Native backend | yok / parametre | Canonical/korunacak | 0 | 968 | Mevcut registry; route, exit ve artifact testi |
| 84 | --target-js | tgj | 0 | 0 | Web / JS / WASM | yok / parametre | Canonical/korunacak | 0 | 979 | Mevcut registry; route, exit ve artifact testi |
| 85 | --target-browser | tbr | 0 | 0 | Web / JS / WASM | yok / parametre | Canonical/korunacak | 0 | 990 | Mevcut registry; route, exit ve artifact testi |
| 86 | --x64gen-out | xgo | 1 | 1 | Native backend | .asm/.nasm | Legacy/uyum: canonical --emit-x64-nasm / --emit-x64-nasm-out | 0 | 1001 | Mevcut registry; route, exit ve artifact testi |
| 87 | --ir-json-out | irj | 1 | 1 | Web / JS / WASM | .json | Canonical/korunacak | 0 | 1012 | Mevcut registry; route, exit ve artifact testi |
| 88 | --inventory-json-out | inv | 1 | 1 | Web / JS / WASM | .json | Canonical/korunacak | 0 | 1023 | Mevcut registry; route, exit ve artifact testi |
| 89 | --pipeline-json-out | pij | 1 | 1 | Web / JS / WASM | .json | Canonical/korunacak | 0 | 1034 | Mevcut registry; route, exit ve artifact testi |
| 90 | --mir-pipeline-json-out | mpj | 1 | 1 | MIR | .json | Canonical/korunacak | 0 | 1045 | Mevcut registry; route, exit ve artifact testi |
| 91 | --mir-opcodes-json-out | opj | 1 | 1 | MIR | .json | Canonical/korunacak | 0 | 1056 | Mevcut registry; route, exit ve artifact testi |
| 92 | --mir-surface-json-out | msj | 1 | 1 | MIR | .json | Canonical/korunacak | 0 | 1067 | Mevcut registry; route, exit ve artifact testi |
| 93 | --mir-module-json-out | mmj | 1 | 1 | MIR | .json | Canonical/korunacak | 0 | 1078 | Mevcut registry; route, exit ve artifact testi |
| 94 | --mir-json-out | mij | 1 | 1 | MIR | .json | Canonical/korunacak | 0 | 1089 | Mevcut registry; route, exit ve artifact testi |
| 95 | --ast-contract-json-out | acj | 1 | 1 | AST | .json | Canonical/korunacak | 0 | 1100 | Mevcut registry; route, exit ve artifact testi |
| 96 | --ast-contract-report-json-out | arj | 1 | 1 | AST | .json | Canonical/korunacak | 0 | 1111 | Mevcut registry; route, exit ve artifact testi |
| 97 | --ast-contract-matrix-out | acm | 1 | 1 | AST | .csv/.json | Canonical/korunacak | 0 | 1122 | Mevcut registry; route, exit ve artifact testi |
| 98 | --artifact-report-json-out | afj | 1 | 1 | Web / JS / WASM | .json | Canonical/korunacak | 0 | 1133 | Mevcut registry; route, exit ve artifact testi |
| 99 | --mir-verify-json-out | mvj | 1 | 1 | MIR | .json | Canonical/korunacak | 0 | 1144 | Mevcut registry; route, exit ve artifact testi |
| 100 | --enable-mir-x64 | mx6 | 0 | 0 | MIR | yok / parametre | Deprecated alias / geriye uyum | 0 | 1155 | Mevcut registry; route, exit ve artifact testi |
| 101 | --enable-extfp-runtime | xfp | 0 | 0 | Runtime / Interpreter | yok / parametre | Canonical/korunacak | 0 | 1166 | Mevcut registry; route, exit ve artifact testi |
| 102 | --extfp-strict | xfs | 0 | 0 | CLI / Genel | yok / parametre | Canonical/korunacak | 0 | 1177 | Mevcut registry; route, exit ve artifact testi |
| 103 | --extfp-diagnostics | xfd | 0 | 0 | CLI / Genel | yok / parametre | Canonical/korunacak | 0 | 1188 | Mevcut registry; route, exit ve artifact testi |
| 104 | --extfp-runtime-dir | xfr | 1 | 0 | Runtime / Interpreter | yok / parametre | Canonical/korunacak | 0 | 1199 | Mevcut registry; route, exit ve artifact testi |
| 105 | --extfp-policy-json-out | xfj | 1 | 1 | Web / JS / WASM | .json | Canonical/korunacak | 0 | 1210 | Mevcut registry; route, exit ve artifact testi |
| 106 | --console-mode | con | 1 | 0 | Runtime / Interpreter | yok / parametre | Canonical/korunacak | 0 | 1221 | Mevcut registry; route, exit ve artifact testi |
| 107 | --program-output-out | poo | 1 | 1 | Runtime / Interpreter | .txt | Canonical/korunacak | 0 | 1232 | Mevcut registry; route, exit ve artifact testi |
| 108 | --program-output-json-out | poj | 1 | 1 | Web / JS / WASM | .json | Canonical/korunacak | 0 | 1243 | Mevcut registry; route, exit ve artifact testi |
| 109 | --final-screen-json-out | fsj | 1 | 1 | Web / JS / WASM | .json | Canonical/korunacak | 0 | 1254 | Mevcut registry; route, exit ve artifact testi |
| 110 | --target-wat | twg | 0 | 0 | Web / JS / WASM | yok / parametre | Canonical/korunacak | 0 | 1265 | Mevcut registry; route, exit ve artifact testi |
| 111 | --target-wasm | twm | 0 | 0 | Web / JS / WASM | yok / parametre | Canonical/korunacak | 0 | 1276 | Mevcut registry; route, exit ve artifact testi |
| 112 | --emit-browser | ebr | 0 | 0 | Web / JS / WASM | yok / parametre | Canonical/korunacak | 0 | 1287 | Mevcut registry; route, exit ve artifact testi |
| 113 | --validate-all-fail-fast | vff | 0 | 0 | AST | yok / parametre | Canonical/korunacak | 0 | 1298 | Mevcut registry; route, exit ve artifact testi |
| 114 | --extract-src | esr | 0 | 0 | CLI / Genel | yok / parametre | Canonical/korunacak | 0 | 1309 | Mevcut registry; route, exit ve artifact testi |
| 115 | --adim25-27-close-gate | a25 | 0 | 0 | CLI / Genel | yok / parametre | Canonical/korunacak | 0 | 1320 | Mevcut registry; route, exit ve artifact testi |
| 116 | --adim25-26-27-close-gate | a27 | 0 | 0 | CLI / Genel | yok / parametre | Canonical/korunacak | 0 | 1331 | Mevcut registry; route, exit ve artifact testi |
| 117 | --wat2wasm | w2w | 0 | 0 | Web / JS / WASM | yok / parametre | Canonical/korunacak | 0 | 1342 | Mevcut registry; route, exit ve artifact testi |
| 118 | --source | src | 1 | 0 | CLI / Genel | yok / parametre | Canonical/korunacak | 0 | 1353 | Mevcut registry; route, exit ve artifact testi |
| 119 | --artifact-root | art | 1 | 0 | Build output root | klasor | Canonical/korunacak | 0 | 1364 | Mevcut registry; route, exit ve artifact testi |
| 120 | --active-bind-plan-json-out | b00 | 1 | 1 | Web / JS / WASM | .json | Canonical/korunacak | 0 | 1375 | Mevcut registry; route, exit ve artifact testi |
| 121 | --active-bind-plan-txt-out | b01 | 1 | 1 | Artifact / JSON | .txt | Canonical/korunacak | 0 | 1386 | Mevcut registry; route, exit ve artifact testi |
| 122 | --all-diagnostics-json-out | b02 | 1 | 1 | Web / JS / WASM | .json | Canonical/korunacak | 0 | 1397 | Mevcut registry; route, exit ve artifact testi |
| 123 | --ast-exec-result-json-out | b03 | 1 | 1 | AST | .json | Canonical/korunacak | 0 | 1408 | Mevcut registry; route, exit ve artifact testi |
| 124 | --ast-live-json-out | b04 | 1 | 1 | AST | .json | Canonical/korunacak | 0 | 1419 | Mevcut registry; route, exit ve artifact testi |
| 125 | --ast-program-output-out | b05 | 1 | 1 | AST | .txt | Canonical/korunacak | 0 | 1430 | Mevcut registry; route, exit ve artifact testi |
| 126 | --ast-stderr-out | b06 | 1 | 1 | AST | .txt | Canonical/korunacak | 0 | 1441 | Mevcut registry; route, exit ve artifact testi |
| 127 | --ast-stdout-out | b07 | 1 | 1 | AST | .txt | Canonical/korunacak | 0 | 1452 | Mevcut registry; route, exit ve artifact testi |
| 128 | --backend-matrix-json-out | b08 | 1 | 1 | Web / JS / WASM | .json | Canonical/korunacak | 0 | 1463 | Mevcut registry; route, exit ve artifact testi |
| 129 | --browser-index-out | b09 | 1 | 1 | Web / JS / WASM | yok / parametre | Canonical/korunacak | 0 | 1474 | Mevcut registry; route, exit ve artifact testi |
| 130 | --canonical-mir-json-out | b10 | 1 | 1 | MIR | .json | Canonical/korunacak | 0 | 1485 | Mevcut registry; route, exit ve artifact testi |
| 131 | --error-language-file | b11 | 1 | 0 | Diagnostics | yok / parametre | Canonical/korunacak | 0 | 1496 | Mevcut registry; route, exit ve artifact testi |
| 132 | --error-log-out | b12 | 1 | 1 | Diagnostics | yok / parametre | Canonical/korunacak | 0 | 1507 | Mevcut registry; route, exit ve artifact testi |
| 133 | --error-summary-json-out | b13 | 1 | 1 | Web / JS / WASM | .json | Canonical/korunacak | 0 | 1518 | Mevcut registry; route, exit ve artifact testi |
| 134 | --error-to-terminal | b14 | 0 | 0 | Diagnostics | yok / parametre | Canonical/korunacak | 0 | 1529 | Mevcut registry; route, exit ve artifact testi |
| 135 | --interpreter-compare-json-out | b15 | 1 | 1 | Runtime / Interpreter | .json | Canonical/korunacak | 0 | 1540 | Mevcut registry; route, exit ve artifact testi |
| 136 | --js-report-json-out | b16 | 1 | 1 | Web / JS / WASM | .json | Canonical/korunacak | 0 | 1551 | Mevcut registry; route, exit ve artifact testi |
| 137 | --mir-exec-result-json-out | b17 | 1 | 1 | MIR | .json | Canonical/korunacak | 0 | 1562 | Mevcut registry; route, exit ve artifact testi |
| 138 | --mir-live-json-out | b18 | 1 | 1 | MIR | .json | Canonical/korunacak | 0 | 1573 | Mevcut registry; route, exit ve artifact testi |
| 139 | --mir-program-output-out | b19 | 1 | 1 | MIR | .txt | Canonical/korunacak | 0 | 1584 | Mevcut registry; route, exit ve artifact testi |
| 140 | --mir-stderr-out | b20 | 1 | 1 | MIR | .txt | Canonical/korunacak | 0 | 1595 | Mevcut registry; route, exit ve artifact testi |
| 141 | --mir-stdout-out | b21 | 1 | 1 | MIR | .txt | Canonical/korunacak | 0 | 1606 | Mevcut registry; route, exit ve artifact testi |
| 142 | --mir-verify-canonical-json-out | b22 | 1 | 1 | MIR | .json | Canonical/korunacak | 0 | 1617 | Mevcut registry; route, exit ve artifact testi |
| 143 | --mir-verify-semantic-json-out | b23 | 1 | 1 | MIR | .json | Canonical/korunacak | 0 | 1628 | Mevcut registry; route, exit ve artifact testi |
| 144 | --mir-x64-required-opcode-gate-json-out | b24 | 1 | 1 | MIR | .json | Canonical/korunacak | 0 | 1639 | Mevcut registry; route, exit ve artifact testi |
| 145 | --original-source-out | b25 | 1 | 1 | CLI / Genel | yok / parametre | Canonical/korunacak | 0 | 1650 | Mevcut registry; route, exit ve artifact testi |
| 146 | --parser-ast-json-out | b26 | 1 | 1 | AST | .json | Canonical/korunacak | 0 | 1661 | Mevcut registry; route, exit ve artifact testi |
| 147 | --parser-surface-contract-json-out | b27 | 1 | 1 | Web / JS / WASM | .json | Canonical/korunacak | 0 | 1672 | Mevcut registry; route, exit ve artifact testi |
| 148 | --preprocess-result-json-out | b29 | 1 | 1 | Web / JS / WASM | .json | Canonical/korunacak | 0 | 1683 | Mevcut registry; route, exit ve artifact testi |
| 149 | --run-id | b31 | 1 | 0 | Artifact / JSON | yok / parametre | Canonical/korunacak | 0 | 1694 | Mevcut registry; route, exit ve artifact testi |
| 150 | --run-manifest-json-out | b32 | 1 | 1 | Web / JS / WASM | .json | Canonical/korunacak | 0 | 1705 | Mevcut registry; route, exit ve artifact testi |
| 151 | --runtime-route-matrix-json-out | b33 | 1 | 1 | Runtime / Interpreter | .json | Canonical/korunacak | 0 | 1716 | Mevcut registry; route, exit ve artifact testi |
| 152 | --semantic-enums-json-out | b34 | 1 | 1 | Semantic / Type | .json | Canonical/korunacak | 0 | 1727 | Mevcut registry; route, exit ve artifact testi |
| 153 | --semantic-layouts-json-out | b35 | 1 | 1 | Semantic / Type | .json | Canonical/korunacak | 0 | 1738 | Mevcut registry; route, exit ve artifact testi |
| 154 | --semantic-mir-json-out | b36 | 1 | 1 | MIR | .json | Canonical/korunacak | 0 | 1749 | Mevcut registry; route, exit ve artifact testi |
| 155 | --semantic-types-json-out | b37 | 1 | 1 | Semantic / Type | .json | Canonical/korunacak | 0 | 1760 | Mevcut registry; route, exit ve artifact testi |
| 156 | --type-cast-report-json-out | b38 | 1 | 1 | AST | .json | Canonical/korunacak | 0 | 1771 | Mevcut registry; route, exit ve artifact testi |
| 157 | --vscode-diagnostics-json-out | b39 | 1 | 1 | Web / JS / WASM | .json | Canonical/korunacak | 0 | 1782 | Mevcut registry; route, exit ve artifact testi |
| 158 | --wasm-report-json-out | b40 | 1 | 1 | Web / JS / WASM | .json | Canonical/korunacak | 0 | 1793 | Mevcut registry; route, exit ve artifact testi |
| 159 | --x64-ast-report-json-out | b41 | 1 | 1 | AST | .json | Canonical/korunacak | 0 | 1804 | Mevcut registry; route, exit ve artifact testi |
| 160 | --x64-mir-report-json-out | b42 | 1 | 1 | MIR | .json | Canonical/korunacak | 0 | 1815 | Mevcut registry; route, exit ve artifact testi |
| 161 | --x64-mode | b43 | 1 | 0 | Native backend | yok / parametre | Canonical/korunacak | 0 | 1826 | Mevcut registry; route, exit ve artifact testi |
| 162 | -elf | b44 | 1 | 0 | CLI / Genel | yok / parametre | Canonical/korunacak | 0 | 1837 | Mevcut registry; route, exit ve artifact testi |
| 163 | -elo | b45 | 1 | 0 | CLI / Genel | yok / parametre | Canonical/korunacak | 0 | 1848 | Mevcut registry; route, exit ve artifact testi |
| 164 | -ett | b46 | 0 | 0 | CLI / Genel | yok / parametre | Canonical/korunacak | 0 | 1859 | Mevcut registry; route, exit ve artifact testi |
| 165 | -s | b47 | 1 | 0 | CLI / Genel | yok / parametre | Canonical/korunacak | 0 | 1870 | Mevcut registry; route, exit ve artifact testi |
| 166 | --type-infer-report-csv-out | tir | 1 | 1 | Type Binding | .csv | Canonical/korunacak | 0 | 1881 | Mevcut registry; route, exit ve artifact testi |
| 167 | --js-runtime-out | jrt | 1 | 1 | Web / JS / WASM | .js | Canonical/korunacak | 0 | 1892 | Mevcut registry; route, exit ve artifact testi |
| 168 | --out-root | ort | 1 | 0 | Build output root | klasor | Canonical/korunacak | 0 | 1904 | Mevcut registry; route, exit ve artifact testi |
| 169 | --virtual | vrt | 1 | 0 | Runtime / VIRTUAL bellek | yok / parametre | Canonical/korunacak | 0 | 1916 | Mevcut registry; route, exit ve artifact testi |
| 170 | --max-steps | mst | 1 | 0 | Runtime / yorumlayici calisma butcesi | yok / parametre | Canonical/korunacak | 0 | 1928 | Mevcut registry; route, exit ve artifact testi |
| 171 | --task-workers | tw | 1 | 0 | Native x64 / gorev calisma zamani (S-030 K4) | yok / parametre | Canonical/korunacak | 0 | 1940 | Mevcut registry; route, exit ve artifact testi |

## Kaynak route tablosu

```freebasic
#ifndef UXB_CLI_ROUTE_MATRIX_FBS
#define UXB_CLI_ROUTE_MATRIX_FBS

#include once "cli_args.fbs"
#include once "cli_help.fbs"

Function UXBCliRouteMatrixCsv() As String
    Dim s As String
    s = "verb,target,legacy_flags,json_field,description" & Chr(10)
    s &= "lex,,--debug-token-dump,--token-json-out,lexer token dump" & Chr(10)
    s &= "par,,--parse-only,--parser-json-out,parser route" & Chr(10)
    s &= "ast,,--ast-contract-check,--ast-json-out,AST contract/json" & Chr(10)
    s &= "sem,,--semantic,--semantic-json-out,semantic pass" & Chr(10)
    s &= "hir,,--semantic,--hir-json-out,HIR inventory" & Chr(10)
    s &= "mir,,--mir-verify,--mir-full-json-out,MIR build/verify" & Chr(10)
    s &= "int,,--execmem --interpreter-backend AST,--run-report-json-out,AST-compatible interpreter; MIR is explicit via mir or --interpreter-backend MIR" & Chr(10)
    s &= "x64,x64,--emit-x64-nasm,--x64-codegen-policy-json-out,x64 NASM backend" & Chr(10)
    s &= "x86,x86_retired,--emit-x86,--backend-report-json-out,x86 backend (EMEKLI - CLI_TARGET_RETIRED doner, x64 kullanin)" & Chr(10)
    s &= "jsw,js,--emit-js,--backend-report-json-out,JS backend" & Chr(10)
    s &= "wat,wat,--emit-wat,--backend-report-json-out,WAT backend" & Chr(10)
    s &= "bld,x64,--build-x64,,x64 build" & Chr(10)
    s &= "run,,--execmem,,run program" & Chr(10)
    s &= "chk,,--validate-all,--validate-all-report-json-out,all validation gates" & Chr(10)
    s &= "fmt,,--format-check,,format check" & Chr(10)
    s &= "map,,--source-map,--source-map-json-out,source map" & Chr(10)
    s &= "doc,,--doc,--doc-json-out,docs" & Chr(10)
    s &= "rel,,--release-gate,--release-json-out,release gate" & Chr(10)
    s &= "mtx,,--emit-surface-matrices,,export all surface backend matrices" & Chr(10)
    s &= "hlp,,--help,,help" & Chr(10)
    s &= "ver,,--version,,version" & Chr(10)
    Return s
End Function

Function UXBCliWriteRouteMatrix(ByRef outPath As String, ByRef errText As String) As Integer
    Return UXBCliWriteTextFile(outPath, UXBCliRouteMatrixCsv(), errText)
End Function

#endif

```

## D30-21 ek CLI hedefleri (mevcut uygulama kanıtı yok)

`uxb info --contract`, `uxb info --capabilities --json`, `uxb chk kaynak.uxb --alloc-report`, `--effect-report`; aynı registry, tek JSON şeması, desteklenmeyen seçenek açık ret; yeni bağımsız CLI parser yok.

## Özgün örnek ve doğrulama açıklamaları

Tam alanlar `03_CLI_TAM_ENVANTER.tsv` dosyasındadır. Bunlar kaynak registry metinleridir, yeni yürütme kanıtı değildir.

| Seçenek | Kaynak örneği | Kaynak doğrulama sözleşmesi |
| --- | --- | --- |
| --format-check | rapor/exit-code | Exit code, stdout/stderr ve ilgili rapor dosyası doğrulanacak. |
| --help | rapor/exit-code | Exit code, stdout/stderr ve ilgili rapor dosyası doğrulanacak. |
| --version | rapor/exit-code | Exit code, stdout/stderr ve ilgili rapor dosyası doğrulanacak. |
| --target | rapor/exit-code | Exit code, stdout/stderr ve ilgili rapor dosyası doğrulanacak. |
| --stop-after | rapor/exit-code | Exit code, stdout/stderr ve ilgili rapor dosyası doğrulanacak. |
| --json-out | out/json_out.json | Dosya oluşacak, JSON parse edilecek, schema/status alanı olacak, placeholder yasak. |
| --diag-format | rapor/exit-code | Exit code, stdout/stderr ve ilgili rapor dosyası doğrulanacak. |
| --error-limit | rapor/exit-code | Exit code, stdout/stderr ve ilgili rapor dosyası doğrulanacak. |
| --emit-nasm | rapor/exit-code | Exit code, stdout/stderr ve ilgili rapor dosyası doğrulanacak. |
| --emit-js | rapor/exit-code | Exit code, stdout/stderr ve ilgili rapor dosyası doğrulanacak. |
| --emit-wat | rapor/exit-code | Exit code, stdout/stderr ve ilgili rapor dosyası doğrulanacak. |
| --emit-wasm | rapor/exit-code | Exit code, stdout/stderr ve ilgili rapor dosyası doğrulanacak. |
| --dump-ast | rapor/exit-code | Exit code, stdout/stderr ve ilgili rapor dosyası doğrulanacak. |
| --dump-mir | rapor/exit-code | Exit code, stdout/stderr ve ilgili rapor dosyası doğrulanacak. |
| --strict | rapor/exit-code | Exit code, stdout/stderr ve ilgili rapor dosyası doğrulanacak. |
| --time-passes | rapor/exit-code | Exit code, stdout/stderr ve ilgili rapor dosyası doğrulanacak. |
| --debug-token-dump | rapor/exit-code | Exit code, stdout/stderr ve ilgili rapor dosyası doğrulanacak. |
| --token-json-out | out/token_json_out.json | Dosya oluşacak, JSON parse edilecek, schema/status alanı olacak, placeholder yasak. |
| --parse-only | rapor/exit-code | Exit code, stdout/stderr ve ilgili rapor dosyası doğrulanacak. |
| --parser-json-out | out/parser_json_out.json | Dosya oluşacak, JSON parse edilecek, schema/status alanı olacak, placeholder yasak. |
| --ast-contract-check | rapor/exit-code | Exit code, stdout/stderr ve ilgili rapor dosyası doğrulanacak. |
| --ast-json-out | out/ast_json_out.json | Dosya oluşacak, JSON parse edilecek, schema/status alanı olacak, placeholder yasak. |
| --semantic | rapor/exit-code | Exit code, stdout/stderr ve ilgili rapor dosyası doğrulanacak. |
| --semantic-json-out | out/semantic_json_out.json | Dosya oluşacak, JSON parse edilecek, schema/status alanı olacak, placeholder yasak. |
| --hir-json-out | out/hir_json_out.json | Dosya oluşacak, JSON parse edilecek, schema/status alanı olacak, placeholder yasak. |
| --mir-verify | rapor/exit-code | Exit code, stdout/stderr ve ilgili rapor dosyası doğrulanacak. |
| --codegen-source | out/codegen_source.txt | Exit code, stdout/stderr ve ilgili rapor dosyası doğrulanacak. |
| --mir-full-json-out | out/mir_full_json_out.json | Dosya oluşacak, JSON parse edilecek, schema/status alanı olacak, placeholder yasak. |
| --execmem | rapor/exit-code | Exit code, stdout/stderr ve ilgili rapor dosyası doğrulanacak. |
| --interpreter-backend | rapor/exit-code | Exit code, stdout/stderr ve ilgili rapor dosyası doğrulanacak. |
| --run-report-json-out | out/run_report_json_out.json | Dosya oluşacak, JSON parse edilecek, schema/status alanı olacak, placeholder yasak. |
| --emit-x64-nasm | rapor/exit-code | Exit code, stdout/stderr ve ilgili rapor dosyası doğrulanacak. |
| --emit-x64-nasm-out | out/emit_x64_nasm_out.asm | ASM/NASM oluşacak; hedef ve symbol raporuyla eşleşecek. |
| --x64-codegen-policy-json-out | out/x64_codegen_policy_json_out.json | Dosya oluşacak, JSON parse edilecek, schema/status alanı olacak, placeholder yasak. |
| --emit-x86 | rapor/exit-code | Kullanildiginda CLI_TARGET_RETIRED hatasi doner; artik build zincirinde dogrulanmaz. |
| --backend-report-json-out | out/backend_report_json_out.json | Dosya oluşacak, JSON parse edilecek, schema/status alanı olacak, placeholder yasak. |
| --js-out | out/js_out.js | .js artifact oluşacak; boş/placeholder olmayacak; path manifest ile uyumlu olacak. |
| --wasm-wat-out | out/wasm_wat_out.wat | .wat artifact oluşacak; boş/placeholder olmayacak; path manifest ile uyumlu olacak. |
| --build-x64 | rapor/exit-code | Exit code, stdout/stderr ve ilgili rapor dosyası doğrulanacak. |
| --build-x64-out | out/build_x64_out.exe | Exe path üretilecek; build report exit code ile bağlanacak. |
| --validate-all | rapor/exit-code | Exit code, stdout/stderr ve ilgili rapor dosyası doğrulanacak. |
| --validate-all-report-json-out | out/validate_all_report_json_out.json | Dosya oluşacak, JSON parse edilecek, schema/status alanı olacak, placeholder yasak. |
| --source-map | rapor/exit-code | Exit code, stdout/stderr ve ilgili rapor dosyası doğrulanacak. |
| --source-map-json-out | out/source_map_json_out.json | Dosya oluşacak, JSON parse edilecek, schema/status alanı olacak, placeholder yasak. |
| --doc | rapor/exit-code | Exit code, stdout/stderr ve ilgili rapor dosyası doğrulanacak. |
| --doc-json-out | out/doc_json_out.json | Dosya oluşacak, JSON parse edilecek, schema/status alanı olacak, placeholder yasak. |
| --release-gate | rapor/exit-code | Exit code, stdout/stderr ve ilgili rapor dosyası doğrulanacak. |
| --release-json-out | out/release_json_out.json | Dosya oluşacak, JSON parse edilecek, schema/status alanı olacak, placeholder yasak. |
| --tokens-json-out | out/tokens_json_out.json | Dosya oluşacak, JSON parse edilecek, schema/status alanı olacak, placeholder yasak. |
| --lexer-diagnostics-json-out | out/lexer_diagnostics_json_out.json | Dosya oluşacak, JSON parse edilecek, schema/status alanı olacak, placeholder yasak. |
| --preprocessed-out | out/preprocessed_out.uxb | Preprocessed source oluşacak; %% meta komut sızmayacak. |
| --parser-diagnostics-json-out | out/parser_diagnostics_json_out.json | Dosya oluşacak, JSON parse edilecek, schema/status alanı olacak, placeholder yasak. |
| --symbol-table-json-out | out/symbol_table_json_out.json | Dosya oluşacak, JSON parse edilecek, schema/status alanı olacak, placeholder yasak. |
| --type-table-json-out | out/type_table_json_out.json | Dosya oluşacak, JSON parse edilecek, schema/status alanı olacak, placeholder yasak. |
| --layout-report-json-out | out/layout_report_json_out.json | Dosya oluşacak, JSON parse edilecek, schema/status alanı olacak, placeholder yasak. |
| --hir-inventory-json-out | out/hir_inventory_json_out.json | Dosya oluşacak, JSON parse edilecek, schema/status alanı olacak, placeholder yasak. |
| --semantic-diagnostics-json-out | out/semantic_diagnostics_json_out.json | Dosya oluşacak, JSON parse edilecek, schema/status alanı olacak, placeholder yasak. |
| --mir-opt-report-json-out | out/mir_opt_report_json_out.json | Dosya oluşacak, JSON parse edilecek, schema/status alanı olacak, placeholder yasak. |
| --stdout-out | out/stdout_out.txt | Dosya oluşacak, UTF-8 metin, boş değil; hata varsa exit code tutarlı. |
| --stderr-out | out/stderr_out.txt | Dosya oluşacak, UTF-8 metin, boş değil; hata varsa exit code tutarlı. |
| --runtime-trace-json-out | out/runtime_trace_json_out.json | Dosya oluşacak, JSON parse edilecek, schema/status alanı olacak, placeholder yasak. |
| --wat-out | out/wat_out.wat | .wat artifact oluşacak; boş/placeholder olmayacak; path manifest ile uyumlu olacak. |
| --wasm-out | out/wasm_out.wasm | .wasm artifact oluşacak; boş/placeholder olmayacak; path manifest ile uyumlu olacak. |
| --html-out | out/html_out.html | .html artifact oluşacak; boş/placeholder olmayacak; path manifest ile uyumlu olacak. |
| --manifest-out | out/manifest_out.json | Dosya oluşacak, JSON parse edilecek, schema/status alanı olacak, placeholder yasak. |
| --debug | rapor/exit-code | Exit code, stdout/stderr ve ilgili rapor dosyası doğrulanacak. |
| --ayikla | - | CLI bu seçeneği reddetmeli; önerilen İngilizce komutu mesajda göstermeli. |
| --quiet | rapor/exit-code | Exit code, stdout/stderr ve ilgili rapor dosyası doğrulanacak. |
| --sessiz | - | CLI bu seçeneği reddetmeli; önerilen İngilizce komutu mesajda göstermeli. |
| --trace | rapor/exit-code | Exit code, stdout/stderr ve ilgili rapor dosyası doğrulanacak. |
| --log-out | out/log_out.log | Dosya oluşacak, UTF-8 metin, boş değil; hata varsa exit code tutarlı. |
| --debug-log-out | out/debug_log_out.log | Dosya oluşacak, UTF-8 metin, boş değil; hata varsa exit code tutarlı. |
| --message-lang | rapor/exit-code | Exit code, stdout/stderr ve ilgili rapor dosyası doğrulanacak. |
| --language | rapor/exit-code | Exit code, stdout/stderr ve ilgili rapor dosyası doğrulanacak. |
| --session-live-json-out | out/session_live_json_out.json | Dosya oluşacak, JSON parse edilecek, schema/status alanı olacak, placeholder yasak. |
| --layer-timing-json-out | out/layer_timing_json_out.json | Dosya oluşacak, JSON parse edilecek, schema/status alanı olacak, placeholder yasak. |
| --hook-trace | rapor/exit-code | Exit code, stdout/stderr ve ilgili rapor dosyası doğrulanacak. |
| --trace-json | out/trace_json.json | Dosya oluşacak, JSON parse edilecek, schema/status alanı olacak, placeholder yasak. |
| --semantik | - | CLI bu seçeneği reddetmeli; önerilen İngilizce komutu mesajda göstermeli. |
| --interop | rapor/exit-code | Exit code, stdout/stderr ve ilgili rapor dosyası doğrulanacak. |
| --x64gen | rapor/exit-code | Exit code, stdout/stderr ve ilgili rapor dosyası doğrulanacak. |
| --target-x86 | rapor/exit-code | Kullanildiginda CLI_TARGET_RETIRED hatasi doner; artik build zincirinde dogrulanmaz. |
| --codegen | rapor/exit-code | Exit code, stdout/stderr ve ilgili rapor dosyası doğrulanacak. |
| --x64 | rapor/exit-code | Exit code, stdout/stderr ve ilgili rapor dosyası doğrulanacak. |
| --target-js | rapor/exit-code | Exit code, stdout/stderr ve ilgili rapor dosyası doğrulanacak. |
| --target-browser | rapor/exit-code | Exit code, stdout/stderr ve ilgili rapor dosyası doğrulanacak. |
| --x64gen-out | out/x64gen_out.asm | ASM/NASM oluşacak; hedef ve symbol raporuyla eşleşecek. |
| --ir-json-out | out/ir_json_out.json | Dosya oluşacak, JSON parse edilecek, schema/status alanı olacak, placeholder yasak. |
| --inventory-json-out | out/inventory_json_out.json | Dosya oluşacak, JSON parse edilecek, schema/status alanı olacak, placeholder yasak. |
| --pipeline-json-out | out/pipeline_json_out.json | Dosya oluşacak, JSON parse edilecek, schema/status alanı olacak, placeholder yasak. |
| --mir-pipeline-json-out | out/mir_pipeline_json_out.json | Dosya oluşacak, JSON parse edilecek, schema/status alanı olacak, placeholder yasak. |
| --mir-opcodes-json-out | out/mir_opcodes_json_out.json | Dosya oluşacak, JSON parse edilecek, schema/status alanı olacak, placeholder yasak. |
| --mir-surface-json-out | out/mir_surface_json_out.json | Dosya oluşacak, JSON parse edilecek, schema/status alanı olacak, placeholder yasak. |
| --mir-module-json-out | out/mir_module_json_out.json | Dosya oluşacak, JSON parse edilecek, schema/status alanı olacak, placeholder yasak. |
| --mir-json-out | out/mir_json_out.json | Dosya oluşacak, JSON parse edilecek, schema/status alanı olacak, placeholder yasak. |
| --ast-contract-json-out | out/ast_contract_json_out.json | Dosya oluşacak, JSON parse edilecek, schema/status alanı olacak, placeholder yasak. |
| --ast-contract-report-json-out | out/ast_contract_report_json_out.json | Dosya oluşacak, JSON parse edilecek, schema/status alanı olacak, placeholder yasak. |
| --ast-contract-matrix-out | out/ast_contract_matrix_out.json | Exit code, stdout/stderr ve ilgili rapor dosyası doğrulanacak. |
| --artifact-report-json-out | out/artifact_report_json_out.json | Dosya oluşacak, JSON parse edilecek, schema/status alanı olacak, placeholder yasak. |
| --mir-verify-json-out | out/mir_verify_json_out.json | Dosya oluşacak, JSON parse edilecek, schema/status alanı olacak, placeholder yasak. |
| --enable-mir-x64 | --x64-mode=MIR (tercih edilen) / --enable-mir-x64 (alias) | Deprecated alias: --x64-mode=MIR tercih edilir; geriye uyum icin MIR x64 yolunu acar. |
| --enable-extfp-runtime | rapor/exit-code | Exit code, stdout/stderr ve ilgili rapor dosyası doğrulanacak. |
| --extfp-strict | rapor/exit-code | Exit code, stdout/stderr ve ilgili rapor dosyası doğrulanacak. |
| --extfp-diagnostics | rapor/exit-code | Exit code, stdout/stderr ve ilgili rapor dosyası doğrulanacak. |
| --extfp-runtime-dir | rapor/exit-code | Exit code, stdout/stderr ve ilgili rapor dosyası doğrulanacak. |
| --extfp-policy-json-out | out/extfp_policy_json_out.json | Dosya oluşacak, JSON parse edilecek, schema/status alanı olacak, placeholder yasak. |
| --console-mode | rapor/exit-code | Exit code, stdout/stderr ve ilgili rapor dosyası doğrulanacak. |
| --program-output-out | out/program_output_out.txt | Dosya oluşacak, UTF-8 metin, boş değil; hata varsa exit code tutarlı. |
| --program-output-json-out | out/program_output_json_out.json | Dosya oluşacak, JSON parse edilecek, schema/status alanı olacak, placeholder yasak. |
| --final-screen-json-out | out/final_screen_json_out.json | Dosya oluşacak, JSON parse edilecek, schema/status alanı olacak, placeholder yasak. |
| --target-wat | rapor/exit-code | Exit code, stdout/stderr ve ilgili rapor dosyası doğrulanacak. |
| --target-wasm | rapor/exit-code | Exit code, stdout/stderr ve ilgili rapor dosyası doğrulanacak. |
| --emit-browser | rapor/exit-code | Exit code, stdout/stderr ve ilgili rapor dosyası doğrulanacak. |
| --validate-all-fail-fast | rapor/exit-code | Exit code, stdout/stderr ve ilgili rapor dosyası doğrulanacak. |
| --extract-src | rapor/exit-code | Exit code, stdout/stderr ve ilgili rapor dosyası doğrulanacak. |
| --adim25-27-close-gate | rapor/exit-code | Exit code, stdout/stderr ve ilgili rapor dosyası doğrulanacak. |
| --adim25-26-27-close-gate | rapor/exit-code | Exit code, stdout/stderr ve ilgili rapor dosyası doğrulanacak. |
| --wat2wasm | rapor/exit-code | Exit code, stdout/stderr ve ilgili rapor dosyası doğrulanacak. |
| --source | rapor/exit-code | Exit code, stdout/stderr ve ilgili rapor dosyası doğrulanacak. |
| --artifact-root | build | Genel build kok dizini verilir; JSON bu kok altindaki json/<run_id>/ klasorune, ASM/OBJ/EXE/WEB ayri alt klasorlere yazilir. |
| --active-bind-plan-json-out | out/active_bind_plan_json_out.json | Dosya olusacak, JSON parse edilecek ve schema/status alanlari kontrol edilecek. |
| --active-bind-plan-txt-out | out/active_bind_plan_txt_out.txt | CLI registry ile ana akis kullanimi dogrulanacak. |
| --all-diagnostics-json-out | out/all_diagnostics_json_out.json | Dosya olusacak, JSON parse edilecek ve schema/status alanlari kontrol edilecek. |
| --ast-exec-result-json-out | out/ast_exec_result_json_out.json | Dosya olusacak, JSON parse edilecek ve schema/status alanlari kontrol edilecek. |
| --ast-live-json-out | out/ast_live_json_out.json | Dosya olusacak, JSON parse edilecek ve schema/status alanlari kontrol edilecek. |
| --ast-program-output-out | out/ast_program_output_out.txt | CLI registry ile ana akis kullanimi dogrulanacak. |
| --ast-stderr-out | out/ast_stderr_out.txt | CLI registry ile ana akis kullanimi dogrulanacak. |
| --ast-stdout-out | out/ast_stdout_out.txt | CLI registry ile ana akis kullanimi dogrulanacak. |
| --backend-matrix-json-out | out/backend_matrix_json_out.json | Dosya olusacak, JSON parse edilecek ve schema/status alanlari kontrol edilecek. |
| --browser-index-out | out/browser_index_out.txt | CLI registry ile ana akis kullanimi dogrulanacak. |
| --canonical-mir-json-out | out/canonical_mir_json_out.json | Dosya olusacak, JSON parse edilecek ve schema/status alanlari kontrol edilecek. |
| --error-language-file | out/error_language_file | CLI registry ile ana akis kullanimi dogrulanacak. |
| --error-log-out | out/error_log_out.txt | CLI registry ile ana akis kullanimi dogrulanacak. |
| --error-summary-json-out | out/error_summary_json_out.json | Dosya olusacak, JSON parse edilecek ve schema/status alanlari kontrol edilecek. |
| --error-to-terminal | out/error_to_terminal | CLI registry ile ana akis kullanimi dogrulanacak. |
| --interpreter-compare-json-out | out/interpreter_compare_json_out.json | Dosya olusacak, JSON parse edilecek ve schema/status alanlari kontrol edilecek. |
| --js-report-json-out | out/js_report_json_out.json | Dosya olusacak, JSON parse edilecek ve schema/status alanlari kontrol edilecek. |
| --mir-exec-result-json-out | out/mir_exec_result_json_out.json | Dosya olusacak, JSON parse edilecek ve schema/status alanlari kontrol edilecek. |
| --mir-live-json-out | out/mir_live_json_out.json | Dosya olusacak, JSON parse edilecek ve schema/status alanlari kontrol edilecek. |
| --mir-program-output-out | out/mir_program_output_out.txt | CLI registry ile ana akis kullanimi dogrulanacak. |
| --mir-stderr-out | out/mir_stderr_out.txt | CLI registry ile ana akis kullanimi dogrulanacak. |
| --mir-stdout-out | out/mir_stdout_out.txt | CLI registry ile ana akis kullanimi dogrulanacak. |
| --mir-verify-canonical-json-out | out/mir_verify_canonical_json_out.json | Dosya olusacak, JSON parse edilecek ve schema/status alanlari kontrol edilecek. |
| --mir-verify-semantic-json-out | out/mir_verify_semantic_json_out.json | Dosya olusacak, JSON parse edilecek ve schema/status alanlari kontrol edilecek. |
| --mir-x64-required-opcode-gate-json-out | out/mir_x64_required_opcode_gate_json_out.json | Dosya olusacak, JSON parse edilecek ve schema/status alanlari kontrol edilecek. |
| --original-source-out | out/original_source_out.txt | CLI registry ile ana akis kullanimi dogrulanacak. |
| --parser-ast-json-out | out/parser_ast_json_out.json | Dosya olusacak, JSON parse edilecek ve schema/status alanlari kontrol edilecek. |
| --parser-surface-contract-json-out | out/parser_surface_contract_json_out.json | Dosya olusacak, JSON parse edilecek ve schema/status alanlari kontrol edilecek. |
| --preprocess-result-json-out | out/preprocess_result_json_out.json | Dosya olusacak, JSON parse edilecek ve schema/status alanlari kontrol edilecek. |
| --run-id | out/run_id | CLI registry ile ana akis kullanimi dogrulanacak. |
| --run-manifest-json-out | out/run_manifest_json_out.json | Dosya olusacak, JSON parse edilecek ve schema/status alanlari kontrol edilecek. |
| --runtime-route-matrix-json-out | out/runtime_route_matrix_json_out.json | Dosya olusacak, JSON parse edilecek ve schema/status alanlari kontrol edilecek. |
| --semantic-enums-json-out | out/semantic_enums_json_out.json | Dosya olusacak, JSON parse edilecek ve schema/status alanlari kontrol edilecek. |
| --semantic-layouts-json-out | out/semantic_layouts_json_out.json | Dosya olusacak, JSON parse edilecek ve schema/status alanlari kontrol edilecek. |
| --semantic-mir-json-out | out/semantic_mir_json_out.json | Dosya olusacak, JSON parse edilecek ve schema/status alanlari kontrol edilecek. |
| --semantic-types-json-out | out/semantic_types_json_out.json | Dosya olusacak, JSON parse edilecek ve schema/status alanlari kontrol edilecek. |
| --type-cast-report-json-out | out/type_cast_report_json_out.json | Dosya olusacak, JSON parse edilecek ve schema/status alanlari kontrol edilecek. |
| --vscode-diagnostics-json-out | out/vscode_diagnostics_json_out.json | Dosya olusacak, JSON parse edilecek ve schema/status alanlari kontrol edilecek. |
| --wasm-report-json-out | out/wasm_report_json_out.json | Dosya olusacak, JSON parse edilecek ve schema/status alanlari kontrol edilecek. |
| --x64-ast-report-json-out | out/x64_ast_report_json_out.json | Dosya olusacak, JSON parse edilecek ve schema/status alanlari kontrol edilecek. |
| --x64-mir-report-json-out | out/x64_mir_report_json_out.json | Dosya olusacak, JSON parse edilecek ve schema/status alanlari kontrol edilecek. |
| --x64-mode | out/x64_mode | CLI registry ile ana akis kullanimi dogrulanacak. |
| -elf | out/elf | CLI registry ile ana akis kullanimi dogrulanacak. |
| -elo | out/elo | CLI registry ile ana akis kullanimi dogrulanacak. |
| -ett | out/ett | CLI registry ile ana akis kullanimi dogrulanacak. |
| -s | out/s | CLI registry ile ana akis kullanimi dogrulanacak. |
| --type-infer-report-csv-out | json/run/type_binding/type_infer_report.csv | Builtin type inference registry CSV raporu yazilir. |
| --js-runtime-out | build/web/<run_id>/js/uxb_runtime.js | Browser hedefinde JS runtime dosyasi olusacak; HTML bu dosyaya once baglanacak. |
| --out-root | build | Genel build kok dizini verilir; uretimler <out-root>/<run-id>/ altinda toplanir. --artifact-root eski alias olarak kalir. |
| --virtual | --virtual=2M,16G | Program baslamadan once VIRTUAL bellek alaninin varsayilan RAM[,DISK] boyutunu ayarlar; programdaki VIRTUAL deyimi bunu calisma zamaninda degistirebilir. |
| --max-steps | --max-steps 100000 | Yalniz yorumlayicilar (AST run, canonical-MIR): en cok N adim/dongu turu; asilirsa 'step limit exceeded' hatasi. Varsayilan yok (0 = sinirsiz); native derlemelerde etkisizdir. Dil semantigi degil, test/guvenilmeyen program butcesidir. |
| --task-workers | --task-workers 4 | SPAWN gorevlerini yuruten isci sayisi (1..1024); derlenen native programa gomulur. Verilmezse AUTO = mantiksal CPU sayisi; calisma aninda UXB_TASK_WORKERS ortam degiskeni gomulu degerden once gelir. Yorumlayicilarda (senkron referans) etkisizdir. |
