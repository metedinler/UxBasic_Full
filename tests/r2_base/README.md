# BASE ile tekli kalıtım yolu

D30-15 kapsamında her yol bileşeni bir üst sınıfı gösterir. [Örnekte](base_path.uxb)
Child, Parent sınıfından ve Parent da Grand sınıfından türetilmiştir.

```basic
DIM d AS Child = NEW Child()
BASE(d, Parent.Grand).amount = 19
PRINT d.amount
```

Nesne kopyalanmaz. BASE bir alanın veya dışarıya açık bir örnek yönteminin
alıcısı olarak kullanılabilir. Sanal yöntem çağrısı türemiş nesnenin
geçersiz kılma kuralını izler. Bir adımın atlanması, türemiş sınıfa
ait üyenin üst sınıfta aranması ve görünümün tek başına kullanılması
reddedilir. Alanlar olağan erişim denetimine tabidir. Var olan Base
işlevi aynı adla çalışmayı sürdürür.

```bash
python tests/r2_numeric_surface/check_base.py bin/uxb.exe build/r2-run/base
```

Bu test yalnız tekli kalıtımı kapsar. Elmas kalıtım, birden çok doğrudan
taban, ayrı bir değerde tutulan görünüm ve SUPER[A.G] bu ölçümle doğrulanmaz.
