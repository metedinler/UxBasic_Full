# DECLARE / görev rutinleri / SHADOW değerlendirmesi (28.10.2026)

**İncelenen kaynak:** `uxb(20261027-214554).zip` (yüklenen arşiv). Kaynak kodda hiçbir değişiklik yapılmadı; bu yazı bir **analiz ve karar önerisidir**, yama değildir.

## 1. Doğrulanmış durum

- `src/parser/parser/parser_stmt_decl_proc.fbs:226-284`: `ParseDeclareStmt` yalnız `SUB` ve `FUNCTION` kabul eder; `DECLARE EVENT`, `DECLARE THREAD`, `DECLARE PIPE`, `DECLARE PARALEL` bugünkü sözdizimi değildir.
- `src/parser/parser/parser_stmt_event_pipe.fbs:104-266`: dört görev türü `ParseNamedSlotHeader` ile **aynı** tipli parametre gramerini (`ParseParamList`) kullanır. `PIPE` eski parantezsiz giriş biçimine de izin verir. `PIPE/THREAD/PARALEL` dönüş tipi alabilir; `EVENT` sonuç tipi bildiremez.
- `src/semantic/semantic_declare.fbs:67-259`: S-544 kapısı yalnız `SUB_STMT/FUNCTION_STMT` ve `DECLARE_SUB_STMT/DECLARE_FUNCTION_STMT` düğümlerini toplar. Anahtarı `kapsamlı ad/parametre sayısı`dır. Tanım kullanımdan önceyse DECLARE gerekmez; adı hiç tanımlanmamış çağrıyı bu kapı yakalamaz; sınıf metotları ve görev yordamları kapsam dışıdır.
- `src/semantic/semantic_pass_tail.fbs:65-135`: `SemValidateOverloadResolution` ayrı bir geçitte bildirimin ve tanımın imzasını karşılaştırır; yalnız SUB/FUNCTION ailelerine bakar. Ön bildirim kapısı ile tam-imza geçidi farklıdır.
- `src/semantic/semantic_pass_tail.fbs:1684`: `SemValidateDeclareBeforeUse` semantik geçide bağlanmıştır.
- `src/parser/parser/parser_stmt_decl_proc.fbs:21-26`: `ParserRoutineNameIsReserved()` üst düzey rutin adlarıyla namespace/module rutin adlarını ayırır; S-128 kararı burada uygulanır.
- `src/semantic/mir_lower_expr.fbs:263,1782` ve `src/type_binding/type_infer_expr.fbs:536,1771`: nitelikli namespace işlevi çözümlenmesi için mevcut kod yolları var. Bu, `S.Left()` fikrini mümkün kılar; **altı motor paritesi yeniden ölçülmedi**.
- `ai_koordinasyon/SORUN_TAKIP.md` S-395, S-544 ve S-288 kayıtları: mevcut durumla tutarlı. S-544 kaynakta kapanmış, görev ailesi S-395 kapsamına bırakılmıştır.

**Bu arşivde** `bin/`, `tests/`, `reports/` yok: Windows derleyicisiyle test veya güncel rapor yeniden çalıştırılamadı. `CANLI_TAKIP` metni, arşivde olmayan raporlara referans veriyor; geçmiş PASS adetleri bu arşivin çalıştırılmış kanıtı olarak kullanılmaz.

## 2. DECLARE için tasarım ayrımı

Mevcut karar **kullanımdan önce bildirim** (tanım önceyse bildirim isteğe bağlı) iken kullanıcı 28 Ekim'de **bütün alt yordam türlerinde zorunlu ön bildirim** istiyor. Bu yeni bir politika/geri uyumluluk kararıdır, S-544'ün eski onaylı kapsamının sessiz genişletmesi değildir. Mevcut testlerin ve kütüphanelerin gövde öncesi `DECLARE` eklenerek taşınması gerekir.

Hedef yüzey (henüz derlenmez):

```basic
DECLARE SUB Selam(x AS I32)
DECLARE FUNCTION Topla(a AS I8, b AS I8) AS I16
DECLARE EVENT Bildirim(kod AS I32)
DECLARE PIPE Uret(x AS I32) AS I32
DECLARE THREAD Calis(x AS I32) AS I32
DECLARE PARALEL Hesapla(x AS I32) AS I32
```

`PARALEL` dilde tek L ile kanoniktir. Görev türlerinde `AS T`, değer döndüren PIPE ve görev sonucuna ait TASK OF T sözleşmesinin etkisiyle eşleştirilmelidir; EVENT dönüş tipi olamaz. `EVENT` hem bildirimin hem gövdenin zorunlu olup olmayacağını ayrıca kararlaştırmalıdır. `SLOT` farklı kayıt/kontrol deyimleri içerir: kullanıcının altı tür listesinde **yoktur**, S-395'in geçmiş önerisinde bulunduğu için ayrı karara bırakılmalıdır.

Önerilen merkezi adlandırma: `(scoped_name, routine_kind, arity, formal_param_types, BYVAL/BYREF, result_type, generic_params, attrs)` ve bildirim-tanım uyuşması. Kaynakta ön bildirim anahtarı yalnız ad ve arite olduğundan daha zengin imza uyumu **mevcut overload kapısıyla tutarlı** tanımlanmalı. Genel eşleme, daha fazla imzaya izin verme kararı değildir.

Önerilen tanılar (isimler yeni öneridir): `UXB_DECLARE_REQUIRED`, `UXB_DECLARE_KIND_MISMATCH`, `UXB_DECLARE_SIGNATURE_MISMATCH`, `UXB_DECLARE_MISSING_DEFINITION`; yabancı C/FFI bildirimi ve sınıf metodu için açık istisna ya da ayrı kural gerekir. Tüm modlar ortak semantik kapıdan geçmeli; motorlar bildirimin kendisini çalıştırılabilir bir gövde sanmamalıdır.

## 3. SHADOW + NAMESPACE düşünce deneyi

Hedef (şu an sözdizimi desteği yok):

```basic
NAMESPACE S
    DECLARE FUNCTION Left(a AS I8, b AS I8) AS I16 OF SHADOW
    FUNCTION Left(a AS I8, b AS I8) AS I16 OF SHADOW
        RETURN a + b
    END FUNCTION
END NAMESPACE

PRINT Left("Merhaba", 3)  ' builtin: Mer
PRINT S.Left(3, 4)         ' namespace içi kullanıcı işlevi: 7
```

`OF SHADOW` yeni bir namespace **değildir**. Mevcut `NAMESPACE S` gerçek ayrımı oluşturur; `SHADOW` olası bir bildirim niteliğidir. Bu iki ismi kullanmak için SHADOW zorunlu mu, yoksa nitelikli namespace zaten yeterli mi? Karar gerekli. Zorunlu kılınırsa aynı nitelik DECLARE ve FUNCTION üzerinde bulunmalıdır. `OF` yeni anahtar sözcük olmak zorunda değildir (`TASK OF` zaten bağlamsal sözdizimidir).

Böyle bir model `S.Left` ile `Left` arasında ayrım sağlar, **ama eski S-288'in küresel `FUNCTION Left` testini değiştirmeden geçirmez**. S-288 için ya varsayılan gölgeleme/çözümleme politikası ya da bilinçli açık hata kararı ayrıca gereklidir. Var olan `USING` yolunda S-271 sessiz çakışma nedeniyle `USING S` üzerinden örtük kazanım varsayılmamalıdır.

## 4. İlgili S kayıtlarının koordinasyon durumu

| Kayıt | Arşivdeki ilk durum | Bu iş için anlamı |
|---|---|---|
| S-128 | YAPILDI-DOGRULANDI | Ayrılmış sözcük ve ad politikası; yeniden açılmaz, çelişki analizi yapılır |
| S-187 | DURUM YOK / eski gözlem | DECLARE + tanım yinelenme hatası; yeni S-544 kabulüyle yeniden değerlendirilmeli |
| S-223 | ACIK | Arity overload AST↔MIR davranış farkı |
| S-271 | ACIK | USING çakışması, sessiz ilk-kazanan |
| S-288 | KARAR-BEKLIYOR | Yerleşik ve kullanıcı `LEFT` çözümleme politikası |
| S-306 | ACIK | PIPE çağrı türü motor farkı |
| S-329 | ACIK | Hiç tanımlanmamış çağrı ortak erken ret eksik |
| S-338 | ACIK | PIPE yineleme ve THREAD doğrudan çağrı davranışı |
| S-354 | ACIK | İç içe MODULE/NAMESPACE tam-nitelikli kullanım |
| S-395 | ACIK | Görev ailesinin DECLARE sözdizimi yok |
| S-400 | ACIK | Dış FFI THREADSAFE üst verisi |
| S-544 | YAPILDI-DOGRULANDI | Yalnız tanımdan önce kullanım kuralı tamamlandı; yeni mutlak kural ayrı karardır |
| S-545 | YAPILDI-DOGRULANDI | WASM host-call sessiz başarısı kapandı; S-329 açık |
| S-620 | KARAR-BEKLIYOR | Tarihsel Stage-0 kaynağı yeni lehçe/DECLARE ile derlenmiyor |

S-030 sağlayıcı işleri ayrıca `CANLI_TAKIP.md` içinde birinci öncelik olarak tanımlı; bu inceleme o yürütme işi veya model kapsamı için kapanış kanıtı değildir.

## 5. Karar gerektiren başlıklar ve öneriler

1. **K-DECLARE-01:** Bildirim, tanım önce gelse bile *bütün* altı tür için zorunlu mu? Kullanıcının 28.10 önerisi EVET; geriye dönük kaynak uyumluluğunun bilinçli olarak değişeceği kayda geçirilmeli.
2. **K-DECLARE-02:** `EVENT` ve `PIPE` için yalnız başlıkla tanımlanan mevcut tek satırlık biçimler bildirim mi tanım mı? `ParseNamedSlotHeader` bugün `END <kind>` bulunmadığında blok düğümü döndürüyor; bu ikisi karışmamalı.
3. **K-DECLARE-03:** `THREAD/PARALEL` dönme sözleşmesi: `AS T`, `TASK OF T`, `SPAWN`, `RETURN`, `JOIN` ve `CODEPTR` tanımları ortak imzada nasıl temsil edilecek?
4. **K-DECLARE-04:** Sınıf `METHOD`, interface sözleşmesi, generic/overload ve dış `DECLARE ... LIB` muafiyetleri; kullanıcının saydığı altı türün dışına politika taşınmamalı.
5. **K-SHADOW-01:** `OF SHADOW`, `NAMESPACE` içinde yalnızca açık niyet etiketi mi, yoksa nitelikli çağrıyı etkinleştiren ayrı bir izin mi?
6. **K-SHADOW-02:** Küresel `FUNCTION Left` ve yalın `Left()` için S-288'in değiştirilmeyecek testini karşılayacak politika seçimi.
7. **K-TRACK-01:** 27 Ekim koordinasyonunda S-187'nin statüsü metinde boş. Güncel derleyici kabul raporuyla uzlaştırma yapılmalı; dosya yalnız tarihsel eski hatayı söylüyor.

## 6. Sınama ve kabul önerisi

Her tür için 1) `DECLARE + definition` pozitif, 2) eksik DECLARE negatif, 3) farklı arite/tür/BYREF/dönüş negatif, 4) bildirildi ama gövde yok negatif (hariç dış LIB), 5) iki kez bildirim/gövde negatif, 6) namespace nitelikli çağrı, 7) INCLUDE sıra ve karşılıklı özyineleme, 8) AST/MIR/x64/JS/WASM/legacy AST-x64 rota paritesi. EVENT çoklu SLOT, PIPE dönüş, THREAD/PARALEL SPAWN ve TASK OF ayrıca sınanmalı. SHADOW için `S.Left(3,4)` ve yerleşik `Left("Merhaba",3)` eşzamanlı kullanım ile özgün S-288 programının sonucunu **ayrı** test et.

**Kritik öneri:** Şimdilik S-544'ü tekrar 'açık' yapma, S-395/S-288/S-271/S-329'u ilgili açık kayıtlar olarak koru; mutlak DECLARE politikasına yeni karar/çalışma alt maddesi oluştur. Kaynak, ikili ve mevcut kabul kayıtları korunmalı.
