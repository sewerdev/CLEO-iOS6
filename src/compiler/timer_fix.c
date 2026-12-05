/* Native iOS 1.06 timer precision fix. Fractional carry follows the approach
 * used by SilentPatch (Adrian Zdanowicz); this implementation targets ARMv7. */
typedef unsigned int u32;
typedef int i32;
typedef unsigned char u8;
typedef struct {
 u32 magic,enabled,calls,fixes,resets;
 float remainder[3],raw_ms,scaled_ms;
 u32 native_delta[3],fixed_delta[3];
 i32 recovered[3];
 u32 expected[3],valid,stamp_low,stamp_high;
 float scm_remainder;
 u32 scm_calls,scm_native,scm_fixed,scm_recovered;
} State;
#define COUNTER ((volatile u32*)0x7303dc)
#define STAMP ((volatile u32*)0x4bb648)
#define FREQUENCY (*(volatile u32*)0x73042c)
#define TIMESCALE (*(volatile float*)0x7303fc)
#define PAUSED (*(volatile u8*)0x730418 | *(volatile u8*)0x73041c)
static u32 carry(float milliseconds,float*remainder){
 float sum=milliseconds+*remainder;
 u32 whole=(u32)sum;
 *remainder=sum-(float)whole;
 return whole;
}
__attribute__((visibility("default"))) u32 sf_scm(State*s,u32 bits){
 union {u32 bits;float number;} value;value.bits=bits;
 float delta=value.number;
 if(!(delta>=0&&delta<=10000))return (u32)delta;
 u32 native=(u32)delta;
 u32 fixed=carry(delta,&s->scm_remainder);
 s->scm_calls++;s->scm_native=native;s->scm_fixed=fixed;
 s->scm_recovered+=fixed-native;
 return s->enabled?fixed:native;
}
__attribute__((visibility("default"))) void sf_update(State*s,void(*original)(void)){
 u32 before[3],stamp0=STAMP[0],stamp1=STAMP[1],frequency=FREQUENCY;
 float scale=TIMESCALE;
 u32 paused=PAUSED;
 for(u32 i=0;i<3;i++)before[i]=COUNTER[i];
 if(!s->valid||before[0]!=s->expected[0]||before[1]!=s->expected[1]||before[2]!=s->expected[2]){
  for(u32 i=0;i<3;i++)s->remainder[i]=0;
  s->scm_remainder=0;
  s->resets++;
 }
 original();
 s->calls++;
 u32 low=STAMP[0],high=STAMP[1],ticks=low-stamp0;
 /* Accept one low-word wrap, but ignore discontinuities/reset of the clock. */
 if(frequency==0||frequency>100000000||high-stamp1!=(low<stamp0)||ticks>1800000000U||!(scale>=0&&scale<=1000)){
  s->valid=0;return;
 }
 float raw=(float)ticks/(float)frequency;
 float scaled=paused?0:((float)ticks*scale)/(float)frequency;
 s->raw_ms=raw;s->scaled_ms=scaled;
 u32 delta[3];
 delta[0]=carry(scaled,&s->remainder[0]);
 if(delta[0]>300)delta[0]=300;
 delta[1]=carry(scaled,&s->remainder[1]);
 delta[2]=carry(raw,&s->remainder[2]);
 for(u32 i=0;i<3;i++){
  s->native_delta[i]=COUNTER[i]-before[i];s->fixed_delta[i]=delta[i];
  s->recovered[i]+=(i32)(delta[i]-s->native_delta[i]);
  if(s->enabled)COUNTER[i]=before[i]+delta[i];
  s->expected[i]=COUNTER[i];
 }
 if(s->enabled)s->fixes++;
 s->valid=1;s->stamp_low=low;s->stamp_high=high;
}
