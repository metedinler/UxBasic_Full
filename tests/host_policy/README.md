# Win64 derleyici ve çalışma zamanı denetimleri

Depo kökünde Win64 derleyicisi, MinGW-w64, Wine, Python 3 ve timeout ile çalıştırın.
İkinci dizinde MinGW için libarchive, zstd, libcurl, SQLite, libffi ve bağımlılıklarının
bin, include ve lib dizinleri bulunmalıdır. QuickJS kaynağı depodan derlenir.

```sh
WINE=wine64 bash tests/host_policy/run_win64.sh /path/to/uxb.exe /path/to/mingw64
```

Derleme ortamı UXB_PUBLIC_ENV değişkeninde noktalı virgülle ayrılmış, yayımlanması
onaylanmış adları tanımlayabilir. Varsayılan liste boştur. İzin verilen değerler
kaynakta kullanılabildiği için gizli anahtarları bu listeye koymayın. CONFIG_FILE
ve paket girdilerini ana kaynak dizininde tutun. Bu dizine yalnızca proje ile
paylaşılacak dosyaları koyun. Kaynağın SAFE_PATHS OFF kullanması artık hatadır.
Derleme araçlarını kaynak dışından UXB_CC, UXB_CXX, UXB_ASM ve UXB_LINK ile seçin.

Arşiv hedefi önceden oluşturulmuş, ayrı ve yazılabilir bir dizin olmalıdır.
Var olan dosyaların üzerine yazılmaz. Üretim sınırları 10.000 girdi, girdi başına
128 MiB, toplam 512 MiB, 256 kat açılma, 60 saniye ve 64 MiB boş alan payıdır.
Testte düşük sınırlar kullanılır. Zstandard çıktı sınırı 128 MiB ve 512 kat,
HTTP yanıt sınırı 32 MiB'dir. QuickJS varsayılan süresi 30 saniyedir. Ana uygulama
süreyi değiştirebilir. Sıfır süre sınırı kapatır. C içinde bekleyen bir dış çağrıyı
QuickJS kesemez. Test betiği bu nedenle her deney için ayrıca 60 saniye tanır.

SQLite köprü testi iki canlı kaynak sınırı altında 65.536 hazırlama ve sonlandırma
döngüsü çalıştırır. Üretim sınırı köprü başına 8.192 SQLite kaynağıdır. Bağlantıyı
kapatmak bağlı deyimleri de sonlandırır. Diğer kitaplıkların ödünç işaretçileri
için sahiplik varsayılmaz. Çalışma sonunda uxffi_clear_handles veya uxffi_shutdown
çağrısı gerekir. Paylaşılan bir süreçte ayrı iş yüklerini birbirinden yalıtmak için
ayrı süreçler kullanın.
