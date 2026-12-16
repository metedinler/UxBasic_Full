# BIGFP x64 çalışma zamanı

KAPSAM-087 ile üretilen Windows x64 programları için derleyiciyle birlikte
uxb_bigfp.dll ve bağlantı kitaplığını güncelleyin. Yeni girişler
__uxb_rt_big_native_init, __uxb_rt_big_native_binop ve __uxb_rt_big_native_cmp.
Önceki *_text girişleri eski programlar için korunur.

Sekiz baytlık yuvada yazdırılabilir metnin adresi bulunur. Çalışma zamanı
bu adresten özgün GMP veya MPFR değerini bulur. Atama adresi kopyalar.
İki farklı hassasiyetle işlem yapılırsa sonuç yüksek olanı kullanır.
BIGF ve BALL için birim bit, BIGD için ondalık basamaktır.
Makine sayısı karşı operandın hassasiyetiyle okunur.

Yeni girişlerin verdiği metinler değiştirilemez. Çağıran bunları serbest
bırakmamalıdır. Kitaplık, tutamaçları ve metinleri kapanışta temizler.
Uzun döngülerde bellek tüketimi üretilen sonuç sayısıyla artabilir.

Linux üzerinde çapraz derleme ve Wine doğrulaması Linux deposunda
linux/README.md içinde anlatılır. Windows paketindeki MinGW-w64 derlemesi
MSYS2 MINGW64 ortamındaki GMP 6.3.0-3 ve MPFR 4.2.2-4 ile sınandı.
Bağımlılıklar libmpfr-6.dll, libgmp-10.dll, libgcc_s_seh-1.dll ve
libwinpthread-1.dll ayrıca sağlanmalıdır. Paket yalnız BIGFP kitaplığı
ve bağlantı dosyasını içerir.
