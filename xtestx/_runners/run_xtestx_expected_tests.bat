@echo off
python %~dp0run_xtestx_expected_tests.py --root %~dp0..\.. --tests %~dp0.. %*
