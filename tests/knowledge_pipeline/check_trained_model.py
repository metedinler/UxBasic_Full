"""Exercise local trained coder; reuse the six-engine acceptance runner."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import urllib.request

ROOT=Path(__file__).resolve().parents[2]
CASES={
    "sum": ("İki I32 değişkene 20 ve 22 ata ve toplamlarını PRINT ile yazdır.","42"),
    "function": ("İki I32 parametre alıp I32 döndüren Topla FUNCTION yordamı yaz. Sonucu RETURN ile döndür. PRINT Topla(5, 7) çağır.","12"),
    "loop": ("DIM ile I32 toplam ve i tanımla. FOR i = 1 TO 10 döngüsünde toplam değişkenine i ekle. NEXT ile döngüyü bitir, toplamı PRINT ile yazdır.","55"),
}

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--model",default="uxb-coder")
    parser.add_argument("--compiler",type=Path,required=True)
    parser.add_argument("--runtime",type=Path,required=True)
    parser.add_argument("--output",type=Path,required=True)
    args=parser.parse_args()
    source=ROOT/"tests/knowledge_pipeline"/("generated_"+args.output.name)
    source.mkdir(exist_ok=True)
    args.output.mkdir(parents=True,exist_ok=True)
    manifest={}; evidence=[]
    for name,(task,expected) in CASES.items():
        body={"model":args.model,"stream":False,"keep_alive":"5m",
              "messages":[{"role":"system","content":"Sen uXBasic dilinde kod üreten bir yardımcısın. Açıklama yazma. JSON nesnesinin code alanında yalnız çalıştırılabilir uXBasic kodu döndür. Değişken türü I32 yazılır."},
                          {"role":"user","content":task}],
              "format":{"type":"object","properties":{"code":{"type":"string"}},"required":["code"]},
              "options":{"temperature":0,"seed":7,"num_ctx":2048,"num_predict":300,"num_thread":2}}
        req=urllib.request.Request("http://127.0.0.1:11434/api/chat",data=json.dumps(body).encode(),headers={"Content-Type":"application/json"})
        with urllib.request.urlopen(req,timeout=600) as r: result=json.load(r)
        code=json.loads(result["message"]["content"])["code"]
        if not code.strip():raise RuntimeError("Empty model program")
        (source/(name+".uxb")).write_text(code+"\n",encoding="utf-8")
        evidence.append({"case":name,"task":task,"request":body,"response":result,"source_sha256":hashlib.sha256((code+"\n").encode()).hexdigest()})
        manifest[name]={"output":expected}
        print(name,code,flush=True)
    (source/"cases.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding="utf-8")
    (args.output/"generation.json").write_text(json.dumps(evidence,ensure_ascii=False,indent=2),encoding="utf-8")
    command=[sys.executable,str(ROOT/"tests/turkce_ad/run_tests.py"),"--uxb",str(args.compiler.resolve()),"--test-root",str(source),"--output",str((args.output/"execution").resolve()),"--native-runtime-dir",str(args.runtime.resolve()),"--temp-builds","--jobs","2"]
    print("Running existing six-engine acceptance",flush=True)
    return subprocess.run(command,cwd=ROOT).returncode

if __name__=="__main__":raise SystemExit(main())
