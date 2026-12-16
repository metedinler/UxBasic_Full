#include <stdio.h>
#include <stdint.h>
#include <string.h>
#include <stdlib.h>
#include <math.h>
double uxb_val_ref(const char*, int, int*, int64_t*);
/* stdin: JSON satirlari yerine Python'un yazdigi ham satirlar */
int main(){ char *line=NULL; size_t cap=0; ssize_t n;
 while((n=getdelim(&line,&cap,0,stdin))>0){ if(line[n-1]==0) --n;
  int r; int64_t b; double v=uxb_val_ref(line,1,&r,&b); uint64_t bits; memcpy(&bits,&v,8); if(isnan(v)) bits=0x7ff8000000000000ULL;
  printf("%016llx\n",(unsigned long long)bits);} }
