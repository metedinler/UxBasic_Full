#!/usr/bin/env python3
import os,sys,time
from pathlib import Path
assert sys.argv[1:] == ['two words']
for i in range(300):
    if Path("parent.txt").exists():
        Path("child.txt").write_text(str(os.getpid()))
        break
    time.sleep(.01)
