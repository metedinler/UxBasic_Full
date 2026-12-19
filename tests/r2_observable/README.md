# Eşzamanlı sayısal abonelikler

D30-26 örneğinde kaynak bir sayı yayınlar. V5 önerisindeki
`==>` ile yazılan blok yalnız değer geldiğinde çalışır.

```basic
DIM sensor AS OBSERVABLE OF F64
DIM subA AS SUBSCRIPTION = sensor.Subscribe(x ==> BEGIN PRINT x END)
sensor.Emit(32.5)
subA.Dispose()
sensor.Emit(3.5)
```

Ekrana yalnızca `32.5` gelir. Birden fazla abone varsa Emit argümanı
bir kez hesaplanır. Abone kalmadığında da argüman değerlendirilir.
Bir aboneliği iki kez kapatmak geçerlidir. Kaynağın Complete veya
Dispose işleminden sonra Emit çağrısı UXB_OBSERVABLE_CLOSED üretir.

İlk kapsam ana programdaki I32 ve F64 kaynaklarıyla ve tek öğeyi
yazdıran, dış değişken yakalamayan bloklarla sınırlıdır. Her abonelik
mevcut EVENT yolunda ayrı bir işleyiciye dönüşür. İletim eşzamanlıdır.
Program ömrü boyunca tutulan durum için birer bayrak kullanılır.
Bu biçimde yeniden çağırma veya bekleyen olay kuyruğu yoktur. Genel
geri çağrılar, Error bildirimi, kuyruk taşması, eşzamanlı kapatma ve
zamanlayıcı davranışı ayrıca uygulanmalıdır.

```sh
python tests/r2_numeric_surface/check_observable.py COMPILER RUN/observable
python tests/r2_numeric_surface/check_observable_ast.py COMPILER RUN/observable_ast
```
