// Eşlik testi: uxb_val_ref(LEGACY) == native uxb_val_parse (S-737) bit-bit
#include <cstdint>
#include <cstring>
#include <cstdio>
#include <cstdlib>
#include <string>
#include <cmath>
#include <limits>
#include <random>
namespace oracle {
#include "patched_body.inc"
}
extern "C" double uxb_val_ref(const char*, int, int*, int64_t*);
static uint64_t B(double d){uint64_t b; memcpy(&b,&d,8); return b;}
static int cmp1(const std::string& s, int verbose){
  oracle::UxbValResult o = oracle::uxb_val_parse(s.c_str());
  int r; int64_t bits; double v = uxb_val_ref(s.c_str(), 1, &r, &bits);
  bool ok = (o.radix == (bool)r) && (o.radix ? o.bits == bits : true) && B(o.number) == B(v);
  if(!ok && verbose) printf("FARK [%s] oracle radix=%d bits=%lld num=%.17g | ref radix=%d bits=%lld num=%.17g\n", s.c_str(), o.radix, (long long)o.bits, o.number, r, (long long)bits, v);
  return ok;
}
int main(){
  const char* fixed[] = {"&HFFFFFFFF","&H7FFFFFFFFFFFFFFF","&HFFFFFFFFFFFFFFFF","&H","&HZZ","&H1F zz","-&H1F","&H 1F","&B102","&O19","1.5e2x","1d2",".5","+7",
   "inf","INF","-inf","+Infinity","nan","-NaN","  inf","infx","1.#INF","1.#QNAN"," -Inf 5","5 inf",
   "&H1F","&hff","&O17","&B101","  42","12abc","ic","-5","2.75","1e3","0x1F","",
   "0","-0","00012.5000","1e","1e+","1E-3","5.",".","-.","+",".e5","1.7976931348623157e308","1e309","4.9e-324","2.4703282292062327e-324","\t\n\r 3",
   "123456789012345678901234567890","0.000000000000000000000000000001234","9007199254740993","&H10000000000000001", nullptr};
  int fails=0, n=0;
  for(int i=0; fixed[i]; i++){ n++; if(!cmp1(fixed[i],1)) fails++; }
  std::string longs(5000,'9'); n++; if(!cmp1(longs,1)) fails++;
  std::string longf = "0." + std::string(3000,'0') + "1e3000"; n++; if(!cmp1(longf,1)) fails++;
  std::string mid = "1." + std::string(900,'0') + "1"; n++; if(!cmp1(mid,1)) fails++;
  // halfway + tiny tail beyond 800 sig digits (sticky check)
  std::string hw = "9007199254740993" + std::string(1200,'0') + "1e-1200"; n++; if(!cmp1(hw,1)) fails++;
  std::mt19937_64 g(20261117);
  const char alpha[] = "0123456789.eEdD+-&HhOoBbxX _abcfZ\t";
  int rnd = 300000, rfail=0;
  for(int i=0;i<rnd;i++){ int len = g()%14; std::string s; for(int j=0;j<len;j++) s.push_back(alpha[g()%(sizeof(alpha)-1)]); if(!cmp1(s, rfail<5)) rfail++; }
  // long random digit strings
  for(int i=0;i<20000;i++){ std::string s = (g()%2)?"-":""; int a=1+g()%40; for(int j=0;j<a;j++) s.push_back('0'+g()%10); if(g()%2){ s.push_back('.'); int b=g()%40; for(int j=0;j<b;j++) s.push_back('0'+g()%10);} if(g()%2){ s+= "e"; s+= std::to_string((long long)(g()%700)-350);} if(!cmp1(s, rfail<5)) rfail++; }
  printf("sabit: %d/%d esit | rastgele: %d/%d esit\n", n-fails, n, rnd+20000-rfail, rnd+20000);
  return (fails||rfail)?1:0;
}
