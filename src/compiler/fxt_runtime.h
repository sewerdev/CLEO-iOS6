__attribute__((visibility("default"))) const u16* rt_fxt_lookup(Context*c,const char*key){
 if(!c||!key)return 0;
 u32 count=c->fxt_count;
 for(u32 i=0;i<count&&i<96;i++)if(equal(key,c->fxt[i].key))return c->fxt[i].value;
 return 0;
}
static void fxt_load(Context*c,Entry*e){
 char name[128],p[384];text(name,e->file,128);u32 n=length(name,128);if(n<4)return;text(name+n-4,".fxt",5);path(p,name);
 void*f=openfile(c,p);if(!f)return;u8*bytes=alloc(c,16385);if(!bytes){closefile(c,f);return;}u32 size=fread_(c,bytes,16384,f);closefile(c,f);bytes[size]=0;
 u32 at=0;if(size>=3&&bytes[0]==239&&bytes[1]==187&&bytes[2]==191)at=3;
 while(at<size&&c->fxt_count<96){
  u32 start=at;while(at<size&&bytes[at]!='\n'&&bytes[at]!='\r')at++;u32 end=at;while(at<size&&(bytes[at]=='\n'||bytes[at]=='\r'))at++;
  while(start<end&&(bytes[start]==' '||bytes[start]=='\t'))start++;
  if(start==end||bytes[start]=='#'||bytes[start]==';')continue;
  u32 keyend=start;while(keyend<end&&bytes[keyend]!=' '&&bytes[keyend]!='\t')keyend++;
  u32 len=keyend-start;if(!len||len>8)continue;char key[9];copy(key,bytes+start,len);key[len]=0;
  if(rt_fxt_lookup(c,key))continue;while(keyend<end&&(bytes[keyend]==' '||bytes[keyend]=='\t'))keyend++;if(keyend==end)continue;
  FxtEntry*entry=&c->fxt[c->fxt_count];text(entry->key,key,9);u32 out=0;
  while(keyend<end&&out<254){u32 code=bytes[keyend++];
   if(code>=194&&code<224&&keyend<end&&(bytes[keyend]&192)==128){code=((code&31)<<6)|(bytes[keyend++]&63);}
   else if(code>=224&&code<240&&keyend+1<end&&(bytes[keyend]&192)==128&&(bytes[keyend+1]&192)==128){code=((code&15)<<12)|((bytes[keyend]&63)<<6)|(bytes[keyend+1]&63);keyend+=2;}
   else if(code>=128)code=cp866[code-128];
   entry->value[out++]=(u16)code;
  }
  entry->value[out]=0;__asm__ volatile("dmb ish":::"memory");c->fxt_count++;
 }
 release(c,bytes);
}
