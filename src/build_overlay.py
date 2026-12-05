from pathlib import Path
import struct,json,re
from keystone import Ks,KS_ARCH_ARM,KS_MODE_THUMB
BASE=0x10000000;CODE=BASE+0x400;DATA=BASE+0x2000
symbols={'init_ptr':DATA,'original':DATA+4,'state':DATA+8,'length':DATA+12,'steps':DATA+16,'queue':DATA+20,'draw_original':DATA+24,'imports':DATA+0x40,'ui':DATA+0x100,'script_obj':DATA+0x200,'buffer':DATA+0x800,'path':BASE+0x3000,'mode':BASE+0x3080}
imports=[('_MSHookFunction',2),('_fopen',1),('_fread',1),('_fclose',1),('_objc_msgSend',3),('_sel_registerName',3),('_objc_getClass',3),('_objc_allocateClassPair',3),('_class_addMethod',3),('_objc_registerClassPair',3),('_mprotect',1),('_sys_icache_invalidate',1),('_memset',1),('_fwrite',1),('_vm_protect',1),('_mach_task_self_',1)]
strings={};cstring=bytearray()
def string(s):
 if s not in strings:
  label='str'+str(len(strings));strings[s]=label;symbols[label]=BASE+0x1800+len(cstring);cstring.extend(s.encode()+b'\0')
 return strings[s]
def adr(r,s):return f'adr.w {r},{string(s)}\n'
def call(name):return f'adr.w r12,imports\nldr.w r12,[r12,#{imports.index(next(x for x in imports if x[0]==name))*4:#x}]\nblx r12\n'
def msg(sel):return adr('r1',sel)+'bl message\n'
def cls(s):return adr('r0',s)+call('_objc_getClass')
def ns(s):return adr('r0',s)+'bl nsstring\n'
def imm(r,v):return f'movw {r},#{v&65535:#x}\nmovt {r},#{v>>16:#x}\n'
def hook(target,label,orig):return imm('r0',target|1)+f'adr.w r1,{label}\norr r1,r1,#1\nadr.w r2,{orig}\n'+call('_MSHookFunction')
a='init:\npush {r4,r5,r6,lr}\n'+hook(0x11d114,'hook','original')+hook(0x406544,'draw_hook','draw_original')+'pop {r4,r5,r6,pc}\n'
a+='message:\npush {r0,r2,r3,lr}\nmov r0,r1\n'+call('_sel_registerName')+'mov r1,r0\npop {r0,r2,r3,lr}\nadr.w r12,imports\nldr r12,[r12,#0x10]\nbx r12\n'
a+='nsstring:\npush {r4,lr}\nmov r4,r0\n'+cls('NSString')+'mov r2,r4\n'+msg('stringWithUTF8String:')+'pop {r4,pc}\n'
a+='draw_hook:\npush {r0,r1,r2,r3,r4,r5,r6,r7,r12,lr}\nadr.w r4,ui\nldr r0,[r4]\ncmp r0,#0\nbne ui_ready\nldr r0,[sp]\nstr r0,[r4,#0x1c]\nbl setup_ui\nui_ready:\nldr r0,[r4,#8]\ncmp r0,#0\nbeq ui_done\nmov r5,r0\nmovs r0,#0\nstr r0,[r4,#8]\ncmp r5,#3\nbeq request_close\ncmp r5,#2\nbeq request_settings\nbl show_main\nb ui_done\nrequest_close:\nbl close_panel\nb ui_done\nrequest_settings:\nbl close_panel\nbl show_settings\nui_done:\npop {r0,r1,r2,r3,r4,r5,r6,r7,r12,lr}\nadr.w r12,draw_original\nldr r12,[r12]\nbx r12\n'
a+='setup_ui:\npush {r4,r5,r6,r7,lr}\nsub sp,#4\nadr.w r4,ui\n'+'ldr r0,[r4,#0x1c]\n'+msg('view')+'cmp r0,#0\nbeq setup_done\nmov r7,r0\nstr r7,[r4,#0x1c]\n'+cls('NSObject')+adr('r1','CLEOiOS6Menu')+'movs r2,#0\n'+call('_objc_allocateClassPair')+'cmp r0,#0\nbeq setup_done\nmov r5,r0\n'
for sel,label,types in [('show:','show_callback','v@:@'),('press:','pressed','v@:@')]:
 a+=adr('r0',sel)+call('_sel_registerName')+'mov r1,r0\nmov r0,r5\n'+f'adr.w r2,{label}\norr r2,r2,#1\n'+adr('r3',types)+call('_class_addMethod')
a+='mov r0,r5\n'+call('_objc_registerClassPair')+'mov r0,r5\n'+msg('alloc')+msg('init')+'str r0,[r4,#4]\n'+cls('UISwipeGestureRecognizer')+msg('alloc')+'mov r5,r0\n'+adr('r0','show:')+call('_sel_registerName')+'mov r3,r0\nmov r0,r5\nldr r2,[r4,#4]\n'+msg('initWithTarget:action:')+'mov r5,r0\nmovs r2,#4\n'+msg('setDirection:')+'mov r0,r5\nmovs r2,#0\n'+msg('setCancelsTouchesInView:')+'mov r0,r7\nmov r2,r5\n'+msg('addGestureRecognizer:')+'movs r0,#1\nstr r0,[r4]\nstr r0,[r4,#0x10]\nbl config_read\nsetup_done:\nadd sp,#4\npop {r4,r5,r6,r7,pc}\n'
a+='show_callback:\nb show_main\n'
# UIView overlay; all UIKit work stays on the main render thread.
def rect(x,y,w,h):
 return imm('r2',struct.unpack('<I',struct.pack('<f',x))[0])+imm('r3',struct.unpack('<I',struct.pack('<f',y))[0])+imm('r12',struct.unpack('<I',struct.pack('<f',w))[0])+'str r12,[sp]\n'+imm('r12',struct.unpack('<I',struct.pack('<f',h))[0])+'str r12,[sp,#4]\n'+msg('setFrame:')
def button(title,tag,y):
 return ns(title)+'mov r6,r0\n'+cls('UIButton')+'movs r2,#1\n'+msg('buttonWithType:')+'mov r7,r0\n'+rect(20,y,460,48)+'mov r0,r7\nmov r2,r6\nmovs r3,#0\n'+msg('setTitle:forState:')+'mov r0,r7\n'+f'movs r2,#{tag}\n'+msg('setTag:')+adr('r0','press:')+call('_sel_registerName')+'mov r3,r0\nadr.w r2,ui\nldr r2,[r2,#4]\nmov r0,r7\nmovs r12,#0x40\nstr r12,[sp]\n'+msg('addTarget:action:forControlEvents:')+'mov r0,r5\nmov r2,r7\n'+msg('addSubview:')
a+='close_panel:\npush {r4,lr}\nadr.w r4,ui\nldr r0,[r4,#0x14]\n'+msg('removeFromSuperview')+'ldr r0,[r4,#0x14]\n'+msg('release')+'movs r0,#0\nstr r0,[r4,#0x14]\nstr r0,[r4,#0xc]\npop {r4,pc}\n'
a+='new_panel:\npush {r4,r5,r6,r7,lr}\nsub sp,#12\nadr.w r4,ui\n'+cls('UIView')+msg('alloc')+msg('init')+'mov r5,r0\n'+rect(262,110,500,500)+cls('UIColor')+msg('blackColor')+'mov r2,r0\nmov r0,r5\n'+msg('setBackgroundColor:')+'mov r0,r5\n'+imm('r2',0x3f700000)+msg('setAlpha:')+'str r5,[r4,#0x14]\nmovs r0,#1\nstr r0,[r4,#0xc]\nldr r0,[r4,#0x1c]\nmov r2,r5\n'+msg('addSubview:')+'mov r0,r5\nadd sp,#12\npop {r4,r5,r6,r7,pc}\n'
a+='panel_title:\npush {r4,r5,r6,r7,lr}\nsub sp,#12\nmov r6,r0\n'+cls('UILabel')+msg('alloc')+msg('init')+'mov r7,r0\n'+rect(20,12,460,48)+'mov r0,r7\nmov r2,r6\n'+msg('setText:')+cls('UIColor')+msg('whiteColor')+'mov r2,r0\nmov r0,r7\n'+msg('setTextColor:')+cls('UIColor')+msg('clearColor')+'mov r2,r0\nmov r0,r7\n'+msg('setBackgroundColor:')+'mov r0,r7\nmovs r2,#1\n'+msg('setTextAlignment:')+'mov r0,r5\nmov r2,r7\n'+msg('addSubview:')+'mov r0,r7\n'+msg('release')+'add sp,#12\npop {r4,r5,r6,r7,pc}\n'
a+='show_main:\npush {r4,r5,r6,r7,lr}\nsub sp,#12\nadr.w r4,ui\nldr r0,[r4,#0xc]\ncmp r0,#0\nbne main_done\nbl new_panel\nmov r5,r0\n'+ns('CLEO | ЧИТ-МЕНЮ')+'bl panel_title\n'
for title,tag,y in [('Оружие: M4, пистолет, дробовик',1,80),('Здоровье, броня, $250000',2,150),('Снять розыск',3,220),('Настройки',4,290),('Закрыть',0,410)]:a+=button(title,tag,y)
a+='main_done:\nadd sp,#12\npop {r4,r5,r6,r7,pc}\n'
a+='show_settings:\npush {r4,r5,r6,r7,lr}\nsub sp,#12\nbl new_panel\nmov r5,r0\n'+ns('CLEO | НАСТРОЙКИ')+'bl panel_title\nadr.w r4,ui\nldr r0,[r4,#0x10]\ncmp r0,#0\nbeq off_button\n'+button('Разблокировка 60 FPS: ВКЛ',5,100)+'b settings_buttons\noff_button:\n'+button('Разблокировка 60 FPS: ВЫКЛ',5,100)+'settings_buttons:\n'+button('Назад',6,340)+button('Закрыть',0,410)+'add sp,#12\npop {r4,r5,r6,r7,pc}\n'
a+='pressed:\npush {r4,r5,r6,lr}\nmov r0,r2\n'+msg('tag')+'mov r4,r0\nbl close_panel\ncmp r4,#0\nbeq press_done\ncmp r4,#4\nbeq press_settings\ncmp r4,#6\nbeq press_back\ncmp r4,#5\nbne press_cheat\nbl fps_toggle\nbl show_settings\nb press_done\npress_cheat:\nadr.w r0,queue\nstr r4,[r0]\nb press_done\npress_settings:\nbl show_settings\nb press_done\npress_back:\nbl show_main\npress_done:\npop {r4,r5,r6,pc}\n'
# Patch only the established timing instructions. Writes are synchronized with the game's script tick.
a+='fps_toggle:\npush {r4,r5,r6,lr}\nadr.w r4,ui\nldr r5,[r4,#0x10]\neor r5,r5,#1\n'+'sub sp,#8\nadr.w r0,imports\nldr r0,[r0,#0x3c]\nldr r0,[r0]\n'+imm('r1',0x3e1000)+'movw r2,#0x1000\nmovs r3,#0\nmovs r12,#0x17\nstr r12,[sp]\n'+call('_vm_protect')+'add sp,#8\n'+'cmp r0,#0\nbne fps_done\nstr r5,[r4,#0x10]\n'+imm('r0',0x3e1184)+'cmp r5,#0\nbeq fps_disable\nmovw r1,#0x213c\nstrh r1,[r0]\nmovw r1,#0xbf00\nstrh r1,[r0,#0x5e]\nb fps_flush\nfps_disable:\nmovw r1,#0x211e\nstrh r1,[r0]\nmovw r1,#0xdd05\nstrh r1,[r0,#0x5e]\nfps_flush:\n'+imm('r0',0x3e1000)+'movw r1,#0x1000\n'+call('_sys_icache_invalidate')+'bl config_write\nfps_done:\npop {r4,r5,r6,pc}\n'
a+='config_read:\npush {r4,r5,r6,lr}\nadr.w r4,ui\n'+adr('r0','/var/mobile/Documents/CLEOiOS6-fps.bin')+adr('r1','rb')+call('_fopen')+'cmp r0,#0\nbeq config_read_done\nmov r5,r0\nadd r0,r4,#0x18\nmovs r1,#4\nmovs r2,#1\nmov r3,r5\n'+call('_fread')+'mov r6,r0\nmov r0,r5\n'+call('_fclose')+'cmp r6,#1\nbne config_read_done\nldr r0,[r4,#0x18]\ncmp r0,#0\nbne config_read_done\nbl fps_toggle\nconfig_read_done:\npop {r4,r5,r6,pc}\n'
a+='config_write:\npush {r4,r5,r6,lr}\nadr.w r4,ui\n'+adr('r0','/var/mobile/Documents/CLEOiOS6-fps.bin')+adr('r1','wb')+call('_fopen')+'cmp r0,#0\nbeq config_write_done\nmov r5,r0\nadd r0,r4,#0x10\nmovs r1,#4\nmovs r2,#1\nmov r3,r5\n'+call('_fwrite')+'mov r0,r5\n'+call('_fclose')+'config_write_done:\npop {r4,r5,r6,pc}\n'
a+='hook:\npush {r4,r5,r6,r7,lr}\nsub sp,#4\nadr.w r0,original\nldr r0,[r0]\nblx r0\nadr.w r7,state\nadr.w r0,queue\nldr r5,[r0]\ncmp r5,#0\nbeq already_loaded\nmovs r1,#0\nstr r1,[r0]\ncmp r5,#4\nbne run_action\nbl fps_toggle\nb already_loaded\nrun_action:\nadr.w r0,script_obj\nmovs r1,#0\nmovw r2,#0x100\n'+call('_memset')+'cmp r5,#1\nbeq action_weapons\ncmp r5,#2\nbeq action_health\nadr.w r0,script_wanted\nmovw r5,#WANTED_LENGTH\nb action_start\naction_weapons:\nadr.w r0,script_weapons\nmovw r5,#WEAPONS_LENGTH\nb action_start\naction_health:\nadr.w r0,script_health\nmovw r5,#HEALTH_LENGTH\naction_start:\nstr r5,[r7,#4]\nadr.w r4,script_obj\nstr r0,[r4,#0x10]\nstr r0,[r4,#0x14]\nmovs r0,#1\nstrb.w r0,[r4,#0xe4]\nmovs r0,#2\nstr r0,[r7]\n'
# Reuse tested bounded VM execution with base and length belonging to the selected bytecode.
old=Path('src/build_minimal.py').read_text();vm=old[old.index('already_loaded:'):old.index("'''",old.index('already_loaded:'))]
vm=vm.replace('adr.w r0,buffer','ldr r0,[r4,#0x10]')
a+=vm
# Native SCM bytecode, no Android-specific opcodes.
def op(n,*args):return struct.pack('<H',n)+b''.join(args)
def integer(n):return b'\x01'+struct.pack('<i',n)
def local(n):return b'\x03'+struct.pack('<H',n)
p0=integer(0);get=op(0x1f5,p0,local(0));end=op(0x4e)
health=get+op(0x223,local(0),integer(100))+op(0x35f,local(0),integer(100))+op(0x109,p0,integer(250000))+end
wanted=op(0x110,p0)+end
weapons=get
for m in [346,349,356]:weapons+=op(0x247,integer(m))
weapons+=op(0x38b)
for w in [22,25,31]:weapons+=op(0x1b2,local(0),integer(w),integer(500))
weapons+=end
scripts=bytearray()
for name,b in [('weapons',weapons),('health',health),('wanted',wanted)]:
 guard=op(0x256,p0); jump=op(0x4d,integer(-(len(guard)+7+len(b)-2))); b=guard+jump+b
 symbols['script_'+name]=BASE+0x1e00+len(scripts);scripts.extend(b);a=a.replace(name.upper()+'_LENGTH',hex(len(b)))
# Keystone defaults to hex for bare immediates: normalize all decimal literals explicitly.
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
labels=list(dict.fromkeys([label for reg,label in refs]+re.findall(r'^([A-Za-z_][A-Za-z_0-9]*):',a,re.M)))
raw=bytes(k.asm(a+'\n.align 2\n'+''.join('.word '+v+'\n' for v in labels),CODE)[0])
locations=dict(zip(labels,struct.unpack('<'+'I'*len(labels),raw[-4*len(labels):])))
code=bytearray(raw[:-4*len(labels)])
from capstone import Cs,CS_ARCH_ARM,CS_MODE_THUMB
ins=list(Cs(CS_ARCH_ARM,CS_MODE_THUMB).disasm(code,CODE))
for j,i in enumerate(ins):
 if i.mnemonic=='movt' and i.op_str.endswith('#0xabcd'):
  prev=ins[j-1];idx=int(prev.op_str.split('#')[1],0) if '#' in prev.op_str else 0;reg,label=refs[idx];target=locations[label];delta=(target-(prev.address+12))&0xffffffff
  patch=bytes(k.asm(f'movw {reg},#{delta&65535:#x};movt {reg},#{delta>>16:#x};add {reg},pc',prev.address)[0]);assert len(patch)==10
  off=prev.address-CODE;code[off:off+10]=patch
assert len(code)<0x1400,len(code);assert len(cstring)<0x800,len(cstring)
# Reuse the small, previously loaded Mach-O writer with a larger text segment.
tail=old[old.index('# Mach-O 32-bit dylib'):]
tail=tail.replace("imports=[('_MSHookFunction',2),('_fopen',1),('_fread',1),('_fclose',1)]",'')
tail=tail.replace('rebase_off=0x3000','rebase_off=0x6000')
tail=tail.replace("BASE,0x1000,0,0x1000","BASE,0x4000,0,0x4000").replace("DATA,0x2000,0x1000,0x2000","DATA,0x2000,0x4000,0x2000").replace("BASE+0x3000,0x1000,0x3000,0x1000","BASE+0x6000,0x1000,0x6000,0x1000")
tail=tail.replace("BASE+0xb00,0x84,0xb00","BASE+0x2000,len(cstring),0x2000").replace("DATA,4,0x1000","DATA,4,0x4000").replace("DATA+4,0x1ffc,0x1004","DATA+4,0x1ffc,0x4004")
tail=tail.replace("dylib(12,'/usr/lib/libSystem.B.dylib'),","dylib(12,'/usr/lib/libSystem.B.dylib'),")
tail=tail.replace("dylib(12,'/Library/Frameworks/CydiaSubstrate.framework/CydiaSubstrate'),","dylib(12,'/Library/Frameworks/CydiaSubstrate.framework/CydiaSubstrate'),dylib(12,'/usr/lib/libobjc.A.dylib'),")
tail=tail.replace('bytearray(0x4000)','bytearray(0x7000)')
tail=tail.replace("struct.pack_into('<I',out,0x1000,CODE|1)","struct.pack_into('<I',out,0x4000,CODE|1)\nout[0x2000:0x2000+len(cstring)]=cstring\nout[0x3400:0x3400+len(scripts)]=scripts")
tail=tail.replace('rebase_off=0x6000','rebase_off=0x3000').replace('BASE,0x4000,0,0x4000','BASE,0x1000,0,0x1000').replace('DATA,0x2000,0x4000,0x2000','DATA,0x2000,0x1000,0x2000').replace('BASE+0x6000,0x1000,0x6000,0x1000','BASE+0x3000,0x1000,0x3000,0x1000').replace('DATA,4,0x4000','DATA,4,0x1000').replace('DATA+4,0x1ffc,0x4004','DATA+4,0x1ffc,0x1004').replace('BASE+0x2000,len(cstring),0x2000','BASE+0xb00,len(cstring),0xb00').replace('bytearray(0x7000)','bytearray(0x4000)').replace('out,0x4000,CODE|1','out,0x1000,CODE|1').replace('out[0x2000:0x2000+len(cstring)]','out[0xb00:0xb00+len(cstring)]').replace('out[0x3400:0x3400+len(scripts)]','out[0xe00:0xe00+len(scripts)]')
tail=tail.replace('BASE,0x1000,0,0x1000','BASE,0x2000,0,0x2000').replace('DATA,0x2000,0x1000,0x2000','DATA,0x2000,0x2000,0x2000').replace('BASE+0x3000,0x1000,0x3000,0x1000','BASE+0x4000,0x1000,0x4000,0x1000').replace('rebase_off=0x3000','rebase_off=0x4000').replace('DATA,4,0x1000','DATA,4,0x2000').replace('DATA+4,0x1ffc,0x1004','DATA+4,0x1ffc,0x2004').replace('BASE+0xb00,len(cstring),0xb00','BASE+0x1400,len(cstring),0x1400').replace('bytearray(0x4000)','bytearray(0x5000)').replace('out,0x1000,CODE|1','out,0x2000,CODE|1').replace('out[0xb00:0xb00+len(cstring)]','out[0x1400:0x1400+len(cstring)]').replace('out[0xe00:0xe00+len(scripts)]','out[0x1c00:0x1c00+len(scripts)]')
tail='\n'.join(line for line in tail.split('\n') if not line.startswith('out[0xb00:'))
tail=tail.replace('BASE+0x1400,len(cstring),0x1400','BASE+0x1800,len(cstring),0x1800').replace('out[0x1400:0x1400+len(cstring)]','out[0x1800:0x1800+len(cstring)]').replace('out[0x1c00:0x1c00+len(scripts)]','out[0x1e00:0x1e00+len(scripts)]')
exec(tail)
Path('src/menu-assembly.txt').write_text(a)
Path('src/functions.json').write_text(json.dumps(locations))
print('Menu strings',len(cstring),'scripts',len(scripts),'code',len(code))
