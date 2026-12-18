// Finite BIGF/BIGD/BALL arithmetic. Fractions are exact until the rounding
// points in uxb_bigfp_mpfr.c. Never convert a significand to Number.
const __uxbFP = (() => {
  const zero = [0n, 1n];
  const abs = n => n < 0n ? -n : n;
  const add = ([a,b],[c,d]) => [a*d+b*c,b*d];
  const sub = ([a,b],[c,d]) => [a*d-b*c,b*d];
  const mul = ([a,b],[c,d]) => [a*c,b*d];
  const div = ([a,b],[c,d]) => {
    if (!c) throw Error('BIGFP division by zero');
    return c < 0n ? [-a*d,-b*c] : [a*d,b*c];
  };
  const max = (x,y) => sub(x,y)[0] > 0n ? x : y;
  const min = (x,y) => sub(x,y)[0] < 0n ? x : y;
  function decimal(input) {
    const m = /^([+-]?)(\d*\.?\d+|\d+\.)(?:e([+-]?\d+))?$/i.exec(String(input).trim());
    if (!m) throw Error('invalid BIGFP decimal');
    const exp = Number(m[3] || 0) - (m[2].split('.')[1] || '').length;
    if (Math.abs(exp) > 1000000) throw RangeError('BIGFP decimal exponent');
    const n = BigInt(m[2].replace('.','')) * (m[1] === '-' ? -1n : 1n);
    return exp < 0 ? [n,10n**BigInt(-exp)] : [n*10n**BigInt(exp),1n];
  }
  // Round to p significant digits in base 2 or 10. Direction zero is
  // nearest with ties to even. The other directions enclose both endpoints.
  function digits([n,d], p, base, dir) {
    if (!n) return [0n,0];
    const sign = n < 0n ? -1n : 1n;
    n = abs(n);
    let e = n.toString(base).length - d.toString(base).length;
    const radix = BigInt(base);
    if (e < 0) n *= radix**BigInt(-e);
    else d *= radix**BigInt(e);
    if (n < d) { n *= radix; e--; }
    const limit = radix**BigInt(p);
    n *= limit/radix;
    let q = n/d;
    const rem = n%d;
    if (dir ? (rem && dir*Number(sign)>0) :
        (2n*rem>d || (2n*rem===d && q%2n))) q++;
    if (q===limit) { q /= radix; e++; }
    return [q*sign,e-p+1];
  }
  function round(x,p,dir=0) {
    const [n,e] = digits(x,p,2,dir);
    return e<0 ? [n,1n<<BigInt(-e)] : [n<<BigInt(e),1n];
  }
  function format(x,p,dir=0) {
    const [n,e] = digits(x,p,10,dir);
    if (!n) return '0';
    const exp = e+p-1, s = abs(n).toString().replace(/0+$/,'');
    let body;
    if (exp < -4 || exp >= p) {
      body = s[0]+(s.length>1?'.'+s.slice(1):'')+'e'+(exp<0?'-':'+')+String(Math.abs(exp)).padStart(2,'0');
    } else if (exp<0) body = '0.'+'0'.repeat(-exp-1)+s;
    else if (exp+1>=s.length) body = s.padEnd(exp+1,'0');
    else body = s.slice(0,exp+1)+'.'+s.slice(exp+1);
    return (n<0n?'-':'')+body;
  }
  function error(mid,x,p) {
    return round(max(sub(mid,round(x,p,-1)),sub(round(x,p,1),mid)),p,1);
  }
  class Value {
    constructor(kind,prec,mid,rad=zero) {
      this.kind=kind;
      this.prec=prec;
      this.bits=kind==='BIGD'?Math.max(64,Math.floor(prec*Math.log2(10)+16)):prec;
      this.mid=round(mid,this.bits);
      this.rad=rad;
    }
    toString() {
      const p = this.kind==='BIGD'?this.prec:Math.floor(this.bits*0.30103)+2;
      const s = format(this.mid,p);
      if (this.kind!=='BALL') return s;
      const r = this.rad[0]?round(add(this.rad,error(this.mid,decimal(s),this.bits)),this.bits,1):zero;
      return s+' +/- '+format(r,p,1);
    }
  }
  function checkedBall(v) {
    // Native serialization uses a 65536-byte ASCII buffer including NUL.
    // Below 100000 bits, even two full significands and exponents fit.
    if (v.kind==='BALL' && v.bits>=100000 && v.toString().length>=65536)
      throw Error('BALL output buffer too small');
    return v;
  }
  function init(kind,text,precision=0) {
    let p = Number(precision);
    if (!Number.isInteger(p) || p>1000000) throw RangeError('BIGFP precision');
    if (kind==='BIGD') { if (p<1) p=80; }
    else if (kind==='BIGF'||kind==='BALL') { if (p<64) p=256; }
    else throw Error('unsupported BIGFP kind');
    const parts=String(text).split(' +/- ');
    const x=decimal(parts[0]), v=new Value(kind,p,x);
    if (parts.length>1) {
      if (kind!=='BALL'||parts.length!==2||parts[1].trim().startsWith('-')) throw Error('invalid BALL radius');
      v.rad=round(add(round(decimal(parts[1]),p,1),error(v.mid,x,p)),p,1);
    }
    return checkedBall(v);
  }
  function op(name,a,b) {
    if (name==='NEG') return new Value(a.kind,a.prec,sub(zero,a.mid),a.rad);
    if (!(a instanceof Value)) a=init(b.kind,a,b.prec);
    if (!(b instanceof Value)) b=init(a.kind,b,a.prec);
    if (a.kind!==b.kind) throw Error('mixed BIGFP kinds');
    const f={ADD:add,SUB:sub,MUL:mul,FDIV:div}[name];
    if (!f) {
      const d=sub(a.mid,b.mid)[0];
      const cmp={GT:d>0n,GE:d>=0n,LT:d<0n,LE:d<=0n,EQ:d===0n,NE:d!==0n};
      if (!Object.hasOwn(cmp,name)) throw Error('unknown BIGFP operation');
      return cmp[name]?-1:0;
    }
    const p=Math.max(a.prec,b.prec);
    if (a.kind!=='BALL') return new Value(a.kind,p,f(a.mid,b.mid));
    const bounds=v=>[round(sub(v.mid,v.rad),p,-1),round(add(v.mid,v.rad),p,1)];
    const x=bounds(a),y=bounds(b);
    if (name==='FDIV' && y[0][0]<=0n && y[1][0]>=0n) throw Error('BALL division by zero: divisor interval contains zero');
    const points=x.flatMap(i=>y.map(j=>f(i,j)));
    const lo=round(points.reduce(min),p,-1),hi=round(points.reduce(max),p,1);
    const mid=round(f(a.mid,b.mid),p);
    return checkedBall(new Value('BALL',p,mid,round(max(sub(mid,lo),sub(hi,mid)),p,1)));
  }
  return {init,op};
})();
