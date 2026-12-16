import sys, textwrap; sys.path.insert(0,'/home/claude/series')
from lib import *
W='/home/claude/series/work'
for name,f in [('js','src/codegen/js/runtime/js_runtime_embedded_generated.fbs'),('wasm','src/codegen/wasm/runtime/wasm_value_runtime_generated.fbs')]:
    t,_=read(f'{W}/{f}'); src=rev_embed(t)
    a=src.index('const uxbVal = '); a=src.rindex('\n',0,a)+1
    b=src.index('\n};',a) if name=='wasm' else src.index('\n  };',a)
    b=src.index('\n',b+1)
    open(f'/home/claude/gen/x_{name}.js','w').write(textwrap.dedent(src[a:b]))
