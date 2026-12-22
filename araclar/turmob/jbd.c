#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
/* stdin: w h; file offset; usage: jbd in off len w h out.pbm */
int main(int c,char**v){FILE*f=fopen(v[1],"rb");long off=atol(v[2]),len=atol(v[3]);int w=atoi(v[4]),h=atoi(v[5]);
uint8_t*s=calloc(len+16,1);fseek(f,off,0);fread(s,1,len,f);int W=w+8;uint8_t*g=calloc((size_t)W*(h+2),1);
static uint16_t P[65536];for(int i=0;i<65536;i++)P[i]=2048;uint32_t r=0xFFFFFFFF,code=0;long n=0;n++;for(int i=0;i<4;i++)code=code<<8|s[n++];
for(int y=0;y<h;y++){uint8_t*o=g+(size_t)(y+2)*W+4,*a=o-W,*b=o-2*W;for(int x=0;x<w;x++){int k=b[x-1]<<13|b[x]<<12|b[x+1]<<11|a[x-3]<<10|a[x-2]<<9|a[x-1]<<8|a[x]<<7|a[x+1]<<6|a[x+2]<<5|a[x+3]<<4|o[x-4]<<3|o[x-3]<<2|o[x-2]<<1|o[x-1];
int p=P[k];uint32_t bd=(r>>12)*p;if(code<bd){r=bd;P[k]=p+((4096-p)>>4);}else{o[x]=1;code-=bd;r-=bd;P[k]=p-(p>>4);}while(r<16777216){r<<=8;code=code<<8|(n<len?s[n]:0);n++;}}}
FILE*q=fopen(v[6],"wb");fprintf(q,"P4\n%d %d\n",w,h);int w8=(w+7)/8;uint8_t*l=malloc(w8);for(int y=0;y<h;y++){memset(l,0,w8);uint8_t*o=g+(size_t)(y+2)*W+4;for(int x=0;x<w;x++)if(o[x])l[x>>3]|=128>>(x&7);fwrite(l,1,w8,q);}fclose(q);return 0;}
