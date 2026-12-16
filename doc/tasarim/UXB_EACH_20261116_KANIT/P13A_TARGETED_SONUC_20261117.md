# P13-a: metadata eksikken hata geçicisinin ömrü

17 Kasım 2026. İlk izole ölçümde erken payload tutma farkı bulundu ve duruldu. Kaynak sahibi üretim düzeltmesini hazırladıktan sonra aynı sürücü ve fixture ile ayrı attempt2 ölçüldü. Test sahibi üretim kaynağını değiştirmedi; public importer veya CLI eklenmedi. Genel paket ve D6 full72 yeniden çalıştırılmadı.

## Son durum — attempt2 dar kabulü geçti

Pozitif stmtSeq ve stmtSeq=0 varyantları da `0,0,6,0,5,0,CD,0,0` verdi. Böylece ikinci CATCH'teki **8192 bayt farkı sıfıra indi**; canlı metin/NUL, FINALLY sonrası RETURN snapshot'ı ve frame çıkışı owner/bayt sıfırı korundu. Koşucu ve dört süreç aşaması exit0. Bu, aşağıdaki ilk başarısızlık kaydını silmez.

Kaynak sahibinin tek production değişikliği `src/codegen/x64/mir_x64_codegen.fbs` içindedir. Metadata sıfırken CATCH hedefinden erişilen bloklarda, private STRING değeri yeniden tanımlanmadan okunacak mı diye bakılır. Okunacak snapshot korunur; hata bloğunda üretilmiş ve artık kullanılmayacak geçici bırakılır. Pozitif stmtSeq yolu korunur. Test sahibinden compiler kaynağına yazım yoktur.

| İkinci ölçüm | Sonuç |
|---|---|
| Host test sürücüsü derlemesi | exit0, 241.219 s |
| İki fresh modülün native üretimi/derlemesi | exit0, 54.437 s |
| Pozitif / sıfır metadata native yürütmesi | exit0, 0.281 / 0.391 s |
| CATCH owner / bayt farkı, iki varyantta | 0 / 0 |
| Canlı uzunluk / NUL | 6 / 0 |
| RETURN uzunluk / NUL / son iki karakter | 5 / 0 / CD |
| Frame çıkışı owner / bayt | 0 / 0 |
| Kaynak hash denetimi | 1219 girdi, fark sıfır |

Sürücü ve fixture hash'leri ilk ölçümle aynıdır. Her modül yine 356 talimat içerir; 342 pozitif stmtSeq alanı yalnız sıfır varyantında değiştirilir. Diğer TSV/full JSON alanları korunur. İkinci ölçümün iki başlangıç TSV'si hem kendi arasında hem ilk ölçümle byte olarak aynıdır. Pozitif varyantın ASM'i de ilk ölçümle byte olarak aynı kaldı (`e383cd6c8b04911f4a793dd3b2bd80cffad55ba85caa75a6d668a1e4ed014d47`); sıfır metadata ASM'i değişti. Bu yalnız bu fixture'daki pozitif yolun korunması kanıtıdır.

Attempt2 için ayrı `run_targeted_attempt2.py` kullanılır; yeni kaynak snapshot'ı yol/SHA ile açıkça seçilir, kaynak sayısı1219 denetlenir. Eski koşucu ve ilk hamlar korunur. Hazırlık snapshot'ındaki koşucu kopyası notu V2 kaynak kaydında açıklandı; ilk ham manifest koşucunun SHA'sını içermediği için tarihsel koşucu SHA'sına kriptografik atıf yapılmaz. Kayıtlı driver/fixture SHA'ları değişmemiştir; bu ikisi testin ve beklenen çıktıların sabitliğinin temelidir.

| İkinci ölçüm kanıtı | SHA256 |
|---|---|
| `P13A_TARGETED_ATTEMPT2.json` | `ea586938c6f574f56f555e0a1fef382de97375acbdf0835c4cdc56c8d1714041` |
| `P13A_TARGETED_ATTEMPT2_BITIS.json` | `d5f1e4fde7365ed65838a2eee5e73112a05ab248e82d8e7be5ccc7fd741f7287` |
| `P13A_ATTEMPT2_SOURCE_SNAPSHOT.v2.json` | `e3ad185343d24da92be2b238e7ca9345334037517f16d4205905c9440fb31b30` |

Yeni test sürücüsü EXE SHA256 `87be71707100691295c20b4a4d49ee4df39960767d42c53f4f5048b201c80132`; ürünler `build/p13a_stmtseq_20261117_attempt2` altında. Bu, pinlenmiş canlı kaynaklardan derlenen **test amaçlı native MIR sürücüsünün** kabulüdür. Değişmemiş D6/889360 referans EXE'lerinin bu production yamasını içerdiği veya yeni CLI adayı olarak sınandığı iddia edilmez.

**Sınır:** CFG normal builder tarafından finalize edilmiş; resultType ve TRY/cancel metadata'sı korunmuştur. Eksik CFG successor listeleri, genel imported MIR yaşam analizi, CLASS/FFI/webworker, iptal veya bütün çıkış yolları bu tek testle sertifikalanmaz. Genel S030/P13 açıktır. Yalnız ölçülen stmtSeq=0 erken temizleme alt kapsamı kaynak sahibi tarafından bu kanıtla izlenebilir.

## İlk ölçüm — korunmuş başarısız kabul

**İlk sonuç:** normal pozitif `stmtSeq` varyantı geçti. Aynı MIR'in yalnız `stmtSeq` alanları sıfırlanınca CATCH'teki ikinci turda sahipli STRING baytı 8192 arttı. Canlı değer, FINALLY sonrası dönüş snapshot'ı ve frame çıkış temizliği iki varyantta da doğru kaldı. Bu, ilk adayın sıkı erken-temizleme ölçütünü karşılamamasıdır; kalıcı sızıntı veya UAF kanıtı değildir. Sonraki attempt2 dar düzeltmesi yukarıda ayrı kayıtlıdır.

## Beklenen ve gözlenen

| Ölçüm | Pozitif stmtSeq | stmtSeq=0 |
|---|---:|---:|
| İkinci CATCH'te owner slot sayısı farkı | 0 | 0 |
| İkinci CATCH'te owned STRING baytı farkı | 0 | **8192** |
| Hâlâ canlı metnin uzunluğu / NUL değeri | 6 / 0 | 6 / 0 |
| FINALLY sonrası RETURN uzunluğu / NUL / son iki karakter | 5 / 0 / CD | 5 / 0 / CD |
| RunCase çıkışı sonrası owner / bayt farkı | 0 / 0 | 0 / 0 |

Probe, STRING sahiplik kayıtlarındaki baytları ölçer; bu tablo tüm süreç RAM'i veya bütün allocator'ların ölçümü değildir. Slot sayısının sabit, bayt miktarının farklı olması da kalıcı slot sızıntısıyla aynı şey değildir.

## Test nasıl kuruldu?

`tests/p13a_stmtseq_20261117/driver.bas`, mevcut `src/main.bas` prelude sırasını kullanır; CLI girişini içermez. Önce lexer/parser ve tam semantic gate, sonra normal `MIRBuildModuleFromAST` çağrılır. Bu builder'ın sync/exception/CFG pass'leri tekrar çağrılmaz. Aynı fixture için iki ayrı fresh ParseState/MIRModule kurulur; modül kopyalanmaz.

Her modülde 356 talimat var. Başlangıç metadata TSV'leri byte olarak aynı. Baseline'da 342 pozitif stmtSeq korunur. İkinci modülde yalnız test kodunun instruction-array yazımıyla bu 342 alan sıfırlanır; diğer TSV alanları ve stmtSeq dışındaki full JSON alanları korunur. `gMirInstr`, production source veya aday EXE değiştirilmez.

Mevcut `MIRX64EmitModule` ve `X64BuildRunArtifactsFromAsmNamed` yolları kullanıldı. Sonraki program yürütmeleri ayrı, süre sınırlı adımlardır; build varlığı yürütme başarısı sayılmadı.

| Aşama | Çıkış | Süre |
|---|---:|---:|
| Ayrı FreeBASIC test sürücüsü derlemesi | 0 | 217.797 s |
| İki fresh modülün native üretimi ve program derlemeleri | 0 | 33.750 s |
| Pozitif metadata native programı | 0 | 0.296 s |
| Metadata sıfır native programı | 0 | 0.171 s |
| Sıkı kabulü yöneten Python koşucusu | **1** | stmtSeq=0 bayt farkında durdu |

Bu test için compiler ürünü veya runtime yeniden derlenmedi. Test sürücüsünün SHA256'sı `6ca7e975e4705a6fe63138df6f1daf414a814c1e461c5b3733feede2916821d8`. Seçilen test-only probe runtime SHA256 `96209f3e818277b2049d330e2cebb6e952b4ac85e716e551430cca2b26764e25`; her iki programın yanındaki gerçek DLL ile eşleşti. D6/889360 adayları ve std/probe çifti başlangıç ve bitişte korundu. 889360 kaynak snapshot'ındaki 1219 dosyada ölçüm boyunca fark yoktu. Bu, D6/889360 CLI içine MIR yüklenerek yapılmış bir test değildir; aynı kaynak girdilerini kullanan ayrı test sürücüsüdür.

## Neden bu sonuç oluşuyor?

İlk ölçümdeki `src/codegen/x64/mir_x64_codegen.fbs` hata JMP yolunda erken private STRING temizliğini `ins.stmtSeq > 0` koşuluyla başlatır. Metadata sıfırken bu yol atlanır; normal frame epilogu ayrı temizler. Gözlenen sonuç bu statik ayrımla uyumludur: CATCH'te artık gerekmeyen yük tutulur, ancak canlı RETURN snapshot'ı bozulmaz ve frame çıkışında kayıt/bayt farkı sıfırlanır. Bu test, bilinmeyen metadata durumunda bütün geçicileri körlemesine bırakmanın güvenli olacağını göstermez.

Sonraki üretim kararı kaynak sahibindedir: metadata eksikken güvenli yaşam analizi/erken temizlik sözleşmesi ayrı değerlendirilmeli. İlk ölçüm turunda test sahibi compiler yaması veya yeni dil kararı vermedi; sonraki kaynak sahibi düzeltmesi ve attempt2 yukarıda ayrı kayıtlıdır. Eski beş fixture'ın eksik tarihsel yürütme/hash zinciri bu yeni birleşik testle doldurulmuş sayılmaz.

## Kanıtlar ve sonraki sınır

- Test kaynakları: `tests/p13a_stmtseq_20261117/{driver.bas,fixture.uxb,run_targeted.py}`.
- Ham manifest, komutlar, stdout/stderr ve çıkışlar: `P13A_TARGETED_ATTEMPT1.json`.
- Kimlikler, metadata karşılaştırmaları ve 14 artifact hash'i: `P13A_TARGETED_ATTEMPT1_BITIS.json`.
- EXE/ASM/önce-sonra IR/TSV: `build/p13a_stmtseq_20261117_attempt1`.

İlk kabul farkından sonra duruldu; sonraki kaynak düzeltmesi ve tek attempt2 kabulü kaynak sahibiyle ayrıca koordine edildi. Bu iki ölçüm dışında yeni derleme, test tekrarı, genel suite veya RAG işi başlatılmadı.

## Kaynak sahibi takip notu — 17 Kasım 2026

İlk ölçümden sonra `src/codegen/x64/mir_x64_codegen.fbs` içindeki hata-JMP temizliği güncellendi. Pozitif `stmtSeq` davranışı aynı statement kimliğiyle sınırlı kalır. `stmtSeq=0` için yalnız JMP'nin bulunduğu MIR bloğunda daha önce üretilmiş private STRING yuvaları aday alınır; CATCH hedefinden erişilebilen bloklarda yuva yeniden tanımlanmadan okunuyorsa tutulur, aksi halde hata kenarında bırakılır. Hedef bloğu/CFG bilgisi tutarsızsa güvenli tarafta kalıp temizleme atlanır.

Bu, ilk başarısız kabulün ardından üretim koduna yapılan kaynak düzeltmesidir; ilk sonuç raporunu değiştirmez. Yeni kaynak henüz derlenmedi ve P13-a kabulü yeniden çalıştırılmadı. Dolayısıyla değişikliğin doğruluğu **beklemede**, P13-a/S-030 açık kalır. Sonraki test ayrı kaynak/adayı ve aynı sayaç kabul ölçütlerini kaydetmelidir; genel regresyon veya D6 kanıtı bu dar kabulün yerine geçmez.
