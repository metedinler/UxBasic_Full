const fs=require('fs'); eval(fs.readFileSync('uxbval.js','utf8')+';globalThis.uxbVal=uxbVal;');
const lines=fs.readFileSync(0,'utf8').split('\n'); const out=[];
const buf=new DataView(new ArrayBuffer(8));
for(const l of lines){ if(l==='') continue; const s=JSON.parse(l); const v=uxbVal(s); buf.setFloat64(0,v); let h=buf.getBigUint64(0).toString(16).padStart(16,'0'); if(Number.isNaN(v)) h='7ff8000000000000'; out.push(h); }
process.stdout.write(out.join('\n')+'\n');
