import struct,json
from pathlib import Path
from keystone import Ks,KS_ARCH_ARM,KS_MODE_THUMB
BASE=0x10000000;CODE=BASE+0x400;DATA=BASE+0x1000
symbols={'init_ptr':DATA,'original':DATA+4,'state':DATA+8,'length':DATA+12,'steps':DATA+16,'imports':DATA+0x40,'script_obj':DATA+0x100,'buffer':DATA+0x400,'path':BASE+0xb00,'mode':BASE+0xb80}
k=Ks(KS_ARCH_ARM,KS_MODE_THUMB)
def resolve(name,value):
 name=name.decode();
 if name not in symbols:return False
 value[0]=symbols[name];return True
k.sym_resolver=resolve
asm='''
init:
 push {r4,r5,r6,lr}
 movw r0,#0xd115
 movt r0,#0x11
 adr.w r1,hook
 orr r1,r1,#1
 adr.w r2,original
 adr.w r3,imports
 ldr r3,[r3]
 blx r3
 pop {r4,r5,r6,pc}
hook:
 push {r4,r5,r6,r7,lr}
 sub sp,#4
 adr.w r0,original
 ldr r0,[r0]
 blx r0
 adr.w r7,state
 ldr r0,[r7]
 cmp r0,#0
 bne already_loaded
 movs r0,#1
 str r0,[r7]
 adr.w r0,path
 adr.w r1,mode
 adr.w r3,imports
 ldr r3,[r3,#4]
 blx r3
 movs r1,#0
 cmp r0,r1
 beq done
 mov r4,r0
 adr.w r0,buffer
 movs r1,#1
 movw r2,#4097
 mov r3,r4
 adr.w r6,imports
 ldr r6,[r6,#8]
 blx r6
 mov r5,r0
 mov r0,r4
 adr.w r3,imports
 ldr r3,[r3,#12]
 blx r3
 cmp r5,#0
 beq done
 movw r0,#4096
 cmp r5,r0
 bhi error
 str r5,[r7,#4]
 adr.w r4,script_obj
 adr.w r0,buffer
 str r0,[r4,#0x10]
 str r0,[r4,#0x14]
 movs r0,#1
 strb.w r0,[r4,#0xe4]
 movs r0,#2
 str r0,[r7]
already_loaded:
 ldr r0,[r7]
 cmp r0,#2
 bne done
 adr.w r4,script_obj
 movw r0,#0x8510
 movt r0,#0x45
 ldr r0,[r0]
 ldr r0,[r0]
 ldr.w r1,[r4,#0xec]
 cmp r0,r1
 blo done
 movs r5,#128
next_command:
 ldr r6,[r4,#0x14]
 adr.w r0,buffer
 cmp r6,r0
 blo error
 ldr r1,[r7,#4]
 add r0,r0,r1
 sub r0,#2
 cmp r6,r0
 bhi error
 ldrh r1,[r6]
 bic r1,r1,#0x8000
 cmp r1,#0x4e
 beq terminate
 cmp r1,#0x4f
 beq error
 movw r0,#0xa8b
 cmp r1,r0
 bhi error
 mov r0,r4
 movw r12,#0xd8a5
 movt r12,#0x11
 blx r12
 ldr r1,[r7,#8]
 adds r1,#1
 str r1,[r7,#8]
 cmp r0,#0
 bne done
 subs r5,#1
 bne next_command
 b done
terminate:
 movs r0,#3
 str r0,[r7]
 b done
error:
 movs r0,#4
 str r0,[r7]
done:
 add sp,#4
 pop {r4,r5,r6,r7,pc}
'''
import re
asm=re.sub(r'#([0-9]+)(?![0-9a-zA-Z])',lambda m: '#0x'+format(int(m[1]),'x'),asm)
code=bytes(k.asm(asm,CODE)[0]);assert len(code)<0x700
# Mach-O 32-bit dylib, position-independent code, one rebased initializer and four non-lazy imports.
def pad(s,n):return s.encode().ljust(n,b'\0')
def section(name,seg,addr,size,off,align,flags):return struct.pack('<16s16s9I',pad(name,16),pad(seg,16),addr,size,off,align,0,0,flags,0,0)
def segment(name,vm,vs,off,fs,maxp,initp,sects):return struct.pack('<II16s8I',1,56+68*len(sects),pad(name,16),vm,vs,off,fs,maxp,initp,len(sects),0)+b''.join(sects)
def dylib(cmd,path):
 raw=path.encode()+b'\0';n=(24+len(raw)+3)&~3
 return struct.pack('<6I',cmd,n,24,0,0,0)+raw.ljust(n-24,b'\0')
def uleb(v):
 out=bytearray()
 while True:
  x=v&127;v>>=7;out.append(x|(128 if v else 0))
  if not v:return bytes(out)
imports=[('_MSHookFunction',2),('_fopen',1),('_fread',1),('_fclose',1)]
rebase=bytes([0x11,0x21,0,0x51,0])
bind=b''
for i,(name,ordinal) in enumerate(imports):bind+=bytes([0x10|ordinal,0x40])+name.encode()+b'\0'+bytes([0x51,0x71])+uleb(0x40+4*i)+bytes([0x90])
bind+=b'\0'
rebase_off=0x3000;bind_off=rebase_off+len(rebase);symoff=(bind_off+len(bind)+3)&~3
strings=b'\0';symtab=b''
for name,ordinal in imports:
 symtab+=struct.pack('<IBBHI',len(strings),1,0,ordinal<<8,0);strings+=name.encode()+b'\0'
stroff=symoff+len(symtab)
commands=[segment('__TEXT',BASE,0x1000,0,0x1000,7,5,[section('__text','__TEXT',CODE,len(code),0x400,2,0x80000400),section('__cstring','__TEXT',BASE+0xb00,0x84,0xb00,0,2)]),segment('__DATA',DATA,0x2000,0x1000,0x2000,3,3,[section('__mod_init_func','__DATA',DATA,4,0x1000,2,9),section('__data','__DATA',DATA+4,0x1ffc,0x1004,2,0)]),segment('__LINKEDIT',BASE+0x3000,0x1000,0x3000,0x1000,1,1,[]),dylib(13,'/Library/MobileSubstrate/DynamicLibraries/CLEOiOS6.dylib'),dylib(12,'/usr/lib/libSystem.B.dylib'),dylib(12,'/Library/Frameworks/CydiaSubstrate.framework/CydiaSubstrate'),struct.pack('<12I',0x80000022,48,rebase_off,len(rebase),bind_off,len(bind),0,0,0,0,0,0),struct.pack('<6I',2,24,symoff,len(imports),stroff,len(strings)),struct.pack('<20I',11,80,0,0,0,0,0,len(imports),0,0,0,0,0,0,0,0,0,0,0,0),struct.pack('<4I',0x25,16,0x60000,0x60000)]
header=struct.pack('<7I',0xfeedface,12,9,6,len(commands),sum(map(len,commands)),0x85)+b''.join(commands)
assert len(header)<=0x400,len(header)
out=bytearray(0x4000);out[:len(header)]=header;out[0x400:0x400+len(code)]=code
out[0xb00:0xb00+len(b'/var/mobile/Documents/CS/test.csa\0')]=b'/var/mobile/Documents/CS/test.csa\0';out[0xb80:0xb83]=b'rb\0'
struct.pack_into('<I',out,0x1000,CODE|1)
out[rebase_off:rebase_off+len(rebase)]=rebase;out[bind_off:bind_off+len(bind)]=bind;out[symoff:symoff+len(symtab)]=symtab;out[stroff:stroff+len(strings)]=strings
Path('src/CLEOiOS6.dylib').write_bytes(out)
Path('src/test.csa').write_bytes(bytes.fromhex('010005e803010005e803020001fbffffff'))
Path('src/layout.json').write_text(json.dumps({'base':BASE,'code':CODE,'symbols':symbols,'code_size':len(code)},indent=2))
print('Built ARMv7 iOS6 dylib',len(out),'code',len(code),'header',len(header))



