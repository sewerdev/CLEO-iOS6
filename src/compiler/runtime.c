typedef unsigned char u8;
typedef unsigned short u16;
typedef unsigned int u32;
typedef int i32;
#include "opinfo.h"
static const unsigned char known_adapter[] = {164,3,9,67,72,69,65,84,83,0,0,214,0,4,23,41,128,3,11,0,4,0,25,0,3,11,0,4,11,41,128,3,12,0,4,0,25,0,3,12,0,4,8,77,0,1,192,255,255,255,6,0,3,11,0,4,0,6,0,3,12,0,4,0,221,13,3,0,0,4,0,221,13,3,0,0,4,0,214,0,4,21,57,0,3,0,0,4,1,86,130,2,8,0,77,0,1,148,255,255,255,2,0,1,165,251,255,255,214,0,4,0,238,131,2,8,0,77,0,1,109,255,255,255,214,0,4,0,12,138,2,8,0,77,0,1,109,255,255,255,2,0,1,165,251,255,255,220,13,4,0,4,1,180,1,2,8,0,4,0,117,5,2,12,0,4,1,235,2,115,3,212,8,9,67,72,84,0,8,134,86,0,6,0,0,112,67,6,0,0,200,66,6,0,0,22,67,4,1,4,1,4,1,4,0,3,10,0,80,0,1,129,250,255,255,14,9,3,10,0,3,11,0,230,3,18,5,9,67,72,84,68,69,83,67,0,240,3,4,1,1,0,5,244,1,1,0,4,0,80,0,1,122,251,255,255,214,0,4,21,23,1,2,8,0,65,7,2,12,0,77,0,1,228,254,255,255,2,0,1,190,251,255,255,224,13,3,0,0,4,4,4,0,224,13,3,1,0,4,6,4,0,214,0,4,1,57,0,3,0,0,4,1,57,0,3,1,0,4,0,77,0,1,116,254,255,255,214,0,4,0,25,0,3,11,0,4,0,77,0,1,153,254,255,255,14,0,3,11,0,4,1,2,0,1,146,254,255,255,6,0,3,11,0,4,11,14,9,3,10,0,3,11,0,6,0,3,0,0,5,200,0,80,0,1,163,251,255,255,2,0,1,197,251,255,255,214,0,4,1,57,0,3,0,0,4,0,57,0,3,1,0,4,1,77,0,1,22,254,255,255,214,0,4,0,41,128,3,11,0,4,11,77,0,1,59,254,255,255,10,0,3,11,0,4,1,2,0,1,52,254,255,255,6,0,3,11,0,4,0,14,9,3,10,0,3,11,0,6,0,3,0,0,5,200,0,80,0,1,163,251,255,255,2,0,1,197,251,255,255,224,13,3,0,0,4,2,4,0,214,0,4,0,57,0,3,0,0,4,1,77,0,1,175,253,255,255,214,0,4,0,25,0,3,12,0,4,0,77,0,1,219,253,255,255,14,0,3,12,0,4,1,2,0,1,212,253,255,255,6,0,3,12,0,4,8,80,0,1,129,250,255,255,14,9,3,10,0,3,11,0,6,0,3,0,0,5,250,0,80,0,1,163,251,255,255,2,0,1,197,251,255,255,224,13,3,0,0,4,8,4,0,214,0,4,0,57,0,3,0,0,4,1,77,0,1,72,253,255,255,214,0,4,0,41,128,3,12,0,4,8,77,0,1,116,253,255,255,10,0,3,12,0,4,1,2,0,1,109,253,255,255,6,0,3,12,0,4,0,80,0,1,129,250,255,255,14,9,3,10,0,3,11,0,6,0,3,0,0,5,250,0,80,0,1,163,251,255,255,2,0,1,197,251,255,255,226,13,3,0,0,224,13,3,1,0,4,3,5,250,0,214,0,4,21,57,0,3,0,0,4,1,57,0,3,1,0,4,1,77,0,1,25,253,255,255,2,0,1,190,251,255,255,224,13,3,0,0,4,5,4,0,224,13,3,1,0,4,4,4,0,224,13,3,2,0,4,6,4,0,214,0,4,2,57,0,3,0,0,4,1,57,0,3,1,0,4,0,57,0,3,2,0,4,0,77,0,1,197,251,255,255,230,3,133,0,3,0,0,3,12,0,18,0,3,0,0,4,12,90,0,3,0,0,3,11,0,214,0,4,0,25,0,3,0,0,4,99,77,0,1,161,252,255,255,229,3,9,67,72,84,78,79,0,79,39,2,0,1,190,251,255,255,208,13,3,1,0,1,98,245,255,255,209,13,3,1,0,3,1,0,90,0,3,1,0,3,0,0,216,13,3,2,0,3,1,0,4,1,4,0,214,0,4,0,57,0,3,2,0,4,0,77,0,1,91,252,255,255,6,0,3,2,0,4,1,2,0,1,84,252,255,255,6,0,3,2,0,4,0,208,13,3,3,0,1,129,245,255,255,209,13,3,3,0,3,3,0,18,0,3,0,0,4,4,90,0,3,3,0,3,0,0,216,13,3,3,0,3,3,0,4,4,4,0,214,0,4,0,57,128,3,3,0,4,0,77,0,1,9,252,255,255,210,13,3,3,0,2,0,1,251,251,255,255,217,13,3,1,0,3,2,0,4,1,4,0,4,0,214,0,4,0,57,0,3,2,0,4,1,77,0,1,215,251,255,255,229,3,9,67,72,84,65,67,84,0,0,2,0,1,204,251,255,255,229,3,9,67,72,84,68,69,65,0,0,2,0,1,190,251,255,255,2,0,1,11,255,255,255,218,8,3,10,0,180,1,2,8,0,4,1,117,5,2,12,0,4,0,220,13,4,0,4,0,78,0,25,0,3,0,0,4,0,77,0,1,124,251,255,255,14,0,3,0,0,4,50,1,0,4,15,80,0,1,122,251,255,255,2,0,1,163,251,255,255,81,0,66,3,4,1,63,3,6,0,0,128,64,6,0,0,128,64,64,3,5,255,0,4,0,4,0,5,255,0,62,3,6,0,0,32,66,6,0,0,92,67,9,67,72,84,95,76,0,0,0,66,3,4,1,63,3,6,0,0,128,64,6,0,0,128,64,64,3,5,255,0,4,0,4,0,5,255,0,62,3,6,0,0,160,67,6,0,0,72,66,9,67,72,84,95,84,0,0,0,66,3,4,1,63,3,6,0,0,128,64,6,0,0,128,64,64,3,5,255,0,4,0,4,0,5,255,0,62,3,6,0,0,160,67,6,0,0,185,67,9,67,72,84,95,66,0,0,0,66,3,4,1,63,3,6,0,0,128,64,6,0,0,128,64,64,3,5,255,0,4,0,4,0,5,255,0,62,3,6,0,0,22,68,6,0,0,92,67,9,67,72,84,95,82,0,0,0,66,3,4,1,63,3,6,0,0,64,64,6,0,0,64,64,64,3,5,255,0,5,255,0,5,255,0,5,255,0,62,3,6,0,0,32,66,6,0,0,180,67,9,67,72,84,95,83,0,0,0,81,0,214,0,4,0,57,0,3,12,0,4,0,77,0,1,243,249,255,255,219,8,3,10,0,4,0,9,68,85,77,77,89,0,0,0,9,67,72,84,95,48,0,0,0,9,67,72,84,95,49,0,0,0,9,67,72,84,95,50,0,0,0,9,67,72,84,95,51,0,0,0,9,67,72,84,95,52,0,0,0,9,67,72,84,95,53,0,0,0,9,67,72,84,95,54,0,0,0,9,67,72,84,95,55,0,0,0,9,67,72,84,95,56,0,0,0,9,67,72,84,95,57,0,0,0,9,67,72,84,95,49,48,0,0,9,67,72,84,95,49,49,0,0,214,0,4,0,57,0,3,12,0,4,1,77,0,1,101,249,255,255,219,8,3,10,0,4,0,9,68,85,77,77,89,0,0,0,9,67,72,84,95,49,50,0,0,9,67,72,84,95,49,51,0,0,9,67,72,84,95,49,52,0,0,9,67,72,84,95,49,53,0,0,9,67,72,84,95,49,54,0,0,9,67,72,84,95,49,55,0,0,9,67,72,84,95,49,56,0,0,9,67,72,84,95,49,57,0,0,9,67,72,84,95,50,48,0,0,9,67,72,84,95,50,49,0,0,9,67,72,84,95,50,50,0,0,9,67,72,84,95,50,51,0,0,214,0,4,0,57,0,3,12,0,4,2,77,0,1,215,248,255,255,219,8,3,10,0,4,0,9,68,85,77,77,89,0,0,0,9,67,72,84,95,50,52,0,0,9,67,72,84,95,50,53,0,0,9,67,72,84,95,50,54,0,0,9,67,72,84,95,50,55,0,0,9,67,72,84,95,50,56,0,0,9,67,72,84,95,50,57,0,0,9,67,72,84,95,51,48,0,0,9,67,72,84,95,51,49,0,0,9,67,72,84,95,51,50,0,0,9,67,72,84,95,51,51,0,0,9,67,72,84,95,51,52,0,0,9,67,72,84,95,51,53,0,0,214,0,4,0,57,0,3,12,0,4,3,77,0,1,73,248,255,255,219,8,3,10,0,4,0,9,68,85,77,77,89,0,0,0,9,67,72,84,95,51,54,0,0,9,67,72,84,95,51,55,0,0,9,67,72,84,95,51,56,0,0,9,67,72,84,95,51,57,0,0,9,67,72,84,95,52,48,0,0,9,67,72,84,95,52,49,0,0,9,67,72,84,95,52,50,0,0,9,67,72,84,95,52,51,0,0,9,67,72,84,95,52,52,0,0,9,67,72,84,95,52,53,0,0,9,67,72,84,95,52,54,0,0,9,67,72,84,95,52,55,0,0,214,0,4,0,57,0,3,12,0,4,4,77,0,1,187,247,255,255,219,8,3,10,0,4,0,9,68,85,77,77,89,0,0,0,9,67,72,84,95,52,56,0,0,9,67,72,84,95,52,57,0,0,9,67,72,84,95,53,48,0,0,9,67,72,84,95,53,49,0,0,9,67,72,84,95,53,50,0,0,9,67,72,84,95,53,51,0,0,9,67,72,84,95,53,52,0,0,9,67,72,84,95,53,53,0,0,9,67,72,84,95,53,54,0,0,9,67,72,84,95,53,55,0,0,9,67,72,84,95,53,56,0,0,9,67,72,84,95,53,57,0,0,214,0,4,0,57,0,3,12,0,4,5,77,0,1,45,247,255,255,219,8,3,10,0,4,0,9,68,85,77,77,89,0,0,0,9,67,72,84,95,54,48,0,0,9,67,72,84,95,54,49,0,0,9,67,72,84,95,54,50,0,0,9,67,72,84,95,54,51,0,0,9,67,72,84,95,54,52,0,0,9,67,72,84,95,54,53,0,0,9,67,72,84,95,54,54,0,0,9,67,72,84,95,54,55,0,0,9,67,72,84,95,54,56,0,0,9,67,72,84,95,54,57,0,0,9,67,72,84,95,55,48,0,0,9,67,72,84,95,55,49,0,0,214,0,4,0,57,0,3,12,0,4,6,77,0,1,159,246,255,255,219,8,3,10,0,4,0,9,68,85,77,77,89,0,0,0,9,67,72,84,95,55,50,0,0,9,67,72,84,95,55,51,0,0,9,67,72,84,95,55,52,0,0,9,67,72,84,95,55,53,0,0,9,67,72,84,95,55,54,0,0,9,67,72,84,95,55,55,0,0,9,67,72,84,95,55,56,0,0,9,67,72,84,95,55,57,0,0,9,67,72,84,95,56,48,0,0,9,67,72,84,95,56,49,0,0,9,67,72,84,95,56,50,0,0,9,67,72,84,95,56,51,0,0,214,0,4,0,57,0,3,12,0,4,7,77,0,1,17,246,255,255,219,8,3,10,0,4,0,9,68,85,77,77,89,0,0,0,9,67,72,84,95,56,52,0,0,9,67,72,84,95,56,53,0,0,9,67,72,84,95,56,54,0,0,9,67,72,84,95,56,55,0,0,9,67,72,84,95,56,56,0,0,9,67,72,84,95,56,57,0,0,9,67,72,84,95,57,48,0,0,9,67,72,84,95,57,49,0,0,9,67,72,84,95,57,50,0,0,9,67,72,84,95,57,51,0,0,9,67,72,84,95,57,52,0,0,9,67,72,84,95,57,53,0,0,214,0,4,0,57,0,3,12,0,4,8,77,0,1,131,245,255,255,219,8,3,10,0,4,0,9,68,85,77,77,89,0,0,0,9,67,72,84,95,57,54,0,0,9,67,72,84,95,57,55,0,0,9,67,72,84,95,57,56,0,0,9,67,72,84,95,57,57,0,0,9,67,72,84,68,77,89,0,0,9,67,72,84,68,77,89,0,0,9,67,72,84,68,77,89,0,0,9,67,72,84,68,77,89,0,0,9,67,72,84,68,77,89,0,0,9,67,72,84,68,77,89,0,0,9,67,72,84,68,77,89,0,0,9,67,72,84,68,77,89,0,0,81,0,95,90,78,54,67,67,104,101,97,116,49,55,109,95,97,67,104,101,97,116,70,117,110,99,116,105,111,110,115,69,0,95,90,78,54,67,67,104,101,97,116,49,53,109,95,97,67,104,101,97,116,115,65,99,116,105,118,101,69,0};
#define FILES 16
#define ACTIVE 4
#define MAXCODE 65536
#define ROOT "/var/mobile/Documents/CS/"
typedef struct { char file[128],title[128],reason[128];u8 *code,*boundary;u32 size,kind,status,adapter; } Entry;
typedef struct { u8 obj[256]; i32 file;u32 commands,error; } Thread;
typedef struct {char name[128],path[384];} ImportFile;
typedef struct {char key[9];u16 value[256];} FxtEntry;
typedef struct {void **api;u32 magic,count,refresh,pending,epoch,total,busy;Entry file[FILES];Thread thread[ACTIVE];u32 import_count,import_refresh,import_pending,import_epoch,import_busy;char import_message[192];ImportFile import_file[24];u32 auto_next,auto_hash,auto_seen,auto_scans,auto_added;u32 fxt_count;FxtEntry fxt[96];u32 shared[32],virtual_buttons,cancel_button;void* controls_host;u32* ui_state;} Context;
static void import_tick(Context*c);
static void fxt_load(Context*c,Entry*e);
static void autodiscover(Context*c,u32 clock);
static int virtual_opcode(Context*c,Thread*t,Entry*e,u32 pc,u32 op);
static void zero(void *p,u32 n){u8 *s=p;while(n--)*s++=0;}
static void copy(void *d,const void*s,u32 n){u8 *a=d;const u8*b=s;while(n--)*a++=*b++;}
static u32 length(const char*s,u32 max){u32 n=0;while(n<max&&s[n])n++;return n;}
static void text(char*d,const char*s,u32 cap){u32 n=length(s,cap-1);copy(d,s,n);d[n]=0;}
static int equal(const char*a,const char*b){while(*a&&*a==*b){a++;b++;}return *a==*b;}
static int suffix(const char*s,const char*e){u32 a=length(s,128),b=length(e,16);if(a<b)return 0;return equal(s+a-b,e);}
static u16 read16(const u8*p){return p[0]|((u16)p[1]<<8);}
static u32 read32(const u8*p){return read16(p)|((u32)read16(p+2)<<16);}
static void write32(u8*p,u32 v){p[0]=v;p[1]=v>>8;p[2]=v>>16;p[3]=v>>24;}
static void* alloc(Context*c,u32 n){return ((void*(*)(u32))c->api[19])(n);}
static void release(Context*c,void*p){if(p)((void(*)(void*))c->api[20])(p);}
static void* openfile(Context*c,const char*p){return ((void*(*)(const char*,const char*))c->api[1])(p,"rb");}
static u32 fread_(Context*c,void*p,u32 n,void*f){return ((u32(*)(void*,u32,u32,void*))c->api[2])(p,1,n,f);}
static void closefile(Context*c,void*f){((int(*)(void*))c->api[3])(f);}
static void path(char*d,const char*n){text(d,ROOT,384);u32 p=length(d,384);text(d+p,n,384-p);}
static void hex4(char*d,u32 v){const char*h="0123456789ABCDEF";d[0]=h[(v>>12)&15];d[1]=h[(v>>8)&15];d[2]=h[(v>>4)&15];d[3]=h[v&15];d[4]=0;}
static int bad(Entry*e,const char*why){text(e->reason,why,128);e->status=3;return 0;}
static int badop(Entry*e,u32 op){text(e->reason,"Unsupported opcode 0x",128);hex4(e->reason+21,op);e->status=3;return 0;}
static void utf8(char*out,const u8*in,u32 n){u32 i=0,o=0;int valid=1;for(i=0;i<n;i++)if(in[i]>=128){u8 b=in[i];u32 k=b<224?1:b<240?2:3;if(b<194||i+k>=n){valid=0;break;}while(k--)if((in[++i]&192)!=128){valid=0;break;}if(!valid)break;}
 if(valid){u32 a=n<127?n:127;copy(out,in,a);out[a]=0;return;}
 for(i=0;i<n&&o<124;i++){u32 v=in[i]<128?in[i]:cp866[in[i]-128];if(v<128)out[o++]=v;else if(v<2048){out[o++]=192|(v>>6);out[o++]=128|(v&63);}else{out[o++]=224|(v>>12);out[o++]=128|((v>>6)&63);out[o++]=128|(v&63);}}out[o]=0;
}
static void find_title(Context*c,Entry*e){text(e->title,e->file,128);
 if(e->size>=11&&read16(e->code)==0x3a4&&e->code[2]==9){u32 n=0;while(n<8&&e->code[3+n])n++;if(n)utf8(e->title,e->code+3,n);}
 char n[128],p[384];text(n,e->file,128);u32 z=length(n,128);if(z<4)return;n[z-3]='f';n[z-2]='x';n[z-1]='t';path(p,n);void*f=openfile(c,p);if(!f)return;
 u8 *buf=alloc(c,16385);if(!buf){closefile(c,f);return;}u32 len=fread_(c,buf,16384,f);closefile(c,f);buf[len]=0;
 u32 i=0;while(i<len){u32 begin=i;while(i<len&&buf[i]!='\n'&&buf[i]!='\r')i++;u32 end=i;while(i<len&&(buf[i]=='\n'||buf[i]=='\r'))i++;if(begin==end||buf[begin]=='#'||buf[begin]==';')continue;
  if(begin==0&&end>3&&buf[0]==239&&buf[1]==187&&buf[2]==191)begin=3;
  u32 k=begin;while(k<end&&buf[k]!=' '&&buf[k]!='\t')k++;u32 kl=k-begin;while(k<end&&(buf[k]==' '||buf[k]=='\t'))k++;if(!kl||kl>8||k==end)continue;
  int found=0;for(u32 at=0;at+kl<e->size;at++){u32 j=0;while(j<kl&&e->code[at+j]==buf[begin+j])j++;if(j==kl&&e->code[at+kl]==0){found=1;break;}}
  if(found){utf8(e->title,buf+k,end-k);break;}
 }
 release(c,buf);
}
/* Parse a complete native command before it can enter the game's VM. */
static int argument(Entry*e,u32 *at,u32 output,int*type,i32*value){u32 p=*at;if(p>=e->size)return bad(e,"Truncated argument");u8 t=e->code[p++];u32 n=0;*type=t;*value=0;
 if(t==1||t==6)n=4;else if(t==2||t==3||t==5||t==10||t==11||t==16||t==17)n=2;else if(t==7||t==8||t==12||t==13||t==18||t==19)n=6;else if(t==4)n=1;else if(t==9)n=8;else if(t==15)n=16;else if(t==14){if(p>=e->size)return bad(e,"Truncated string");n=e->code[p++];}else return bad(e,"Unsupported argument type (arrays/strings)");
 if(n>e->size-p)return bad(e,"Truncated argument data");
 if(output&&t!=2&&t!=3&&t!=7&&t!=8&&t!=10&&t!=11&&t!=12&&t!=13&&t!=16&&t!=17&&t!=18&&t!=19)return bad(e,"Output argument is not a variable");
 if((t==3||t==11||t==17)&&read16(e->code+p)+(t==11?1:t==17?3:0)>=34)return bad(e,"Local variable index exceeds 33");
 if(t==2&&((read16(e->code+p)&3)||read16(e->code+p)>65532))return bad(e,"Invalid global variable offset");
 if(t==7||t==8||t==12||t==13||t==18||t==19){u32 base=read16(e->code+p),index=read16(e->code+p+2),count=e->code[p+4],flags=e->code[p+5];u32 stride=t==12||t==13?8:t==18||t==19?16:4;
  if(!count)return bad(e,"Empty array");
  if((flags&128)?((index&3)||index>65532):(index>=32))return bad(e,"Invalid array index variable");
  if((t==8||t==13||t==19)?(base+count*(stride/4)>32):((base&3)||base+count*stride>65536))return bad(e,"Array exceeds script variable storage");
 }
 if(t==1)*value=(i32)read32(e->code+p);else if(t==4)*value=(signed char)e->code[p];else if(t==5)*value=(short)read16(e->code+p);
 *at=p+n;return 1;
}
static int validate(Context*c,Entry*e){if(e->size<2)return bad(e,"Empty/truncated script");e->boundary=alloc(c,e->size);if(!e->boundary)return bad(e,"Not enough memory");zero(e->boundary,e->size);
 u32 *todo=alloc(c,4096);if(!todo)return bad(e,"Not enough memory");u32 used=1,work=0,commands=0;todo[0]=0;int ok=1;
 while(work<used&&ok){u32 pc=todo[work++];while(pc<e->size){if(e->boundary[pc])break;if(e->size-pc<2){ok=bad(e,"Truncated opcode");break;}u32 start=pc,op=read16(e->code+pc)&32767;pc+=2;
  if(op==0xa93){e->boundary[start]=1;break;}
  if(op!=0xddc&&op!=0xddd&&op!=0xde0&&op!=0xde2&&(op>=0xa8c||op_count[op]==255)){ok=badop(e,op);break;}
  if(op==0x4f||op==0x417||op==0xd7){ok=bad(e,"Native thread/mission creation is unsupported");break;}
  u32 n=op==0xde2?1:op==0xde0?3:op==0xddc||op==0xddd?2:op_count[op];u32 outputs=op==0xde2||op==0xde0||op==0xddd?1:op==0xddc?0:op_output[op];int firsttype=0;i32 firstvalue=0;
  for(u32 j=0;j<n;j++){if(op==0xa6e&&j==1){if(e->size-pc<128){ok=bad(e,"Truncated widget texture name");break;}pc+=128;continue;}int t;i32 v;if(!argument(e,&pc,(outputs>>j)&1,&t,&v)){ok=0;break;}if(!j){firsttype=t;firstvalue=v;}}
  if(!ok)break;e->boundary[start]=1;commands++;if(commands>32768){ok=bad(e,"Validation instruction limit exceeded");break;}
  if(op==2||op==0x4d||op==0x50){if(firsttype!=1&&firsttype!=4&&firsttype!=5){ok=bad(e,"Dynamic jumps are unsupported");break;}if(firstvalue>0||firstvalue==(i32)0x80000000){ok=bad(e,"Jump leaves the imported script");break;}u32 dest=(u32)-firstvalue;
   if(dest>=e->size){ok=bad(e,"Jump target is outside the script");break;}if(!e->boundary[dest]){if(used>=1024){ok=bad(e,"Too many branch targets");break;}todo[used++]=dest;}if(op==2)break;
  }
  if(op==0x4e||op==0x51)break;
  if(pc==e->size){ok=bad(e,"Script falls past end of file");break;}
 }}
 release(c,todo);if(ok){e->status=0;e->reason[0]=0;}return ok;
}
static char* dir_name(u8*d){u32 n=d[7];if(n&&n<128&&length((char*)d+8,n+1)==n)return (char*)d+8;n=read16(d+18);if(n&&n<128&&length((char*)d+21,n+1)==n)return (char*)d+21;return (char*)0;}
static void stop_slot(Context*c,u32 slot){Thread*t=&c->thread[slot];if(t->file>=0&&t->file<(i32)c->count)c->file[t->file].status=0;t->file=-1;}
static int start(Context*c,u32 i){if(i>=c->count)return 0;Entry*e=&c->file[i];if(e->status==3||e->adapter)return 0;for(u32 j=0;j<ACTIVE;j++)if(c->thread[j].file==(i32)i){stop_slot(c,j);return 1;}
 for(u32 j=0;j<ACTIVE;j++)if(c->thread[j].file<0){Thread*t=&c->thread[j];zero(t,sizeof(*t));t->file=i;write32(t->obj+0x10,(u32)e->code);write32(t->obj+0x14,(u32)e->code);t->obj[0xe4]=1;t->obj[0xe9]=255;text((char*)t->obj+8,e->title,8);e->status=1;e->reason[0]=0;return 1;}
 text(e->reason,"Limit: 4 scripts running at once",128);return 0;
}
static void scan(Context*c){c->busy=1;for(u32 j=0;j<ACTIVE;j++)stop_slot(c,j);for(u32 i=0;i<c->count;i++){release(c,c->file[i].code);release(c,c->file[i].boundary);}zero(c->file,sizeof(c->file));c->count=0;
 void *d=((void*(*)(const char*))c->api[16])(ROOT);if(!d){c->busy=0;c->epoch++;return;}
 while(c->count<FILES){u8 *de=((u8*(*)(void*))c->api[17])(d);if(!de)break;char*n=dir_name(de);if(!n||(!suffix(n,".csa")&&!suffix(n,".csi")))continue;
  Entry*e=&c->file[c->count++];text(e->file,n,128);text(e->title,n,128);e->kind=suffix(n,".csa");char p[384];path(p,n);void*f=openfile(c,p);if(!f){bad(e,"Cannot open script");continue;}
  e->code=alloc(c,MAXCODE+1);if(!e->code){closefile(c,f);bad(e,"Not enough memory");continue;}e->size=fread_(c,e->code,MAXCODE+1,f);closefile(c,f);if(e->size>MAXCODE){bad(e,"File exceeds 64 KiB");continue;}
  find_title(c,e);int same=e->size==sizeof(known_adapter);for(u32 at=0;same&&at<e->size;at++)if(e->code[at]!=known_adapter[at])same=0;if(same){release(c,e->code);zero(e,sizeof(*e));c->count--;continue;}else if(validate(c,e))fxt_load(c,e);
 }
 ((int(*)(void*))c->api[18])(d);c->busy=0;c->epoch++;
 for(u32 i=0;i<c->count;i++)if(c->file[i].kind&&c->file[i].status==0)start(c,i);
}
__attribute__((visibility("default"))) void* rt_create(void**api,u32*ui){Context*c=((void*(*)(u32))api[19])(sizeof(Context));if(!c)return 0;zero(c,sizeof(*c));c->api=api;c->ui_state=ui;c->magic=0x43534936;c->refresh=1;for(u32 j=0;j<ACTIVE;j++)c->thread[j].file=-1;return c;}
__attribute__((visibility("default"))) void rt_refresh(Context*c){if(c)c->refresh=1;}
__attribute__((visibility("default"))) void rt_request(Context*c,u32 i){if(c&&i<c->count)c->pending=i+1;}
__attribute__((visibility("default"))) u32 rt_count(Context*c){return c&&!c->busy?c->count:0;}
__attribute__((visibility("default"))) const char* rt_title(Context*c,u32 i){return c&&i<c->count?c->file[i].title:"";}
__attribute__((visibility("default"))) const char* rt_reason(Context*c,u32 i){if(!c||i>=c->count)return "Load a saved game first";Entry*e=&c->file[i];if(e->reason[0])return e->reason;return e->status==1?"Running (tap again to stop)":e->status==2?"Finished":e->status==4?"Stopped by runtime check":"Ready";}
__attribute__((visibility("default"))) u32 rt_adapter(Context*c,u32 i){return c&&i<c->count?c->file[i].adapter:0;}
__attribute__((visibility("default"))) u32 rt_status(Context*c,u32 i){return c&&i<c->count?c->file[i].status:3;}
__attribute__((visibility("default"))) void rt_tick(Context*c){if(!c)return;import_tick(c);if(c->refresh){c->refresh=0;scan(c);}if(c->pending){u32 i=c->pending-1;c->pending=0;start(c,i);}
 u32 clock=**(u32**)0x458510;
 autodiscover(c,clock);
 for(u32 j=0;j<ACTIVE;j++){Thread*t=&c->thread[j];if(t->file<0)continue;Entry*e=&c->file[t->file];if((i32)(clock-read32(t->obj+0xec))<0)continue;
  for(u32 budget=0;budget<240;budget++){u32 pc=read32(t->obj+0x14)-(u32)e->code;if(pc>=e->size||e->size-pc<2||!e->boundary[pc]){t->error=1;e->status=4;text(e->reason,"Execution left validated code",128);t->file=-1;break;}
   u32 op=read16(e->code+pc)&32767;if(op==0x4e||op==0xa93){e->status=2;t->file=-1;break;}u32 depth=read16(t->obj+0x38);if((op==0x50&&depth>=8)||(op==0x51&&depth==0)){e->status=4;text(e->reason,"Invalid subroutine stack",128);t->file=-1;break;}
   if(virtual_opcode(c,t,e,pc,op)){t->commands++;c->total++;continue;}int yield=((int(*)(void*))0x11d8a5)(t->obj);t->commands++;c->total++;if(yield)break;
  }
 }
}
#include "ui_runtime.h"

#include "fxt_runtime.h"

#include "virtual_controls.h"

#include "localization.h"
