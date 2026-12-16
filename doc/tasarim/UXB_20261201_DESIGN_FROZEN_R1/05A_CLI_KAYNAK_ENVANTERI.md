# CLI registry: tam kaynak kayıtları

Kaynak: `src/cli/cli_registry_adim41.fbs`, SHA `b96eba16c3fe9e6b93b167f4c647d6cc4dec9c1c40b42b84f933ae1585261518`.

172 doldurulmuş kayıt çıkarıldı. Kaynaktaki count fonksiyonu 171 döndürürken dizi 0..171 olarak doldurulmaktadır. Devam incelemesi: ShortToLong/LongKnown/ExpectedExt satır 1958/1968/1978'de LBound..UBound kullanır; Count yordamının src içinde çağrısı bulunmadı. Son seçeneğin atlandığı bir işlev hatası doğrulanmadı; eski sayı metadata tutarsızlığıdır. Registry'de Canonical yazması çalıştırılmış kabul anlamına gelmez. `isRemoved=1` tarihsel/çıkarılan kayıttır, R1 ile geri getirilmez. Satırlar fiziksel 1 tabanlıdır.

| Uzun ad | Kısa ad | Katman | Kaynak durumu | Removed | Değer ister | Dosya üretir | Satır |
|---|---|---|---|---|---|---|---|
| --format-check | fmt | CLI / Genel | Canonical/korunacak | 0 | 0 | 0 | 55 |
| --help | hlp | CLI / Genel | Canonical/korunacak | 0 | 0 | 0 | 66 |
| --version | ver | CLI / Genel | Canonical/korunacak | 0 | 0 | 0 | 77 |
| --target | tgt | CLI / Genel | Canonical/korunacak | 0 | 1 | 0 | 88 |
| --stop-after | stp | CLI / Genel | Canonical/korunacak | 0 | 1 | 0 | 99 |
| --json-out | jsn | Web / JS / WASM | Canonical/korunacak | 0 | 1 | 1 | 110 |
| --diag-format | dgf | CLI / Genel | Canonical/korunacak | 0 | 1 | 0 | 121 |
| --error-limit | erl | CLI / Genel | Canonical/korunacak | 0 | 1 | 0 | 132 |
| --emit-nasm | ens | Native backend | Canonical/korunacak | 0 | 0 | 0 | 143 |
| --emit-js | ejs | Web / JS / WASM | Canonical/korunacak | 0 | 0 | 0 | 154 |
| --emit-wat | ewt | Web / JS / WASM | Canonical/korunacak | 0 | 0 | 0 | 165 |
| --emit-wasm | ewm | Web / JS / WASM | Canonical/korunacak | 0 | 0 | 0 | 176 |
| --dump-ast | das | AST | Canonical/korunacak | 0 | 0 | 0 | 187 |
| --dump-mir | dmi | MIR | Canonical/korunacak | 0 | 0 | 0 | 198 |
| --strict | str | CLI / Genel | Canonical/korunacak | 0 | 0 | 0 | 209 |
| --time-passes | tim | CLI / Genel | Canonical/korunacak | 0 | 0 | 0 | 220 |
| --debug-token-dump | tdp | Lexer / Preprocessor | Canonical/korunacak | 0 | 0 | 0 | 231 |
| --token-json-out | tkj | Lexer / Preprocessor | Legacy/uyum: canonical --tokens-json-out | 0 | 1 | 1 | 242 |
| --parse-only | par | CLI / Genel | Canonical/korunacak | 0 | 0 | 0 | 253 |
| --parser-json-out | pjo | Parser | Canonical/korunacak | 0 | 1 | 1 | 264 |
| --ast-contract-check | acc | AST | Canonical/korunacak | 0 | 0 | 0 | 275 |
| --ast-json-out | ajo | AST | Canonical/korunacak | 0 | 1 | 1 | 286 |
| --semantic | sem | Semantic / HIR / Type | Canonical/korunacak | 0 | 0 | 0 | 297 |
| --semantic-json-out | sjo | Semantic / HIR / Type | Canonical/korunacak | 0 | 1 | 1 | 308 |
| --hir-json-out | hjo | Semantic / HIR / Type | Canonical/korunacak | 0 | 1 | 1 | 319 |
| --mir-verify | mvf | MIR | Canonical/korunacak | 0 | 0 | 0 | 330 |
| --codegen-source | cgs | CLI / Genel | Canonical/korunacak | 0 | 1 | 0 | 341 |
| --mir-full-json-out | mfj | MIR | Canonical/korunacak | 0 | 1 | 1 | 352 |
| --execmem | exm | Runtime / Interpreter | Canonical/korunacak | 0 | 0 | 0 | 363 |
| --interpreter-backend | ibk | Runtime / Interpreter | Canonical/korunacak | 0 | 1 | 0 | 374 |
| --run-report-json-out | rrj | Web / JS / WASM | Canonical/korunacak | 0 | 1 | 1 | 385 |
| --emit-x64-nasm | x6e | Native backend | Canonical/korunacak | 0 | 0 | 0 | 396 |
| --emit-x64-nasm-out | x6o | Native backend | Canonical/korunacak | 0 | 1 | 1 | 407 |
| --x64-codegen-policy-json-out | x6p | Native backend | Canonical/korunacak | 0 | 1 | 1 | 418 |
| --emit-x86 | x86 | Native backend (retired) | Emekli - x86 kod uretimi kaldirildi, x64 kullanin | 1 | 0 | 0 | 429 |
| --backend-report-json-out | brj | Web / JS / WASM | Canonical/korunacak | 0 | 1 | 1 | 440 |
| --js-out | jso | Web / JS / WASM | Canonical/korunacak | 0 | 1 | 1 | 451 |
| --wasm-wat-out | wto | Web / JS / WASM | Canonical/korunacak | 0 | 1 | 1 | 462 |
| --build-x64 | bx6 | Native backend | Canonical/korunacak | 0 | 0 | 0 | 473 |
| --build-x64-out | bxo | Native backend | Canonical/korunacak | 0 | 1 | 1 | 484 |
| --validate-all | val | Tooling / VSCode / Gate | Canonical/korunacak | 0 | 0 | 0 | 495 |
| --validate-all-report-json-out | vaj | Web / JS / WASM | Canonical/korunacak | 0 | 1 | 1 | 506 |
| --source-map | smp | Tooling / VSCode / Gate | Canonical/korunacak | 0 | 0 | 0 | 517 |
| --source-map-json-out | smj | Web / JS / WASM | Canonical/korunacak | 0 | 1 | 1 | 528 |
| --doc | doc | Tooling / VSCode / Gate | Canonical/korunacak | 0 | 0 | 0 | 539 |
| --doc-json-out | djo | Web / JS / WASM | Canonical/korunacak | 0 | 1 | 1 | 550 |
| --release-gate | rel | Tooling / VSCode / Gate | Canonical/korunacak | 0 | 0 | 0 | 561 |
| --release-json-out | rjo | Web / JS / WASM | Canonical/korunacak | 0 | 1 | 1 | 572 |
| --tokens-json-out | tjs | Lexer / Preprocessor | Canonical/korunacak | 0 | 1 | 1 | 583 |
| --lexer-diagnostics-json-out | ldj | Lexer / Preprocessor | Canonical/korunacak | 0 | 1 | 1 | 594 |
| --preprocessed-out | pre | Lexer / Preprocessor | Canonical/korunacak | 0 | 1 | 1 | 605 |
| --parser-diagnostics-json-out | pdj | Parser | Canonical/korunacak | 0 | 1 | 1 | 616 |
| --symbol-table-json-out | syj | Semantic / HIR / Type | Canonical/korunacak | 0 | 1 | 1 | 627 |
| --type-table-json-out | tyj | Semantic / HIR / Type | Canonical/korunacak | 0 | 1 | 1 | 638 |
| --layout-report-json-out | lrj | Semantic / HIR / Type | Canonical/korunacak | 0 | 1 | 1 | 649 |
| --hir-inventory-json-out | hij | Semantic / HIR / Type | Canonical/korunacak | 0 | 1 | 1 | 660 |
| --semantic-diagnostics-json-out | sdj | Semantic / HIR / Type | Canonical/korunacak | 0 | 1 | 1 | 671 |
| --mir-opt-report-json-out | mor | MIR | Canonical/korunacak | 0 | 1 | 1 | 682 |
| --stdout-out | sto | Runtime / Interpreter | Canonical/korunacak | 0 | 1 | 1 | 693 |
| --stderr-out | ste | Runtime / Interpreter | Canonical/korunacak | 0 | 1 | 1 | 704 |
| --runtime-trace-json-out | rtj | Web / JS / WASM | Canonical/korunacak | 0 | 1 | 1 | 715 |
| --wat-out | wat | Web / JS / WASM | Canonical/korunacak | 0 | 1 | 1 | 726 |
| --wasm-out | wsm | Web / JS / WASM | Canonical/korunacak | 0 | 1 | 1 | 737 |
| --html-out | htm | Web / JS / WASM | Canonical/korunacak | 0 | 1 | 1 | 748 |
| --manifest-out | man | Web / JS / WASM | Canonical/korunacak | 0 | 1 | 1 | 759 |
| --debug | dbg | CLI / Genel | Canonical/korunacak | 0 | 0 | 0 | 770 |
| --ayikla | ayk | CLI / Genel | KALDIR: İngilizce karşılığı --debug | 1 | 0 | 0 | 781 |
| --quiet | qui | CLI / Genel | Canonical/korunacak | 0 | 0 | 0 | 792 |
| --sessiz | sez | CLI / Genel | KALDIR: İngilizce karşılığı --quiet | 1 | 0 | 0 | 803 |
| --trace | trc | Tooling / VSCode / Gate | Canonical/korunacak | 0 | 0 | 0 | 814 |
| --log-out | log | Tooling / VSCode / Gate | Canonical/korunacak | 0 | 1 | 1 | 825 |
| --debug-log-out | dlo | Tooling / VSCode / Gate | Canonical/korunacak | 0 | 1 | 1 | 836 |
| --message-lang | mlg | CLI / Genel | Canonical/korunacak | 0 | 1 | 0 | 847 |
| --language | lng | CLI / Genel | Canonical/korunacak | 0 | 1 | 0 | 858 |
| --session-live-json-out | slj | Web / JS / WASM | Canonical/korunacak | 0 | 1 | 1 | 869 |
| --layer-timing-json-out | ltj | Web / JS / WASM | Canonical/korunacak | 0 | 1 | 1 | 880 |
| --hook-trace | htr | Tooling / VSCode / Gate | Canonical/korunacak | 0 | 0 | 0 | 891 |
| --trace-json | tjx | Web / JS / WASM | Canonical/korunacak | 0 | 0 | 1 | 902 |
| --semantik | smt | Semantic / HIR / Type | KALDIR: İngilizce karşılığı --semantic | 1 | 0 | 0 | 913 |
| --interop | ino | CLI / Genel | Canonical/korunacak | 0 | 0 | 0 | 924 |
| --x64gen | x6g | Native backend | Legacy/uyum: canonical --emit-x64-nasm / --emit-x64-nasm-out | 0 | 0 | 0 | 935 |
| --target-x86 | tx6 | Native backend (retired) | Emekli - x86 kod uretimi kaldirildi, x64 kullanin | 1 | 0 | 0 | 946 |
| --codegen | cod | CLI / Genel | Canonical/korunacak | 0 | 0 | 0 | 957 |
| --x64 | x64 | Native backend | Canonical/korunacak | 0 | 0 | 0 | 968 |
| --target-js | tgj | Web / JS / WASM | Canonical/korunacak | 0 | 0 | 0 | 979 |
| --target-browser | tbr | Web / JS / WASM | Canonical/korunacak | 0 | 0 | 0 | 990 |
| --x64gen-out | xgo | Native backend | Legacy/uyum: canonical --emit-x64-nasm / --emit-x64-nasm-out | 0 | 1 | 1 | 1001 |
| --ir-json-out | irj | Web / JS / WASM | Canonical/korunacak | 0 | 1 | 1 | 1012 |
| --inventory-json-out | inv | Web / JS / WASM | Canonical/korunacak | 0 | 1 | 1 | 1023 |
| --pipeline-json-out | pij | Web / JS / WASM | Canonical/korunacak | 0 | 1 | 1 | 1034 |
| --mir-pipeline-json-out | mpj | MIR | Canonical/korunacak | 0 | 1 | 1 | 1045 |
| --mir-opcodes-json-out | opj | MIR | Canonical/korunacak | 0 | 1 | 1 | 1056 |
| --mir-surface-json-out | msj | MIR | Canonical/korunacak | 0 | 1 | 1 | 1067 |
| --mir-module-json-out | mmj | MIR | Canonical/korunacak | 0 | 1 | 1 | 1078 |
| --mir-json-out | mij | MIR | Canonical/korunacak | 0 | 1 | 1 | 1089 |
| --ast-contract-json-out | acj | AST | Canonical/korunacak | 0 | 1 | 1 | 1100 |
| --ast-contract-report-json-out | arj | AST | Canonical/korunacak | 0 | 1 | 1 | 1111 |
| --ast-contract-matrix-out | acm | AST | Canonical/korunacak | 0 | 1 | 1 | 1122 |
| --artifact-report-json-out | afj | Web / JS / WASM | Canonical/korunacak | 0 | 1 | 1 | 1133 |
| --mir-verify-json-out | mvj | MIR | Canonical/korunacak | 0 | 1 | 1 | 1144 |
| --enable-mir-x64 | mx6 | MIR | Deprecated alias / geriye uyum | 0 | 0 | 0 | 1155 |
| --enable-extfp-runtime | xfp | Runtime / Interpreter | Canonical/korunacak | 0 | 0 | 0 | 1166 |
| --extfp-strict | xfs | CLI / Genel | Canonical/korunacak | 0 | 0 | 0 | 1177 |
| --extfp-diagnostics | xfd | CLI / Genel | Canonical/korunacak | 0 | 0 | 0 | 1188 |
| --extfp-runtime-dir | xfr | Runtime / Interpreter | Canonical/korunacak | 0 | 1 | 0 | 1199 |
| --extfp-policy-json-out | xfj | Web / JS / WASM | Canonical/korunacak | 0 | 1 | 1 | 1210 |
| --console-mode | con | Runtime / Interpreter | Canonical/korunacak | 0 | 1 | 0 | 1221 |
| --program-output-out | poo | Runtime / Interpreter | Canonical/korunacak | 0 | 1 | 1 | 1232 |
| --program-output-json-out | poj | Web / JS / WASM | Canonical/korunacak | 0 | 1 | 1 | 1243 |
| --final-screen-json-out | fsj | Web / JS / WASM | Canonical/korunacak | 0 | 1 | 1 | 1254 |
| --target-wat | twg | Web / JS / WASM | Canonical/korunacak | 0 | 0 | 0 | 1265 |
| --target-wasm | twm | Web / JS / WASM | Canonical/korunacak | 0 | 0 | 0 | 1276 |
| --emit-browser | ebr | Web / JS / WASM | Canonical/korunacak | 0 | 0 | 0 | 1287 |
| --validate-all-fail-fast | vff | AST | Canonical/korunacak | 0 | 0 | 0 | 1298 |
| --extract-src | esr | CLI / Genel | Canonical/korunacak | 0 | 0 | 0 | 1309 |
| --adim25-27-close-gate | a25 | CLI / Genel | Canonical/korunacak | 0 | 0 | 0 | 1320 |
| --adim25-26-27-close-gate | a27 | CLI / Genel | Canonical/korunacak | 0 | 0 | 0 | 1331 |
| --wat2wasm | w2w | Web / JS / WASM | Canonical/korunacak | 0 | 0 | 0 | 1342 |
| --source | src | CLI / Genel | Canonical/korunacak | 0 | 1 | 0 | 1353 |
| --artifact-root | art | Build output root | Canonical/korunacak | 0 | 1 | 0 | 1364 |
| --active-bind-plan-json-out | b00 | Web / JS / WASM | Canonical/korunacak | 0 | 1 | 1 | 1375 |
| --active-bind-plan-txt-out | b01 | Artifact / JSON | Canonical/korunacak | 0 | 1 | 1 | 1386 |
| --all-diagnostics-json-out | b02 | Web / JS / WASM | Canonical/korunacak | 0 | 1 | 1 | 1397 |
| --ast-exec-result-json-out | b03 | AST | Canonical/korunacak | 0 | 1 | 1 | 1408 |
| --ast-live-json-out | b04 | AST | Canonical/korunacak | 0 | 1 | 1 | 1419 |
| --ast-program-output-out | b05 | AST | Canonical/korunacak | 0 | 1 | 1 | 1430 |
| --ast-stderr-out | b06 | AST | Canonical/korunacak | 0 | 1 | 1 | 1441 |
| --ast-stdout-out | b07 | AST | Canonical/korunacak | 0 | 1 | 1 | 1452 |
| --backend-matrix-json-out | b08 | Web / JS / WASM | Canonical/korunacak | 0 | 1 | 1 | 1463 |
| --browser-index-out | b09 | Web / JS / WASM | Canonical/korunacak | 0 | 1 | 1 | 1474 |
| --canonical-mir-json-out | b10 | MIR | Canonical/korunacak | 0 | 1 | 1 | 1485 |
| --error-language-file | b11 | Diagnostics | Canonical/korunacak | 0 | 1 | 0 | 1496 |
| --error-log-out | b12 | Diagnostics | Canonical/korunacak | 0 | 1 | 1 | 1507 |
| --error-summary-json-out | b13 | Web / JS / WASM | Canonical/korunacak | 0 | 1 | 1 | 1518 |
| --error-to-terminal | b14 | Diagnostics | Canonical/korunacak | 0 | 0 | 0 | 1529 |
| --interpreter-compare-json-out | b15 | Runtime / Interpreter | Canonical/korunacak | 0 | 1 | 1 | 1540 |
| --js-report-json-out | b16 | Web / JS / WASM | Canonical/korunacak | 0 | 1 | 1 | 1551 |
| --mir-exec-result-json-out | b17 | MIR | Canonical/korunacak | 0 | 1 | 1 | 1562 |
| --mir-live-json-out | b18 | MIR | Canonical/korunacak | 0 | 1 | 1 | 1573 |
| --mir-program-output-out | b19 | MIR | Canonical/korunacak | 0 | 1 | 1 | 1584 |
| --mir-stderr-out | b20 | MIR | Canonical/korunacak | 0 | 1 | 1 | 1595 |
| --mir-stdout-out | b21 | MIR | Canonical/korunacak | 0 | 1 | 1 | 1606 |
| --mir-verify-canonical-json-out | b22 | MIR | Canonical/korunacak | 0 | 1 | 1 | 1617 |
| --mir-verify-semantic-json-out | b23 | MIR | Canonical/korunacak | 0 | 1 | 1 | 1628 |
| --mir-x64-required-opcode-gate-json-out | b24 | MIR | Canonical/korunacak | 0 | 1 | 1 | 1639 |
| --original-source-out | b25 | CLI / Genel | Canonical/korunacak | 0 | 1 | 1 | 1650 |
| --parser-ast-json-out | b26 | AST | Canonical/korunacak | 0 | 1 | 1 | 1661 |
| --parser-surface-contract-json-out | b27 | Web / JS / WASM | Canonical/korunacak | 0 | 1 | 1 | 1672 |
| --preprocess-result-json-out | b29 | Web / JS / WASM | Canonical/korunacak | 0 | 1 | 1 | 1683 |
| --run-id | b31 | Artifact / JSON | Canonical/korunacak | 0 | 1 | 0 | 1694 |
| --run-manifest-json-out | b32 | Web / JS / WASM | Canonical/korunacak | 0 | 1 | 1 | 1705 |
| --runtime-route-matrix-json-out | b33 | Runtime / Interpreter | Canonical/korunacak | 0 | 1 | 1 | 1716 |
| --semantic-enums-json-out | b34 | Semantic / Type | Canonical/korunacak | 0 | 1 | 1 | 1727 |
| --semantic-layouts-json-out | b35 | Semantic / Type | Canonical/korunacak | 0 | 1 | 1 | 1738 |
| --semantic-mir-json-out | b36 | MIR | Canonical/korunacak | 0 | 1 | 1 | 1749 |
| --semantic-types-json-out | b37 | Semantic / Type | Canonical/korunacak | 0 | 1 | 1 | 1760 |
| --type-cast-report-json-out | b38 | AST | Canonical/korunacak | 0 | 1 | 1 | 1771 |
| --vscode-diagnostics-json-out | b39 | Web / JS / WASM | Canonical/korunacak | 0 | 1 | 1 | 1782 |
| --wasm-report-json-out | b40 | Web / JS / WASM | Canonical/korunacak | 0 | 1 | 1 | 1793 |
| --x64-ast-report-json-out | b41 | AST | Canonical/korunacak | 0 | 1 | 1 | 1804 |
| --x64-mir-report-json-out | b42 | MIR | Canonical/korunacak | 0 | 1 | 1 | 1815 |
| --x64-mode | b43 | Native backend | Canonical/korunacak | 0 | 1 | 0 | 1826 |
| -elf | b44 | CLI / Genel | Canonical/korunacak | 0 | 1 | 0 | 1837 |
| -elo | b45 | CLI / Genel | Canonical/korunacak | 0 | 1 | 0 | 1848 |
| -ett | b46 | CLI / Genel | Canonical/korunacak | 0 | 0 | 0 | 1859 |
| -s | b47 | CLI / Genel | Canonical/korunacak | 0 | 1 | 0 | 1870 |
| --type-infer-report-csv-out | tir | Type Binding | Canonical/korunacak | 0 | 1 | 1 | 1881 |
| --js-runtime-out | jrt | Web / JS / WASM | Canonical/korunacak | 0 | 1 | 1 | 1892 |
| --out-root | ort | Build output root | Canonical/korunacak | 0 | 1 | 0 | 1904 |
| --virtual | vrt | Runtime / VIRTUAL bellek | Canonical/korunacak | 0 | 1 | 0 | 1916 |
| --max-steps | mst | Runtime / yorumlayici calisma butcesi | Canonical/korunacak | 0 | 1 | 0 | 1928 |
| --task-workers | tw | Native x64 / gorev calisma zamani (S-030 K4) | Canonical/korunacak | 0 | 1 | 0 | 1940 |
