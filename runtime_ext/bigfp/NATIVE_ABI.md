# BIGFP x64 çalışma zamanı

KAPSAM-087 ile üretilen Windows x64 programları için derleyiciyle birlikte
uxb_bigfp.dll ve bağlantı kitaplığını güncelleyin. Yeni girişler
__uxb_rt_big_native_init, __uxb_rt_big_native_binop ve __uxb_rt_big_native_cmp.
KAPSAM-088 kapsamında temizleme noktaları üreten kod ayrıca
__uxb_rt_big_collect girişini kullanır. Önceki *_text girişleri eski
programlar için korunur.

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

## KAPSAM-088 bellek ölçümü

Aynı tür, hassasiyet ve değerdeki sonuçlar son kullanılan kayıtları paylaşabilir.
Önbellekteki bir kaydın yerini başka bir kayıt alsa da eski adresler geçerlidir.
En fazla 18 karakterlik BIGI sonuçlarında yalnız kesin ondalık metin tutulur.
Bir sonraki işlemde GMP sayısı bu metinden yeniden oluşturulur. Temizleme noktaları
olmayan programlarda ayrı sonuçlar kapanışa kadar tutulur.

Tek iş parçacıklı, yalnız ana yordamdan oluşan ve desteklenen basit komutlarla
sınırlı x64 programlarında derleyici canlı adresleri bildirir. AST yolunda
tamsayı FOR adımında genel değişkenler, MIR yolunda koşulsuz atlamalarda
genel ve yerel yuvalar ile geçiciler taranır. En çok 128 yuvalı noktalarda
256 kayda ulaşınca erişilemeyenler bırakılır. Dizi erişimi, dış çağrı,
ek yordam ve eşzamanlı çalışma içeren programlarda bu kapsam geçerli değildir.

__uxb_rt_big_collect derleyicinin özel çağrısıdır. Çağrı sırasında bütün
canlı adreslerin sağlanması ve başka hiçbir iş parçacığının kitaplığa
erişmemesi gerekir. Bildirilmeyen adresler çağrıdan sonra geçersiz olabilir.

Linux deposunun kökünde, kitaplıklar derlendikten sonra her ölçümü ayrı süreçte yapın.

```bash
gcc -O2 -Iruntime_ext/bigfp runtime_ext/bigfp/tests/native_memory.c \
    -Llinux/out/lib -luxb_bigfp -o /tmp/uxb_big_memory
LD_LIBRARY_PATH=linux/out/lib /tmp/uxb_big_memory repeated
LD_LIBRARY_PATH=linux/out/lib /tmp/uxb_big_memory distinct
LD_LIBRARY_PATH=linux/out/lib /tmp/uxb_big_memory distinct collect
```

Full 136 ile Windows x64 BALL bölmesi, sonuç metnine ek olarak durum
kodunu döndüren `__uxb_rt_big_native_binop_checked` kullanır. Beşinci
argüman çağıranın ayırdığı bir `int` adresidir. Hassasiyet operandlardan
alınır. NULL sonuçta yalnızca `UXB_BALL_ZERO_DIVISOR` kodu sıfırı içeren
böleni gösterir. Önceki `__uxb_rt_big_native_binop` imzası korunur.
Yeni programlar için DLL ve bağlantı kitaplığı birlikte derlenmelidir.

Full 139 ile Windows x64 BALL başlatması için
`__uxb_rt_big_native_init_checked(kind, value, precision, status)`
kullanılır. Son parametre çağıranın ayırdığı bir `int` adresidir.
Eski üç parametreli giriş korunur. BALL aritmetiği de durum kodlu
girişi kullanır. Çıktı sonlandırıcıyla birlikte 65.536 baytı aşarsa
sonuç NULL ve durum `UXB_BALL_SHORT_BUFFER` olur. Hassasiyet tek
başına ret nedeni değildir. Çok yüksek hassasiyetteki kısa değerler
geçerlidir. Yeni DLL ve import kitaplığı aynı kaynakla üretilmelidir.
