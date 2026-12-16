# CL-01 kapsam ve hedef bağlama sınırları

17 Kasım 2026. Bu programlar yeni EACH atama kapısının kaynak incelemesindeki sınırlar için hazırlandı; henüz yeni adayda çalıştırılmadı. Kaynak sahibi ayrı aday verince gerçek sonuçlar kaydedilir.

Üstteki üç program olumlu: yerel parametre global aynı adlı değişkenin önündedir; SUB içinden global ARRAY görülür ve gerçek2/3 indisleri I64 hedefte korunur; iki rutinin aynı adlı ama farklı tip/bound dizileri kendi değerlerini dolaşır. Son örnek yalnız frontend reddini değil, metadata'nın doğru diziyle tüm yürütme yollarında eşleşmesini de sınar. ARRAY cursor'ı çalışma zamanı integer ifadesidir; çıplak literal gibi ele alınarak I8 daralmasına izin verildiği varsayılmaz.

`negative` programları frontend'de normal atamayla aynı tanıyı bekler: global ARRAY'in128/129 gerçek runtime integer indisinin I8'e açık-cast gereksinimi; parametrede F64→I32 daralması; iki rutinde aynı adlı farklı tip ARRAY; global STRING ARRAY'in numeric hedefi; CONST değer/sıra hedefi. ARRAY cursor kontrolü için literal-range iletisi dayatılmaz; kaynak sahibinin mevcut I32/I64 atama kapısı kullanılır. Beklentiler `negative/cases.json` içindedir. Bir parser hatası, missing DLL, timeout veya farklı tanı beklenen tür reddi sayılmaz. Retler olumlu dil özellik desteği sayılmaz.

Dördüncü olumlu program `array_widening.uxb`: I32→F64, F32→F64 ve U8→U32 izinli atamalarının FOR/DO EACH ARRAY yolunda aynı sayıları üretmesi gerekir. Kaynak ve hedef tipini bilmeden yalnız ham bit/stride taşımak doğru dönüşüm değildir. Donmuş eski aday ve nihai aday ayrı çıktılarda karşılaştırılır.

Beşinci olumlu `source_shadow.uxb`, global ARRAY ile aynı adlı yerel skaler/PARAM kaynak ifadesini sınar: görünür skaler tek öğedir, global dizinin elemanları yanlışlıkla dolaşılmamalı. FOR ve DO sonuçları7,7,9,9; global dizi100,200 olarak korunur.
