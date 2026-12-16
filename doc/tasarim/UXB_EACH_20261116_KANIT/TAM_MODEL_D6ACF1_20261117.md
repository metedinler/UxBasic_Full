# Model paketleri özeti

Tarih: 2026-11-17T07:21:29  ·  ikili: .\build\compilers\codex_cl01_mirbuiltin_20261117\uxb.exe

| Paket | Toplam | Geçen | Kalan | Durum | Süre (sn) | Konu |
|---|---:|---:|---:|---|---:|---|
| compiler_consolidation | 268 | 268 | 0 | GECTI | 1184 | matris, dosya/metin, SELECT, DIM, DECLARE, PRINT, float/property ve Win64 ABI |
| numeric_model | 20 | 20 | 0 | GECTI | 66 | U64/I64/dar tamsayi/onaltilik literal |
| library_type_contract | 45 | 45 | 0 | GECTI | 83 | LIBTYPE lifecycle, RATIONAL deger aktarimi ve provider tanilari (MIR) |
| libtype_target_gate | 8 | 8 | 0 | GECTI | 7 | S-499: kullanilan birinci sinif library type icin hedef provider kapisi |
| abi_model | 23 | 23 | 0 | GECTI | 61 | SIZEOF, F80 ABI, TYPE alanlari, VARPTR(a(i)) |
| memoryref_model | 16 | 16 | 0 | GECTI | 36 | MemoryRef bolge/omur denetimi |
| memory_model | 28 | 28 | 0 | GECTI | 72 | AUTO/NATIVE/VIRTUAL, VARPTR, isaretci aritmetigi |
| array_params | 67 | 67 | 0 | GECTI | 200 | dizi parametreleri + sinir denetimi |
| sadd_model | 36 | 36 | 0 | GECTI | 195 | SADD, CODEPTR, LPTR |
| language_guards | 108 | 108 | 0 | GECTI | 581 | rezerve adlar, bellek deyimleri kapisi |
| oop_parity | 780 | 780 | 0 | GECTI | 2369 | OOP: sanal dagitim, SUPER, miras, erisim, null alici |
| oop_remaining | 72 | 72 | 0 | GECTI | 83 | S-578/S-585/S-627: arayuz ABI, sonuc tipi ve USING; alti motor |
| oop_class_arrays | 72 | 72 | 0 | GECTI | 86 | S-617: sinif dizisi basvurusu, alias, NULL, dinamik indeks ve DELETE; alti motor |
| wasm_types | 138 | 138 | 0 | GECTI | 152 | S-001/S-007 ve WASM F32/F64/STRING gercek alti motor kabul |
| task_legacy_v2 | 54 | 54 | 0 | GECTI | 152 | S-030 native v2: typed TASK/group/STRING/NUL, cancel/error, local DIM and FFI identity; scoped positive execution |
| task_aggregate_assign | 70 | 70 | 0 | GECTI | 134 | S-645..S-650: actual numeric aggregate assignment, once-resolved targets, calls outside locks and typed stores |
| task_lvalue_sync | 86 | 86 | 0 | GECTI | 134 | S-634..S-644: once-resolved numeric INCDEC, typed aggregate storage and PROPERTY VALUE/ABI/scope |
| task_argument_sync | 206 | 206 | 0 | GECTI | 559 | S-030: numeric shared arguments, nested calls and typed INCDEC_EXPR with actual workers |
| task_scalar_sync | 28 | 28 | 0 | GECTI | 131 | S-030 shared scalar statement locks, call snapshots, declared numeric storage and two real workers |
| task_loader_contract | 24 | 24 | 0 | GECTI | 65 | S-030 numeric INCDEC and real native loader/copy fault contract |
| native_nul | 36 | 36 | 0 | GECTI | 43 | S-630: NUL uzunlugu, sahiplik, dilimleme ve gercek cikti; alti motor |
| task_nul | 3 | 3 | 0 | GECTI | 7 | S-630/S-030: SPAWN STRING kopyasi ve JOIN sonucu NUL uzunlugunu korur; AST/MIR/native |
| print_zones | 24 | 24 | 0 | GECTI | 28 | S-251/S-180: PRINT bolge/kolon, sona virgul ve bos satir; ham stdout alti motor |
| console_cursor | 41 | 41 | 0 | GECTI | 37 | S-716: CSRLIN/POS guncel konum, LOCATE/CLS/PRINT bolgeleri ve Unicode; gercek alti motor |
| oop_redim | 114 | 114 | 0 | GECTI | 234 | S-629/M7: dinamik CLASS sekli ve REDIM PRESERVE kesisimi; alti motor |
| oop_multidim | 78 | 78 | 0 | GECTI | 133 | S-629: cok boyutlu CLASS, eksen siniri, sekil sorgusu ve yerel golgeleme; alti motor |
| declare_siki | 176 | 176 | 0 | GECTI | 386 | S-544: siki DECLARE (ileri kullanim, tanimsiz DECLARE, ad+parametre sayisi); altı yol |
| dosya_tutamaci | 86 | 86 | 0 | GECTI | 224 | S-548/S-549: FREEFILE ve FILE_HANDLE (OPEN AS handle, CLOSE handle, kanal defteri); AST/MIR/x64/eski AST-x64, JS/WASM acik ret |
| turkce_ad | 150 | 150 | 0 | GECTI | 256 | S-579: Turkce adlar, harf esleme, kod cakismasi ve WASM tanimsiz cagri; alti motor |
| array_bounds | 34 | 34 | 0 | GECTI | 56 | LBOUND/UBOUND: sabit, REDIM, parametre, cok boyutlu (AST/MIR/x64/legacy/JS) |
| iterators | 44 | 44 | 0 | GECTI | 97 | FOR EACH / DO EACH |
| typed_task | 33 | 33 | 0 | GECTI | 41 | tipli gorev rutinleri |
| task_model | 192 | 192 | 0 | GECTI | 369 | S-030 SPAWN/TASK/TASKGROUP + S-146 izolasyon: AST/MIR/native x64 calisir, legacy temiz red (expected\_engines.txt) |
| program_end | 12 | 12 | 0 | GECTI | 32 | S-156: rutin/ic ice ifade icindeki END programi bitirir (AST/MIR/x64/eski AST-x64; S-538) |
| string_lifetime | 21 | 21 | 0 | GECTI | 71 | S-157/S-158: STRING degisken/dizi/alan/yerel donus metni ezilmez; AST TYPE/CLASS STRING alanlari (AST/MIR/x64) |
| record_return_gate | 12 | 12 | 0 | GECTI | 12 | S-227: alti motorda acik kayit-donus reddi ve gercek scalar alan sonuclari; kayit donusu halen acik |
| task_native | 54 | 54 | 0 | GECTI | 29 | S-030 Faz 2A: native gercek eszamanlilik (iptal, ic ice SPAWN, PRINT satiri, isci 1/2/AUTO x3) |
| task_sync | 112 | 112 | 0 | GECTI | 557 | S-146 Model D: otomatik senkron, LOCK, MUTEX, ATOMIC, UNSAFE ve kilitlenme tanilari (AST/MIR/x64; legacy acik red) |
| routine_scope | 16 | 16 | 0 | GECTI | 33 | S-167/S-168: BYREF gercek takma ad (ic ice, takas, ozyineleme, STRING); rutin yereli/parametresi ayni adli globali golgeler (AST/MIR/x64; legacy BYREF acik red) |
| exceptions_cross | 20 | 20 | 0 | GECTI | 40 | S-160: THROW/ASSERT rutin sinirini gecer; cagirandaki TRY yakalar, TRY disinda program durur, gorevde gorev hatasi; LOCK CATCH girisinde birakilir (AST/MIR/x64; legacy acik red) |
| uxgsl | 32 | 32 | 0 | GECTI | 353 | uxgsl (GSL) dort motorda; callback yalniz native |
| uxraylib | 12 | 12 | 0 | GECTI | 1851 | uxraylib Image API (CPU-tarafi) dort motorda |
| uxsdl3 | 32 | 32 | 0 | GECTI | 2265 | uxsdl3 (SDL3): pencere/cizim/girdi/gamepad/ses/dosya sistemi, basliksiz (dummy surucu), dort motorda |
| const_scope | 10 | 10 | 0 | GECTI | 34 | CONST kapsami: modul/NAMESPACE/rutin ici, tamsayi/F64/STRING, golgeleme; bes motor (S-140) |
| float_text | 14 | 14 | 0 | GECTI | 42 | ondalik sayi metni: F64 16 / F32 7 hane, ilave sifir yok, ayni kural tum motorlarda (S-142b) |
| wasm_model | 57 | 57 | 0 | GECTI | 73 | WASM/WAT: global degisken/dizi, golgeleme (node ile gercek calistirma) |
| cli_flags | 59 | 59 | 0 | GECTI | 106 | CLI fiil/bayrak: help, version, --max-steps |
| output_isolation | 52 | 52 | 0 | GECTI | 88 | S-028/S-632: shared INCLUDE macro state and CWD/out-root isolation with six actual engines |
| preprocessor_unified | 40 | 40 | 0 | GECTI | 23 | S-321: shared blocks/manifest, removed selectors and inactive-branch effects |
| web_report_evidence | 6 | 6 | 0 | GECTI | 8 | S-027: web static MIR evidence is separate from actual JS/WASM execution |
| cli_mir_semantic | 12 | 12 | 0 | GECTI | 16 | S-024: MIR CLI alias semantic gate, typed parameters and invalid assignment |
| diagnostics | 15 | 15 | 0 | GECTI | 11 | S-440: parantezsiz cagri reddi ve tum hedeflerde ortak tanı kodu |
| const_write | 35 | 35 | 0 | GECTI | 27 | S-441: CONST yazma ve BYREF sabit gecisi ortak tanisi |
| union_overlay | 6 | 6 | 0 | GECTI | 13 | S-442: UNION ortak MIR alan ortusu AST/MIR/x64/JS/WAT |
| magic_bitwise | 8 | 8 | 0 | GECTI | 19 | S-443: MAGIC AND/OR/XOR primitive ve object-return AST/MIR/x64/JS |
| js_exceptions | 4 | 4 | 0 | GECTI | 3 | S-444: JS uncaught THROW/ASSERT async hata siniri |
| dll_type_list | 5 | 5 | 0 | GECTI | 3 | S-445: CALL(DLL) bilinmeyen arguman tip listesinin tum hedeflerde ortak reddi |
| f32_parity | 4 | 4 | 0 | GECTI | 9 | S-446: F32 saklama, aritmetik ve metin cikti paritysi |
| s480_ast_regressions | 8 | 8 | 0 | GECTI | 16 | S-480: AST cok boyutlu dizi, sinir denetimi ve I32 donusum geri uyumlulugu |
| s502_f32_array_direct | 5 | 5 | 0 | GECTI | 14 | S-502: F32 dizi elemaninin dogrudan okuma, STR ve F64 donusumu |
| s503_f32_storage | 5 | 5 | 0 | GECTI | 14 | S-503: F32 DIM baslangici, atama ve dizi saklama paritysi |
| s505_unary_comparison | 7 | 7 | 0 | GECTI | 16 | S-505: karsilastirma sonucuna tekli eksi, MIR-x64 kanonik I64 ve WASM gercek F64 yurutme |
| s506_float_to_integer | 5 | 5 | 0 | GECTI | 15 | S-506: AST ondalik-tamsayi donusumu sifira dogru kesme paritysi |
| s508_fix_type | 5 | 5 | 0 | GECTI | 15 | S-508: FIX sonucu statik I32 turu ve tum hedeflerde kullanilabilirligi |
| s510_mir_f32_rounding | 5 | 5 | 0 | GECTI | 13 | S-510: MIR F32 saklama ve donusumde gercek tek duyarlik yuvarlamasi |
| s459_mixed_numeric_string | 29 | 29 | 0 | GECTI | 28 | S-459/S-460: sayisal ve STRING operandlar icin ortak acik tip tanisi |
| s464_interpreter_compare | 3 | 3 | 0 | GECTI | 3 | S-464: AST/MIR BOTH karsilastirmasi ve sessiz ayrisma kapisi |
| s500_libtype_diagnostics | 3 | 3 | 0 | GECTI | 4 | S-500: birinci sinif kutuphane tipi provider tanilarinda ortak alan sozlesmesi |
| s219_rotate_width | 6 | 6 | 0 | GECTI | 14 | S-219: ROL/ROR sol operand genisligi ve signedness paritysi |
| kv_kapanis | 649 | 649 | 0 | GECTI | 1375 | Kilavuz V2 kayit kapanislari (S-523, S-532, S-535, S-539..S-543, S-562..S-569, S-623): AST/MIR/x64/eski AST-x64/JS/WASM (motor listesi expected\*.engines.txt) |
| preprocessor_effects | 133 | 133 | 0 | GECTI | 193 | S-672: her onislemci yonergesinin gozlenebilir etkisi (terminal, kaynak metni, paket dosyalari, manifest, sayfa, WAT/JS, yerel x64) |
| x86_emeklilik | 34 | 34 | 0 | GECTI | 33 | S-666: x86 adi her yoldan acik emekli iletisi verir (CLI fiilleri/bayraklari/--target, INLINE arch, UXB_TARGET_ARCH ve ARCH= politikasi); x64 kontrolleri degismez |

Genel: **4707 / 4707** ölçülen kontrol geçti; **72 / 72** paket temiz.
