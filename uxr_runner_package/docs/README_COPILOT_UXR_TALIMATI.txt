COPILOT UYGULAMA TALİMATI - UXR RUNNER
=====================================

1. Bu paketten tools/uxr.py dosyasını uxb/tools/uxr.py içine kopyala.
2. Mevcut uxb_differential_project_runner.py, uxb_expected_runner.py, uxb_runs_deep_analyzer.py dosyalarını silme.
3. UXR yeni ana hızlı koşucu olacak; eski araçlar merkez hizmet olarak kalacak.
4. Manifest için uxb/tests/expected/uxr_tests.csv üret.
5. Hızlı koşu için:
     python uxb/tools/uxr.py run --root . --quick
6. Tek test için:
     python uxb/tools/uxr.py run --root . --ids 7
7. Grup için:
     python uxb/tools/uxr.py run --root . --groups operator,preprocess
8. Eski run analizi için:
     python uxb/tools/uxr.py reverse --root . --runs uxb/_work/projects/default/runs
9. Testler sahte PASS üretmeyecek.
10. Toolchain yoksa bunu açık yazacak; fail saklanmayacak.
11. Her testin feature_family ve required_layers alanlarını doldur.
12. Full Surface Parity için lexer keyword matrix ve UXR sonuçları beraber okunacak.
