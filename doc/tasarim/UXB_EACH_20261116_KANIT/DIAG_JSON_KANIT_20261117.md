# Yapılandırılmış tanı ve gerçek kaynak konumu — canlı kanıt

17 Kasım 2026. Bu rapor, D6 tam testinden sonraki tanı düzeltmesini izler. D6 sonucu **72/72 paket, 4707/4707 kontrol** olarak kayıtlıdır; sonraki adaylara aktarılmaz. Buradaki kapsam yalnız mevcut 13 hatalı program × 6 motor yolu = 78 ret kontrolüdür. Bu sayılar olumlu özellik desteği veya genel S030/S135 kapanışı değildir.

## Son aday: 889360 — ölçülen 78 tanı kontrolü geçti

EXE: `build/compilers/codex_diag_anchor_20261117/uxb.exe`; SHA256 `889360ed66499a5fb5f150582b311f7e13f298e3438c2c95d8535ad0a197ecba`. Otoritatif build kaydı `CANDIDATE_BUILD_MANIFEST.v2.json`, SHA256 `ea989c129d64c0f3413c34d4003a3b11841ff479d0533602a20e1d172ddbfef2` olarak sabittir. İlk manifestin nested build alanlarında önceki adaydan kalan yol/süre/log kaydı vardı; test başlamadan ayrı V2 kayıtla düzeltildi. İlk kayıt silinmedi, EXE yeniden derlenmedi ve bu metadata hatası kod hatası sayılmadı. Gözlem `DIAG_889360_MANIFEST_V1_GOZLEM.json` içindedir.

**Mevcut ret paketi 78/78, değişmemiş sıkı terminal/konum denetleyicisi 78/78 geçti; iki süreç de çıkış 0.** Terminal ve yan JSON alanları eşit; 66 semantik ve 12 parser tanısı gerçek kaynak oracle'ına uyuyor. Parser rapor adresleri için 12 ek nesnenin seviyesi INFO. Daha önce eksik kalan `CINT("5")` tanısı altı motor yolunda da **1. satır, 21. sütun, uzunluk 4, known=true** veriyor. Oracle ve denetleyici önceki başarısız adaya göre değiştirilmedi.

Ölçüm öncesi ve sonrası 17 artifact kimliği eşleşti; V2 manifest değişmedi. Derleme öncesi kayıttaki 1219 kaynak tekrar doğrulandı: fark sıfır. Yeni snapshot'ta ayrı `buildInputs` alanı bulunmadığı için önceki immutable snapshot'taki 9 derleme/aracı girdisi ayrıca karşılaştırıldı ve aynı kaldı; bu dokuzunun yeni snapshot'ta yeniden kaydedildiği iddia edilmez.

| Son aday kanıtı | SHA256 |
|---|---|
| `build/diag_anchor_889360_rejections_20261117/results.json` | `87a030328097940cebd4fb411737420faf55152ee9150bff5b6ec4870642dfbe` |
| `DIAG_889360_TERMINAL_KONUM_KABUL.json` | `1e545e3721810d8f62dff44660aee5402c9051226e384d927f9cf1e8f067d20e` |
| `DIAG_889360_BITIS_DOGRULAMA.json` | `08d426bcc682882740ecaf63a7184a7bfe90422d6715d93a853c63949d4a9b02` |

Son dosyada 78 yan JSON dosyasının hash'i de bulunur. D6 tam 72 paket kabulü bu yeni adaya taşınmadı; burada olumlu paket veya tam regresyon tekrar koşulmadı. Genel hata kodu özgüllüğü, yedi önceki hedef desteği açığı ve genel S030/S135 açık kalır.

FreeBASIC düzeltmesinin ilgili bölümü, son adayın `src/semantic/semantic_step3_gate.fbs` dosyasında şöyledir:

```freebasic
If UXBStep3InferExprType(ps, i, t, errText) = 0 Then
    Dim inferCode As String = "UXB_SEMANTIC_FAILED"
    Dim inferSeverity As String = "error"
    diagnostic = UXBSemanticMakeDiagnostic(inferCode, errText, i, inferSeverity)
    Return 0
End If
```

Önce yalnız hata metni dönüyordu. Artık `i`, doğrulanan gerçek ifade düğümünü de taşır. Main, bu düğümün konumunu kullanarak aynı kaydı terminal ve yan JSON'a verir. Bu, CINT'in dönüşüm kuralını değiştirmez; hatanın yerini doğru göstermesini sağlar.

## İlk tanı adayı: 00e5b9 — kabul edilmedi

Aday `build/compilers/codex_diag_json_20261117/uxb.exe`; SHA256 `00e5b966fda9c2a74114d09ab8f0959cfcaebeb003e4206a3733b8a255b41111`. Kaynak sahibi üretim kodunu ve tek derlemeyi yaptı; bu sohbet tek test yürütücüsüdür. Derleme öncesi 1219 kaynak ve 9 derleme girdisi kayıtlıdır. Testten önce hepsi mevcut dosyalarla karşılaştırıldı: fark sıfır. EXE, özel runtime metadata dosyası, 11 DLL, kaynak snapshot'ı ve seçilen native runtime çifti için **16/16 kimlik eşleşti**; ölçüm sonunda aynı 16 kimlik korundu. Genişleyen kaynak kaydı, D6'nın 1195 yoluna ek olarak önceden var olan 24 derleyici include girdisini de kapsar.

| Kabul ölçütü | Sonuç |
|---|---:|
| Mevcut ret mesajı/katmanı ve altı motor eşliği | 78/78, çıkış 0 |
| Terminal ve yan JSON ilk ERROR alanlarının tam eşliği | 78/78 |
| Gerçek konum dahil sıkı kabul | 72/78, çıkış 1 |
| Semantic bilinen/gerçek konum | 60/66 |
| Parser bilinen/gerçek konum | 12/12 |
| Parser rapor yolu bildirimi | 12 INFO; ek ERROR değil |
| Yapısal örnek/motor/oracle eksikliği | 0 |

Ham sonuçlar: `build/diag_json_00e5b9_rejections_20261117/results.json`, SHA256 `47fc453389e160a6acf54af8feb1e34a0eef6a8905dc7fa962eb136097e9c16e`. Tam kabul denetimi: `DIAG_00E5B9_TERMINAL_KONUM_KABUL.json`, SHA256 `3ad52e66e0234af9831b8691e7911008c8e6b49306645dabaa771607a810da60`. Kimlik kanıtları: `DIAG_00E5B9_BASLATMA_MANIFESTI.json` ve `DIAG_00E5B9_BITIS_DOGRULAMA.json`.

## Somut olarak ne düzeldi?

```basic
DIM items(128 TO 129) AS I32
SUB Visit()
    DIM value AS I32
    DIM actualIndex AS I8
    FOR EACH value, actualIndex IN items
        PRINT actualIndex
    NEXT
END SUB
Visit()
```

Dizi indeksi I32 yolundadır; onu I8 hedefe örtük daraltmak mevcut atama standardına aykırıdır. Bu örnekte ilk indeks 128 olduğu için I8'in pozitif 127 sınırını da aşar. Beklenen, sessiz taşma yerine açık dönüşüm hatasıdır. D6 terminali, “cast” sözcüğündeki “ast” alt dizisini AST katmanı sanıyordu. Yeni adayda terminal ve yan JSON aynı `semantic` tanısını, gerçek **5. satır 5. sütundaki FOR** sözcüğünü gösteriyor. Hata kodu hâlâ genel `UXB_SEMANTIC_FAILED`; daha özgül hata kodu ayrı açık kapsamdır.

FreeBASIC'teki EACH yolu artık `Step3SetEachBindingDiagnostic diagnostic, errText, eachNode` ile gerçek AST düğümünü `UXBSemanticDiagnostic` kaydına ekliyor. Bu kayıt gate sonucundan main'e taşınıyor; terminal ve sidecar aynı `UXBDiagnostic` alanlarını kullanıyor. Metin içinden katman tahmini bu açık structured yolun yerine geçmiyor.

## İlk adayda altı başarısızlığın tek kökü

Program `tests/design_review_20261109/negative/dead_branch_text.uxb`:

```basic
PRINT FALSE ANDALSO CINT("5")
```

ANDALSO sağ tarafı çalışırken değerlendirmese de statik tip denetimi geçersiz CINT çağrısını reddetmelidir. Mevcut standarda göre CINT sayısal dönüşümdür; metinden sayı okumak VAL'in görevidir. Ret doğru; yeni adayda katman ve mesaj da doğrudur. Fakat altı motor yolunda hem terminal hem yan JSON kaynak konumu `line=0,col=0,known=false` kaldı. Beklenen gerçek CINT çağrısı, **1. satırdaki 21–30 sütun aralığıdır**. `known=true` ile sahte 1:1 yazmak da kabul edilmeyecektir.

İlk adayın izi: `src/type_binding/type_infer_expr.fbs:1764–1773` NOTTEXT hatasında `nodeIdx` mevcutken yalnız `errText` yazıp `Return 0` yapıyordu. `SemStep3SemanticTypeLayoutGate` içindeki `Step3ValidateExpressions` yolu tanı düğümünü doldurmadan dönüyordu; sonraki EACH bağlama yoluna hiç ulaşılmıyordu. Eksik düzeltme, bu gerçek çağrı düğümünü de yapılandırılmış tanı zincirine taşımaktı. Bu kapsam, oracle gevşetilmeden ayrı 889360 adayıyla ölçüldü ve yukarıdaki 78/78 sonuçla doğrulandı.

## Denetleyicinin sınırı ve bağımsızlığı

`tests/each_typed_20261116/audit_rejection_json.py` derleyici çağırmaz; mevcut koşucunun ham stdout ve sidecar kayıtlarını okur. Bitişik pretty-printedJSONnesnelerini `JSONDecoder.raw_decode` ile tek tek ayrıştırır; bozuk veya artık metni sessiz atlamaz. İlkERROR'un code/layer/phase/message_en/message_tr/source alanları tam eşleşmelidir. Kaynak hash'i, fiziksel satır/sütun ve kullanıcı programından çıkarılmış dar hata yeri ayrıca doğrulanır.

13 kaynak oracle'ı `DIAG_KAYNAK_ORACLE.json` içindedir; inceleme ajanı yeni uygulamayı okumadan kaynak programlarından çıkardı. Kayıtların SHA'sı `c8b6e69b5ac780a901d9740cc205cb4223f1ac3ccdb6aa4fc46a30b78f0017d9`. Eski D6 hamları üzerinde, derleyiciyi yeniden çalıştırmadan yapılan beklenen-kırmızı denetim 0/78 verdi: `D6_TANI_DENETLEYICI_BEKLENEN_KIRMIZI.json`. Bu, D6 tam test sonucunu değiştiren yeni dil koşusu değildir; eski tanı kusurlarının yeni kapıda yakalandığını gösterir.

54 semantik hücrede genel `UXB_SEMANTIC_FAILED` kodu sürer. Katman/konum eşliği, hata nedenine özgü kodların tamamlandığı iddiası değildir. RAG/indeks/model çalışması kapsam gereği durdurulmuştur; bu belgeler model eğitimi veya güncel RAG kabulü sayılmaz.
