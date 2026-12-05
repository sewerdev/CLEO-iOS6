from pathlib import Path
import struct,json,re,hashlib
from keystone import Ks,KS_ARCH_ARM,KS_MODE_THUMB
# Keep the already-tested iOS 6 gesture, panel, and FPS implementation.
s=Path('src/build_overlay.py').read_text(encoding='utf-8-sig');exec(s[:s.index('# Native SCM bytecode')])
DATA=BASE+0x8000
for name in list(symbols):
 if BASE+0x2000<=symbols[name]<BASE+0x4000:symbols[name]+=0x6000
for label in strings.values():symbols[label]+=0x2800
# Existing text strings move to __TEXT + 0x4000; new strings share the same pool.
def string(s):
 if s not in strings:
  label='str'+str(len(strings));strings[s]=label;symbols[label]=BASE+0x4000+len(cstring);cstring.extend(s.encode()+b'\0')
 return strings[s]
fxt=Path('scripts/1_CHEATS_1.fxt').read_bytes().decode('cp866')
labels={line.split(' ',1)[0]:line.split(' ',1)[1] for line in fxt.splitlines() if ' ' in line and not line.startswith('#')}
cheat_titles=[labels['CHT_'+str(i)] for i in range(100)]
title_addresses=[symbols[string(t)] for t in cheat_titles];symbols['titles']=BASE+0x6800
# One shared row builder, instead of duplicating UI code for every cheat.
row='row_button:\npush {r4,r5,r6,r7,r8,lr}\nsub sp,#16\nmov r4,r1\nmov r8,r2\nbl nsstring\nmov r6,r0\nadr.w r5,ui\nldr r5,[r5,#0x14]\n'+cls('UIButton')+'movs r2,#1\n'+msg('buttonWithType:')+'mov r7,r0\n'
row+=rect(20,0,460,36).replace(imm('r3',0),'mov r3,r8\n')+'mov r0,r7\nmov r2,r6\nmovs r3,#0\n'+msg('setTitle:forState:')+'mov r0,r7\nmov r2,r4\n'+msg('setTag:')
row+=adr('r0','press:')+call('_sel_registerName')+'mov r3,r0\nadr.w r2,ui\nldr r2,[r2,#4]\nmov r0,r7\nmovs r12,#0x40\nstr r12,[sp]\n'+msg('addTarget:action:forControlEvents:')
row+='sub r0,r4,#100\n'+imm('r1',0x697d04)+'ldrb r0,[r1,r0]\ncmp r0,#0\nbeq row_plain\n'+cls('UIColor')+msg('greenColor')+'mov r2,r0\nmov r0,r7\nmovs r3,#0\n'+msg('setTitleColor:forState:')+'row_plain:\nmov r0,r5\nmov r2,r7\n'+msg('addSubview:')+'add sp,#16\npop {r4,r5,r6,r7,r8,pc}\n'
def nav(title,tag,x,w):
 return button(title,tag,420).replace(imm('r2',struct.unpack('<I',struct.pack('<f',20))[0]),imm('r2',struct.unpack('<I',struct.pack('<f',x))[0])).replace(imm('r12',struct.unpack('<I',struct.pack('<f',460))[0]),imm('r12',struct.unpack('<I',struct.pack('<f',w))[0]))
main='show_main:\npush {r4,r5,r6,r7,lr}\nsub sp,#12\nadr.w r4,ui\nldr r0,[r4,#0xc]\ncmp r0,#0\nbne main_done\nbl new_panel\nmov r5,r0\n'+ns('CLEO CHEATS | Sewerdev')+'bl panel_title\nldr r7,[r4,#0x20]\nlsl r7,r7,#3\nmovs r6,#0\nmain_row:\ncmp r6,#8\nbhs main_nav\ncmp r7,#100\nbhs main_nav\nadr.w r0,titles\nldr.w r1,[r0,r7,lsl #2]\nadd r0,r0,r1\nadd r1,r7,#100\nmovs r2,#40\nmul r2,r2,r6\nadds r2,#70\nvmov s0,r2\nvcvt.f32.s32 s0,s0\nvmov r2,s0\nbl row_button\nadds r6,#1\nadds r7,#1\nb main_row\nmain_nav:\n'
for title,tag,x,w in [('◀',7,20,90),('▶',8,120,90),('Настройки',4,220,150),('Закрыть',0,380,100)]:main+=nav(title,tag,x,w)
main+='main_done:\nadd sp,#12\npop {r4,r5,r6,r7,pc}\n'+row
start=a.index('show_main:');end=a.index('show_settings:',start);a=a[:start]+main+a[end:]
start=a.index('pressed:');end=a.index('fps_toggle:',start)
a=a[:start]+'''pressed:
 push {r4,r5,r6,lr}
 mov r0,r2
'''+msg('tag')+'''mov r4,r0
 bl close_panel
 cmp r4,#0
 beq press_done
 cmp r4,#4
 beq press_settings
 cmp r4,#5
 beq press_fps
 cmp r4,#6
 beq press_back
 cmp r4,#7
 beq press_prev
 cmp r4,#8
 beq press_next
 cmp r4,#100
 blo press_done
 cmp r4,#199
 bhi press_done
 adr.w r0,queue
 str r4,[r0]
 b press_done
press_prev:
 adr.w r5,ui
 ldr r0,[r5,#0x20]
 cmp r0,#0
 beq press_back
 subs r0,#1
 str r0,[r5,#0x20]
 b press_back
press_next:
 adr.w r5,ui
 ldr r0,[r5,#0x20]
 cmp r0,#12
 bhs press_back
 adds r0,#1
 str r0,[r5,#0x20]
 b press_back
press_fps:
 bl fps_toggle
press_settings:
 bl show_settings
 b press_done
press_back:
 bl show_main
press_done:
 pop {r4,r5,r6,pc}
''' +a[end:]
# Execute requested native cheats on the game thread, once, outside the UI handler.
a=a[:a.index('\nhook:')+1]+'''hook:
 push {r4,r5,r6,r7,lr}
 sub sp,#4
 adr.w r0,original
 ldr r0,[r0]
 blx r0
 adr.w r4,queue
 ldr r5,[r4]
 cmp r5,#0
 beq native_done
 movs r0,#0
 str r0,[r4]
 sub r5,r5,#100
 cmp r5,#99
 bhi native_done
 mov.w r0,#-1
'''+imm('r12',0x19d871)+'''blx r12
 cmp r0,#0
 beq native_not_playing
'''+imm('r6',0x49f940)+'''ldr.w r0,[r6,r5,lsl #2]
 cmp r0,#0
 beq native_toggle
 blx r0
 b native_success
native_toggle:
'''+imm('r6',0x697d04)+'''ldrb r0,[r6,r5]
 eor r0,r0,#1
 strb r0,[r6,r5]
native_success:
 adr.w r0,state
 movs r1,#2
 str r1,[r0]
 str r5,[r0,#4]
 ldr r1,[r0,#8]
 adds r1,#1
 str r1,[r0,#8]
 b native_done
native_not_playing:
 adr.w r0,state
 movs r1,#4
 str r1,[r0]
native_done:
 add sp,#4
 pop {r4,r5,r6,r7,pc}
'''
# Relocate all address materialization; no dependence on the module's load address.
a=re.sub(r'#([0-9]+)(?![0-9a-zA-Z])',lambda m:'#0x'+format(int(m[1]),'x'),a)
k=Ks(KS_ARCH_ARM,KS_MODE_THUMB)
def resolve(name,value):
 name=name.decode()
 if name not in symbols:return False
 value[0]=symbols[name];return True
k.sym_resolver=resolve
refs=[]
def wide_ref(m):
 reg,label=m.group(1),m.group(2);i=len(refs);refs.append((reg,label));return f'movw {reg},#{i:#x}\nmovt {reg},#0xabcd\nadd {reg},pc'
a=re.sub(r'adr\.w (r[0-9]+),([A-Za-z_][A-Za-z_0-9]*)',wide_ref,a)
names=list(dict.fromkeys([label for reg,label in refs]+re.findall(r'^([A-Za-z_][A-Za-z_0-9]*):',a,re.M)))
raw=bytes(k.asm(a+'\n.align 2\n'+''.join('.word '+v+'\n' for v in names),CODE)[0]);locations=dict(zip(names,struct.unpack('<'+'I'*len(names),raw[-4*len(names):])));code=bytearray(raw[:-4*len(names)])
from capstone import Cs,CS_ARCH_ARM,CS_MODE_THUMB
ins=list(Cs(CS_ARCH_ARM,CS_MODE_THUMB).disasm(code,CODE));patched=0
for j,i in enumerate(ins):
 if i.mnemonic=='movt' and i.op_str.endswith('#0xabcd'):
  prev=ins[j-1];idx=int(prev.op_str.split('#')[1],0);reg,label=refs[idx];delta=(locations[label]-(prev.address+12))&0xffffffff
  patch=bytes(k.asm(f'movw {reg},#{delta&65535:#x};movt {reg},#{delta>>16:#x};add {reg},pc',prev.address)[0]);assert len(patch)==10;off=prev.address-CODE;code[off:off+10]=patch;patched+=1
assert patched==len(refs),(patched,len(refs));assert len(code)<0x3c00;assert len(cstring)<0x2800
# Mach-O sections/imports follow the same tested iOS 6 layout, with more room for FXT text.
old=Path('src/build_minimal.py').read_text();defs=old[old.index('def pad('):old.index("imports=[('_MSHookFunction'")];exec(defs)
rebase=bytes([0x11,0x21,0,0x51,0]);bind=b''
for i,(name,ordinal) in enumerate(imports):bind+=bytes([0x10|ordinal,0x40])+name.encode()+b'\0'+bytes([0x51,0x71])+uleb(0x40+4*i)+bytes([0x90])
bind+=b'\0';ro=0xa000;bo=ro+len(rebase);so=(bo+len(bind)+3)&~3;strtab=b'\0';syms=b''
for name,ordinal in imports:syms+=struct.pack('<IBBHI',len(strtab),1,0,ordinal<<8,0);strtab+=name.encode()+b'\0'
st=so+len(syms)
commands=[segment('__TEXT',BASE,0x8000,0,0x8000,7,5,[section('__text','__TEXT',CODE,len(code),0x400,2,0x80000400),section('__cstring','__TEXT',BASE+0x4000,len(cstring),0x4000,0,2)]),segment('__DATA',DATA,0x2000,0x8000,0x2000,3,3,[section('__mod_init_func','__DATA',DATA,4,0x8000,2,9),section('__data','__DATA',DATA+4,0x1ffc,0x8004,2,0)]),segment('__LINKEDIT',BASE+0xa000,0x1000,0xa000,0x1000,1,1,[]),dylib(13,'/Library/MobileSubstrate/DynamicLibraries/CLEOiOS6.dylib'),dylib(12,'/usr/lib/libSystem.B.dylib'),dylib(12,'/Library/Frameworks/CydiaSubstrate.framework/CydiaSubstrate'),dylib(12,'/usr/lib/libobjc.A.dylib'),struct.pack('<12I',0x80000022,48,ro,len(rebase),bo,len(bind),0,0,0,0,0,0),struct.pack('<6I',2,24,so,len(imports),st,len(strtab)),struct.pack('<20I',11,80,0,0,0,0,0,len(imports),0,0,0,0,0,0,0,0,0,0,0,0),struct.pack('<4I',0x25,16,0x60000,0x60000)]
header=struct.pack('<7I',0xfeedface,12,9,6,len(commands),sum(map(len,commands)),0x85)+b''.join(commands);assert len(header)<=0x400
out=bytearray(0xb000);out[:len(header)]=header;out[0x400:0x400+len(code)]=code;out[0x4000:0x4000+len(cstring)]=cstring
for i,v in enumerate(title_addresses):struct.pack_into('<i',out,0x6800+4*i,v-symbols['titles'])
struct.pack_into('<I',out,0x8000,CODE|1)
for off,data in [(ro,rebase),(bo,bind),(so,syms),(st,strtab)]:out[off:off+len(data)]=data
Path('src/CLEOiOS6.dylib').write_bytes(out);Path('src/functions.json').write_text(json.dumps(locations));Path('src/layout.json').write_text(json.dumps({'base':BASE,'data':DATA,'symbols':symbols,'code_size':len(code)},indent=2));Path('src/menu-assembly.txt').write_text(a)
Path('src/imported-menu-port.json').write_text(json.dumps({'source_csi_sha256':hashlib.sha256(Path('scripts/1_CHEATS_1.csi').read_bytes()).hexdigest(),'source_fxt_sha256':hashlib.sha256(Path('scripts/1_CHEATS_1.fxt').read_bytes()).hexdigest(),'cheat_titles':cheat_titles,'native_function_table':hex(0x49f940),'native_flags':hex(0x697d04),'adaptation_author':'Sewerdev','original_script_author':'Slogon111','port_kind':'native iOS UI/cheat adaptation, not a general CSI bytecode runtime'},ensure_ascii=False,indent=2),encoding='utf-8')
print('Built imported menu port:',len(out),'code',len(code),'text',len(cstring),'cheats',len(cheat_titles))
