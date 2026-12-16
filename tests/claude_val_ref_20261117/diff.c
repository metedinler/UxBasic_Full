#include <stdio.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
double uxb_val_ref(const char*, int, int*, int64_t*);
static void fmt(char*o,double v,int r,int64_t b){ if(isnan(v)) strcpy(o,"NaN"); else if(r) sprintf(o,"%lld",(long long)b); else sprintf(o,"%.17g",v);}
int main(int c,char**a){ char line[512];
 while(fgets(line,sizeof line,stdin)){ line[strcspn(line,"\n")]=0; char*s=line;
  int r1,r2; int64_t b1,b2; double v1=uxb_val_ref(s,0,&r1,&b1), v2=uxb_val_ref(s,1,&r2,&b2);
  char o1[64],o2[64]; fmt(o1,v1,r1,b1); fmt(o2,v2,r2,b2);
  printf("%s\t%s\t%s\t%s\n", s, o1, o2, strcmp(o1,o2)?"DEGISTI":"ayni"); } }
