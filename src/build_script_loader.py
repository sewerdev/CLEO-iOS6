from pathlib import Path
import struct
source=Path('src/build_imported_menu.py').read_text(encoding='utf-8-sig')
exec(source[:source.index('# Relocate all address materialization')])
imports.extend((n,1) for n in ['_opendir','_readdir','_closedir','_malloc','_free'])
imports.append(('_objc_msgSend_stret',3))
symbols['runtime_context']=DATA+0x200
elf=Path('src/compiler/runtime.elf').read_bytes()
shoff=struct.unpack_from('<I',elf,32)[0];shnum,shstr=struct.unpack_from('<HH',elf,48)
sections=[struct.unpack_from('<10I',elf,shoff+i*40) for i in range(shnum)]
assert not any(sec[1] in (4,9) and sec[5] for sec in sections),'Runtime requires unsupported ELF relocations'
strings_section=sections[shstr];shnames=elf[strings_section[4]:strings_section[4]+strings_section[5]]
def zstr(buf,off):return buf[off:buf.index(b'\0',off)].decode()
chunks=[]
for sec in sections:
 name=zstr(shnames,sec[0])
 if name in ('.text','.rodata'):chunks.append((sec[3]-BASE,elf[sec[4]:sec[4]+sec[5]]))
 if sec[1]==2:
  ss=sections[sec[6]];namesbuf=elf[ss[4]:ss[4]+ss[5]]
  for off in range(sec[4],sec[4]+sec[5],16):
   n,v,size,info,other,idx=struct.unpack_from('<IIIBBH',elf,off)
   name2=zstr(namesbuf,n)
   if name2.startswith('rt_'):symbols[name2]=v
def rt(name):return 'adr.w r12,'+name+'\nblx r12\n'
def ctx():return 'adr.w r0,runtime_context\nldr r0,[r0]\n'
# Keep the native cheats in their own submenu.
a=a.replace('show_main:\n','show_cheats:\n',1)
a=a.replace('bl show_main\npress_done:', 'bl show_cheats\npress_done:')
# Rows outside the cheat range must never read the native cheat flags.
a=a.replace('sub r0,r4,#100\n','cmp r4,#100\nblo row_plain\ncmp r4,#199\nbhi row_plain\nsub r0,r4,#100\n',1)
root='show_main:\npush {r4,r5,r6,r7,lr}\nsub sp,#4\nadr.w r4,ui\nldr r0,[r4,#0xc]\ncmp r0,#0\nbne root_done\nbl new_panel\nmov r5,r0\n'+ns('CLEO | Sewerdev')+'bl panel_title\nldr r7,[r4,#0x24]\nlsl r7,r7,#3\nmovs r6,#0\nroot_row:\ncmp r6,#8\nbhs root_nav\ncmp r7,#0\nbne root_import\n'+adr('r0','Читы')+'movs r1,#30\nb root_add\nroot_import:\n'+ctx()+rt('rt_count')+'cmp r7,r0\nbhi root_nav\n'+ctx()+'sub r1,r7,#1\n'+rt('rt_title')+'sub r1,r7,#1\naddw r1,r1,#1000\nroot_add:\nmovs r2,#40\nmul r2,r2,r6\nadds r2,#70\nvmov s0,r2\nvcvt.f32.s32 s0,s0\nvmov r2,s0\nbl row_button\nadds r7,#1\nadds r6,#1\nb root_row\nroot_nav:\n'
for title,tag,x,w in [('◀',17,20,60),('▶',18,85,60),('Импорт',20,150,100),('Настройки',4,255,125),('Закрыть',0,385,95)]:root+=nav(title,tag,x,w)
root+='root_done:\nadd sp,#4\npop {r4,r5,r6,r7,pc}\n'
a+=root
# Script details show compatibility errors before offering execution.
a+='show_script:\npush {r4,r5,r6,r7,lr}\nsub sp,#4\nadr.w r4,ui\nbl new_panel\nmov r5,r0\n'+ctx()+'ldr r1,[r4,#0x2c]\n'+rt('rt_title')+'bl nsstring\nbl panel_title\n'+ctx()+'ldr r1,[r4,#0x2c]\n'+rt('rt_reason')+'movs r1,#0\n'+imm('r2',0x42c80000)+'bl row_button\n'+ctx()+'ldr r1,[r4,#0x2c]\n'+rt('rt_status')+'cmp r0,#3\nbhs script_buttons\n'+button('Запуск / остановка',21,200)+'script_buttons:\n'+button('Назад',6,340)+button('Закрыть',0,410)+'add sp,#4\npop {r4,r5,r6,r7,pc}\n'
# Dispatch root navigation and scripts ahead of the existing cheat dispatcher.
needle='cmp r4,#100\n blo press_done'
assert needle in a
dispatch='''cmp r4,#6
 beq root_back
 cmp r4,#30
 beq root_cheats
 cmp r4,#17
 beq root_prev
 cmp r4,#18
 beq root_next
 cmp r4,#20
 beq root_refresh
 cmp r4,#21
 beq root_run
 cmp r4,#1000
 bhs root_select
 '''
# The old tag-6 handler precedes this insertion.
a=a.replace('cmp r4,#6\n beq press_back','cmp r4,#6\n beq root_back')
a=a.replace(needle,dispatch+needle)
extra='root_back:\nbl show_main\nb press_done\nroot_cheats:\nadr.w r0,ui\nmovs r1,#0\nstr r1,[r0,#0x20]\nbl show_cheats\nb press_done\nroot_prev:\nadr.w r5,ui\nldr r0,[r5,#0x24]\ncmp r0,#0\nbeq root_back\nsubs r0,#1\nstr r0,[r5,#0x24]\nb root_back\nroot_next:\nadr.w r5,ui\nldr r0,[r5,#0x24]\ncmp r0,#2\nbhs root_back\nadds r0,#1\nstr r0,[r5,#0x24]\nb root_back\nroot_refresh:\n'+ctx()+rt('rt_refresh')+'b press_done\nroot_run:\nadr.w r5,ui\n'+ctx()+'ldr r1,[r5,#0x2c]\n'+rt('rt_request')+'b press_done\nroot_select:\nsubw r4,r4,#1000\nadr.w r5,ui\nstr r4,[r5,#0x2c]\n'+ctx()+'mov r1,r4\n'+rt('rt_adapter')+'cmp r0,#0\nbne root_cheats\nbl show_script\nb press_done\n'
a=a.replace('press_done:\n',extra+'press_done:\n',1)
hookpoint='blx r0\n adr.w r4,queue'
assert hookpoint in a
worker='blx r0\n adr.w r4,runtime_context\nldr r0,[r4]\ncmp r0,#0\nbne runtime_ready\nadr.w r0,imports\nadr.w r1,ui\n'+rt('rt_create')+'str r0,[r4]\nruntime_ready:\n'+rt('rt_tick')+'adr.w r4,queue'
a=a.replace(hookpoint,worker)
# Open the channel in Telegram when available, otherwise use its web link.
a=a.replace('settings_buttons:\n','settings_buttons:\n'+button('Telegram: @VestronVulture',22,200),1)
a=a.replace('cmp r4,#30\n','cmp r4,#22\n beq press_telegram\n cmp r4,#30\n',1)
a=a.replace('press_done:\n','press_telegram:\nbl open_telegram\nb press_done\npress_done:\n',1)
a+='open_telegram:\npush {r4,r5,r6,lr}\n'+ns('tg://resolve?domain=VestronVulture')+'mov r6,r0\n'+cls('NSURL')+'mov r2,r6\n'+msg('URLWithString:')+'mov r5,r0\n'+cls('UIApplication')+msg('sharedApplication')+'mov r4,r0\nmov r2,r5\n'+msg('canOpenURL:')+'cmp r0,#0\nbne telegram_open\n'+ns('https://t.me/VestronVulture')+'mov r6,r0\n'+cls('NSURL')+'mov r2,r6\n'+msg('URLWithString:')+'mov r5,r0\ntelegram_open:\nmov r0,r4\nmov r2,r5\n'+msg('openURL:')+'pop {r4,r5,r6,pc}\n'
# Wrap both paginated lists, and retain the cheat page on re-entry.
a=a.replace('root_cheats:\nadr.w r0,ui\nmovs r1,#0\nstr r1,[r0,#0x20]\nbl show_cheats', 'root_cheats:\nbl show_cheats')
# The shared cheat list has thirteen pages (100 entries, eight per page).
a=a.replace('cmp r0,#0\n beq press_back\n subs r0,#1', 'cmp r0,#0\n bne cheat_prev_decrement\n movs r0,#13\ncheat_prev_decrement:\n subs r0,#1')
a=a.replace('cmp r0,#12\n bhs press_back\n adds r0,#1', 'cmp r0,#12\n blo cheat_next_increment\n movs r0,#0\n b cheat_next_store\ncheat_next_increment:\n adds r0,#1\ncheat_next_store:')
# Number of root pages depends on the currently discovered scripts, plus Cheats.
start=a.index('root_prev:');end=a.index('root_refresh:',start)
a=a[:start]+'root_prev:\nadr.w r5,ui\nldr r6,[r5,#0x24]\ncmp r6,#0\nbne root_prev_decrement\n'+ctx()+rt('rt_count')+'lsr r6,r0,#3\nstr r6,[r5,#0x24]\nb root_back\nroot_prev_decrement:\nsubs r6,#1\nstr r6,[r5,#0x24]\nb root_back\nroot_next:\nadr.w r5,ui\nldr r6,[r5,#0x24]\n'+ctx()+rt('rt_count')+'lsr r0,r0,#3\ncmp r6,r0\nblo root_next_increment\nmovs r6,#0\nb root_next_store\nroot_next_increment:\nadds r6,#1\nroot_next_store:\nstr r6,[r5,#0x24]\nb root_back\n'+a[end:]

# UIKit initialization belongs to viewDidLoad, never the GL draw callback.
a=a.replace(hook(0x406544,'draw_hook','draw_original'),hook(0x4060c8,'lifecycle_hook','draw_original'))
start=a.index('draw_hook:');end=a.index('setup_ui:',start)
a=a[:start]+'lifecycle_hook:\npush {r4,r5,r6,lr}\nmov r4,r0\nadr.w r12,draw_original\nldr r12,[r12]\nblx r12\nadr.w r5,ui\nldr r0,[r5]\ncmp r0,#0\nbne lifecycle_done\nstr r4,[r5,#0x1c]\nbl setup_ui\nlifecycle_done:\npop {r4,r5,r6,pc}\npoll_ui:\npush {r4,r5,r6,lr}\nadr.w r4,ui\nadr.w r0,imports\nmov r1,r4\n'+rt('rt_ui_active')+'cmp r0,#0\nbne poll_active\nldr r0,[r4,#0xc]\ncmp r0,#0\nbeq poll_done\nbl close_panel\nb poll_done\npoll_active:\nldr r5,[r4,#8]\nmovs r0,#0\nstr r0,[r4,#8]\ncmp r5,#0\nbeq poll_done\nbl close_panel\ncmp r5,#3\nbeq poll_done\ncmp r5,#2\nbeq poll_settings\nbl show_main\nb poll_done\npoll_settings:\nbl show_settings\npoll_done:\npop {r4,r5,r6,pc}\n'+a[end:]
# Register the timer callback on the existing delegate class.
register=adr('r0','poll:')+call('_sel_registerName')+'mov r1,r0\nmov r0,r5\nadr.w r2,poll_ui\norr r2,r2,#1\n'+adr('r3','v@:@')+call('_class_addMethod')
needle='mov r0,r5\n'+call('_objc_registerClassPair')
# The game's recognizers must not make the CLEO pan fail.
register+=adr('r0','gestureRecognizer:shouldRecognizeSimultaneouslyWithGestureRecognizer:')+call('_sel_registerName')+'mov r1,r0\nmov r0,r5\nadr.w r2,gesture_simultaneous\norr r2,r2,#1\n'+adr('r3','c@:@@')+call('_class_addMethod')
a+='gesture_simultaneous:\nmovs r0,#1\nbx lr\n'
a=a.replace(needle,register+needle,1)
a=a.replace(cls('UISwipeGestureRecognizer'),cls('UIPanGestureRecognizer'),1)
a=a.replace('movs r2,#4\n'+msg('setDirection:'),'str r5,[r4,#0x30]\nmovs r2,#1\n'+msg('setMinimumNumberOfTouches:')+'mov r0,r5\nmovs r2,#1\n'+msg('setMaximumNumberOfTouches:'),1)
needle='mov r0,r7\nmov r2,r5\n'+msg('addGestureRecognizer:')
assert needle in a
pan_options='mov r0,r5\nldr r2,[r4,#4]\n'+msg('setDelegate:')
for selector in ['setDelaysTouchesBegan:','setDelaysTouchesEnded:']:
 pan_options+='mov r0,r5\nmovs r2,#0\n'+msg(selector)
a=a.replace(needle,pan_options+needle,1)
# A repeating main-run-loop timer services USB requests without touching OpenGL.
lo,hi=struct.unpack('<II',struct.pack('<d',.05))
timer='sub sp,#16\nldr r0,[r4,#4]\nstr r0,[sp]\n'+adr('r0','poll:')+call('_sel_registerName')+'str r0,[sp,#4]\nmovs r0,#0\nstr r0,[sp,#8]\nmovs r0,#1\nstr r0,[sp,#12]\n'+cls('NSTimer')+imm('r2',lo)+imm('r3',hi)+msg('scheduledTimerWithTimeInterval:target:selector:userInfo:repeats:')+'str r0,[r4,#0x34]\nadd sp,#16\n'
a=a.replace('bl config_read\nsetup_done:', 'bl config_read\n'+timer+'setup_done:',1)
a=a.replace('show_callback:\nb show_main\n','show_callback:\npush {r4,lr}\nmov r4,r2\nadr.w r0,imports\nadr.w r1,ui\nmov r2,r4\n'+rt('rt_gesture')+'cmp r0,#0\nbeq swipe_done\nbl show_main\nswipe_done:\npop {r4,pc}\n',1)

# Put the overlay beside the GL view; GL layout deletes its framebuffer.
needle='ldr r0,[r4,#0x1c]\nmov r2,r5\n'+msg('addSubview:')
assert needle in a
a=a.replace(needle,'adr.w r0,imports\nmov r1,r4\nmov r2,r5\n'+rt('rt_attach_panel'),1)
needle='str r0,[r4,#0xc]\npop {r4,pc}'
assert needle in a
a=a.replace(needle,'str r0,[r4,#0xc]\nadr.w r0,imports\nmov r1,r4\n'+rt('rt_detach_panel')+'pop {r4,pc}',1)
for begin,end in [('show_main:','root_done:'),('show_script:','pressed:')]:
 start=a.index(begin)
 # Both root and details need eight bytes for by-value CGRect arguments.
 if begin=='show_main:':
  finish=a.index('pop {r4,r5,r6,r7,pc}',a.index(end,start))+len('pop {r4,r5,r6,r7,pc}')
 else:
  finish=a.index('pop {r4,r5,r6,r7,pc}',start)+len('pop {r4,r5,r6,r7,pc}')
 section=a[start:finish].replace('sub sp,#4\n','sub sp,#12\n').replace('add sp,#4\n','add sp,#12\n')
 a=a[:start]+section+a[finish:]

# Resolve imported FXT keys through the game's UTF-16 text lookup.
symbols['text_original']=DATA+0x204
a=a.replace(hook(0x11d114,'hook','original'),hook(0x11d114,'hook','original')+hook(0x36a890,'text_hook','text_original'),1)
a+='text_hook:\npush {r4,r5,r6,lr}\nmov r4,r0\nmov r5,r1\n'+ctx()+'mov r1,r5\n'+rt('rt_fxt_lookup')+'cmp r0,#0\nbne text_found\nmov r0,r4\nmov r1,r5\npop {r4,r5,r6,lr}\nadr.w r12,text_original\nldr r12,[r12]\nbx r12\ntext_found:\npop {r4,r5,r6,pc}\n'

# Display regular buttons for the Android spawner's touch commands.
a=a.replace('poll_active:\n','poll_active:\n'+ctx()+'adr.w r1,ui\n'+rt('rt_controls_poll'),1)
needle='mov r4,r0\n bl close_panel'
assert needle in a
a=a.replace(needle,'mov r4,r0\n movw r1,#901\n cmp r4,r1\n blo regular_menu_press\n movw r1,#906\n cmp r4,r1\n bhi regular_menu_press\n'+ctx()+'mov r1,r4\n'+rt('rt_control_click')+'b press_done\nregular_menu_press:\n bl close_panel',1)

# Localize overlay labels and persist the RU/EN selection independently of FPS.
a=a.replace('nsstring:\npush {r4,lr}\nmov r4,r0\n','nsstring:\npush {r4,lr}\nmov r1,r0\nadr.w r0,ui\n'+rt('rt_localize')+'mov r4,r0\n',1)
a=a.replace('bl config_read\n','bl config_read\nadr.w r0,imports\nadr.w r1,ui\n'+rt('rt_language_load'),1)
a=a.replace('settings_buttons:\n','settings_buttons:\n'+button('Language / Язык: RU / EN',23,270),1)
a=a.replace('cmp r4,#22\n','cmp r4,#23\nbeq press_language\ncmp r4,#22\n',1)
a+='press_language:\nadr.w r0,imports\nadr.w r1,ui\n'+rt('rt_language_toggle')+'bl show_settings\nb press_done\n'

# Extend the tested Mach-O writer with a separate executable runtime mapping.
tail=source[source.index('# Relocate all address materialization'):]
tail=tail.replace('ro=0xa000','ro=0x20000')
tail=tail.replace("segment('__LINKEDIT',BASE+0xa000,0x1000,0xa000,0x1000,1,1,[])","segment('__RUNTIME',BASE+0x10000,0x10000,0x10000,0x10000,7,5,[]),segment('__LINKEDIT',BASE+0x20000,0x1000,0x20000,0x1000,1,1,[])")
tail=tail.replace('out=bytearray(0xb000)','out=bytearray(0x21000)')
tail=tail.replace("Path('src/CLEOiOS6.dylib').write_bytes(out)","\nfor off,chunk in chunks:out[off:off+len(chunk)]=chunk\nPath('src/CLEOiOS6.dylib').write_bytes(out)")
exec(tail)
