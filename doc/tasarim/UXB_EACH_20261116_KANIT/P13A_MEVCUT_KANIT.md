# P13-a / S-030 A3 — mevcut kanıt denetimi

Tarih: 17 Kasım 2026. Kapsam: yalnız mevcut dosyaların okunması ve kaynak SHA ölçümü. Yeni test, build, servis veya RAG işlemi çalıştırılmadı. Production kaynak, test kaynağı ve ortak koordinasyon belgeleri değiştirilmedi.

## Beş kesin kaynak

| Kaynak | Bugünkü raw-byte SHA256 | Son gerçek yürütme kanıtı |
|---|---|---|
| `tests/task_provider_completion/ownership_cleanup/expression_catch_release.uxb` | `6f83160c9e62f59fbcb0a79dc9848007315b4d9b00594d543002d464f7b0e4af` | Son gerçek yürütmeye ait raw artifact bulunamadı; compiler/runtime/probe SHA bağı kanıtlanamıyor. |
| `tests/task_provider_completion/ownership_cleanup/expression_return_finally.uxb` | `31e269e79f3b5faf3b75d4a3ae97e9aa656ab744d5be3e9520fa407be0527124` | Son gerçek yürütmeye ait raw artifact bulunamadı; compiler/runtime/probe SHA bağı kanıtlanamıyor. |
| `tests/task_provider_completion/ownership_cleanup/expression_cancel_nested.uxb` | `ae639327ae94a0080ad3d55dbba279ce91c828a5c039978f24cb2dea6ce4d6f5` | Son gerçek yürütmeye ait raw artifact bulunamadı; compiler/runtime/probe SHA bağı kanıtlanamıyor. |
| `tests/s734_snapshot_lifecycle/return_finally.uxb` | `c5d0776d57a2d5f8e8a3a97248c1387469a4e9244408410913ae3f2fc37fe32a` | Son gerçek yürütmeye ait raw artifact bulunamadı; compiler/runtime/probe SHA bağı kanıtlanamıyor. |
| `tests/s734_snapshot_lifecycle/goto_finally.uxb` | `60fc2b8eb42a753895ed9c13e2de5bf493f98e7f7756caccf19b926e524b5716` | Son gerçek yürütmeye ait raw artifact bulunamadı; compiler/runtime/probe SHA bağı kanıtlanamıyor. |

Bu sonuç testlerin başarısız olduğu veya geçmişte hiç çalışmadığı anlamına gelmez. Mevcut disk kanıtlarıyla eski yürütmenin kaynak baytları, derleyici ve runtime/probe kimliği birlikte doğrulanamıyor. Tarihsel başarı sayısı yeni aday için kabul kanıtı değildir.

## Bulunan dar somut kanıt: yalnız semantic

`reports/knowledge_watch/cloud_training_d6_20261117/semantic_checks.json` içinde şu tam cache anahtarı var:

`d6acf124ecc93e3d9b11928da68ec9c8ac0d6046b7b95a00ec6dd11dafccee5d:uxb/tests/task_provider_completion/ownership_cleanup/expression_return_finally.uxb:31e269e79f3b5faf3b75d4a3ae97e9aa656ab744d5be3e9520fa407be0527124`

Kayıt exit=0. Aynı kaynak için raw manifest:
`reports/knowledge_watch/cloud_training_d6_20261117/sem_build/0f0f9a90fcc444d8/11_17_2026_03_50_45/json/run_manifest.json`.
`status=PASS`, parse=true, semantic=true; `execution.mode=none`, x64_emit/codegen/build=false. Yanındaki `logs/layer_events.log` tam kaynak yolunu gösteriyor. Bu, bugünkü kaynak SHA'sı ve D6 derleyici SHA'sına bağlı semantic kontroldür; runtime çalışması veya STRING temizliği kanıtı değildir. Runtime/probe hash bağı burada yoktur.

## Aynı adlı return_finally ayrımı

`build/each_owner_final_20261117/results.json` gerçekten build ve program çalıştırma adımlarını, exit=0 ve beklenen/gerçek `4097\n0\n0\n0` çıktısını içeriyor. Ancak kaynak **tests/each_typed_20261116/ownership/return_finally.uxb**; yukarıdaki s734 fixture'ı değildir.

- EACH kaynak SHA: `b55c2ecebde017e9890b2767d3bfd44d79099f4e65ea9e73e599a569d4d12577`.
- Compiler: `build/compilers/codex_p12_20261116/uxb.exe`, kayıtlı SHA `1c2650616d9340d31cbba3be37f0c05672f2e25a4062d3d9d9e320b20bc84b1a`.
- MIR-x64 ve AST-x64, 17 Kasım 00:07:28 / 00:07:32 build dizinleri ve ayrı yürütme adımları var.
- Staged probe runtime SHA: `96209f3e818277b2049d330e2cebb6e952b4ac85e716e551430cca2b26764e25`, `matchesConfigured=true`.
- Probe import library kayıtlı SHA: `faaaf44cc493e0758b28b9d0a5956bba8b920596c54006a5f51b91c860936856`.

Bu iki motorlu EACH sonucu, beş hedef fixture'a aktarılamaz. Yukarıdaki kimlikler mevcut raw sonuç dosyasında kayıtlı kimliklerdir; bu incelemede geçmiş executable yeniden çalıştırılmadı.

## D6 full4707 ve tarihsel iddiaların sınırı

`TAM_MODEL_D6ACF1_BITIS_DOGRULAMA.json` D6 EXE SHA eşleşmesini, 72 paket / 4707 kontrol başarısını ve 72 raw logu kaydediyor. `TAM_MODEL_D6ACF1_20261117.md.logs` altında beş hedefin ayırt edici tam adı/kökü için aramada eşleşme yok. `tests/run_all_model_tests.ps1` ve ilgili task wrapper kayıtlarında ownership_cleanup veya s734_snapshot_lifecycle kökü seçilmiyor. Dolayısıyla **full4707 bu beşi kapsıyor denemez**; yürütme kapsamına eklenmiş olduklarına dair kanıt bulunamadı.

`docs/control/TIP_DONUSUM_AILELERI_20261106.md:289` ve `ai_koordinasyon/SORULAR_CEVAPLAR.md:6615` compiler58/runtime15 için snapshot2/2, seçili CATCH15/15 ve iptal/sahiplik6/6 tarihsel sonuçlarını bildiriyor. Ancak atıf yapılan `reports/type_conversion_20261106/SON_KANIT.md`, `manifest.json` ve `reports/s030_handoff_20261105` dizinleri aktif uxb/reports altında yok. Parent reports içinde dar dizin taramasında da eşleşme bulunmadı. Bu nedenle söz konusu tarihsel sayılar tam beş fixture'ın son yürütmesini ve SHA zincirini kanıtlamıyor.

## İlerleme kararı

P13-a için bu beş fixture'ın mevcut adayla runtime kabulü **kanıt eksik** durumunda tutulmalı. Kaynak sahibi ayrı onaylı yeni çalışmada tam source SHA + compiler SHA + staged runtime/probe SHA + build ve run exit/stdout bilgilerini aynı manifestte kaydetmelidir. Bu denetim görevi kapsamında böyle bir çalışma başlatılmadı.
