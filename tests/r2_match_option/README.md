# MATCH ve OPTION OF I32

```basic
DIM n AS OPTION OF I32 = Some(-17)
MATCH n
    CASE Some(v) WHEN v < 0 THEN PRINT v
    CASE Some(v) THEN PRINT 0
    CASE NONE THEN PRINT "empty"
END MATCH
```

Sonuç `-17`. Kaynak bir kez okunur. Kolun adı yalnızca kendi WHEN
koşulunda ve gövdesinde geçerlidir. Başarısız eşleşmenin koşulu
çalışmaz. WHEN koşulu yanlışsa sıradaki kola geçilir. ELSE yoksa
koşulsuz Some ve NONE kolları gerekir. Koşullu kollar bu zorunluluğu
karşılamaz. Açık değer aralıklarında ELSE zorunluluğu devam eder.

Denetimler deyim olarak kullanılan MATCH içindir. RESULT, diğer
yük türleri ve ifade olarak kullanılan MATCH bu kapsamın dışındadır.

```sh
python tests/r2_numeric_surface/check_match_option.py COMPILER RUN/match_option
python tests/r2_numeric_surface/check_pattern_ast.py COMPILER RUN/pattern_ast
```
