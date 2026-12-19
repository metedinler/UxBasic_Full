# Tarayıcı ve Canvas denetimi

`python tests/r2_numeric_surface/check_canvas.py bin/uxb.exe build/canvas`
için Python Playwright, Chromium, Node ve wat2wasm gerekir. Çıktı
dizini yeni olmalıdır.

[Mevcut çizim örneği](../browser/03_canvas_rect.bas) JS ve WASM olarak
derlenir. Test boş bir Chromium sayfasında gerçek Canvas2D kullanır.
800×600 boyutunu, dolu dikdörtgenin iki iç ve iki dış pikselini, yazı
alanında boyalı piksel bulunduğunu sınar. Aynı çıktılar DOM bulunmayan
Node ortamında başarısız olmalıdır.

* JS programı Canvas sağlayıcısını içerir.
* WASM için [ortak çalışma zamanı](../../runtime/js/common/ux_runtime_core.js)
  ile üretilen `ux_wasm_runtime.js` yüklenir. WebAssembly örneği
  `uxbWasmImports` ile başlatılır. Metin üçüncü argümandaki dize
  kimliğinden okunur.
* Yerel dört profil çizim sağlayıcısı olmadığında UXB_BROWSER_REQUIRED
  verir. Kullanıcı aynı adda bir yordam tanımlamışsa kendi imzası geçerlidir.
* SCREEN iki tamsayı, FILLRECT dört tamsayı, TEXT iki tamsayı ve STRING
  alır. Bunlar deyimdir. Sayı, tür ve ifade bağlamı hataları altı
  motorda ayrı denetlenir.

`python tests/browser/check_webgpu.py build/webgpu.json` tarayıcı
kütüphanesini ayrı sınar. Yalnız bu yalıtılmış Chromium testinde
SwiftShader ve deneysel WebGPU açılır. Ağ istekleri Playwright
tarafından yerel, sabit üç modülle yanıtlanır veya engellenir.
Bu ölçüm fiziksel GPU ya da BASIC'ten WebGPU çağrısı kanıtı sağlamaz.
