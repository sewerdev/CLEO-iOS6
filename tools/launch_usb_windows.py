"""Windows USB launcher for an installed CLEO tweak. Requires Apple Mobile Device Support, AFC2 and an already mounted developer image. Close GTA before running."""
import socket,struct
import ctypes as c, os, time, sys
d=r'C:\Program Files\Common Files\Apple\Mobile Device Support'
os.add_dll_directory(d)
m=c.CDLL(d+'\\MobileDevice.dll')
cf=c.CDLL(d+'\\CoreFoundation.dll')
P=c.c_void_p
I=c.c_int
S=c.c_char_p
def bind(lib,name,args,result=I):
    f=getattr(lib,name)
    f.argtypes=args
    f.restype=result
    return f
def fn(name,args,result=I): return bind(m,name,args,result)
def check(name,code):
    if code: raise RuntimeError(f'{name}: 0x{code & 0xffffffff:08x}')
devices=[]
CB=c.CFUNCTYPE(None,P,P)
@CB
def found(info,ctx):
    dev=P.from_address(info).value
    event=I.from_address(info+c.sizeof(P)).value
    if event==1: devices.append(dev)
sub=P()
check('subscribe',fn('AMDeviceNotificationSubscribe',[CB,I,I,P,P])(found,0,0,None,c.byref(sub)))
run=bind(cf,'CFRunLoopRunInMode',[P,c.c_double,c.c_ubyte])
mode=P.in_dll(cf,'kCFRunLoopDefaultMode')
for _ in range(10):
    if devices: break
    run(mode,0.5,1)
if len(devices)!=1: raise RuntimeError(f'devices: {len(devices)}')
dev=devices[0]
for step in ('AMDeviceConnect','AMDeviceValidatePairing','AMDeviceStartSession'):
    check(step,fn(step,[P])(dev))
st=bind(cf,'CFStringCreateWithCString',[P,S,c.c_uint],P)
service=P()
check('start AFC2',fn('AMDeviceStartService',[P,P,P,P])(dev,st(None,b'com.apple.afc2',0x08000100),c.byref(service),None))
conn=P()
check('open AFC',fn('AFCConnectionOpen',[P,I,P])(service,0,c.byref(conn)))
def ls(path):
    directory=P()
    check(path,fn('AFCDirectoryOpen',[P,S,P])(conn,path.encode(),c.byref(directory)))
    values=[]
    while True:
        item=S()
        check('read dir',fn('AFCDirectoryRead',[P,P,P])(conn,directory,c.byref(item)))
        if not item.value: break
        name=item.value.decode(errors='replace')
        if name not in ('.','..'): values.append(name)
    fn('AFCDirectoryClose',[P,P])(conn,directory)
    return values

paths=[]
for name in ls('/var/mobile/Applications'):
    folder='/var/mobile/Applications/'+name
    try:
        if 'gta3sa.app' in ls(folder): paths.append(folder+'/gta3sa.app/gta3sa')
    except RuntimeError: pass
if len(paths)!=1: raise RuntimeError('Expected exactly one installed GTA SA')
service=P()
check('debugserver (mount the iOS developer image first)',fn('AMDeviceStartService',[P,P,P,P])(dev,st(None,b'com.apple.debugserver',0x08000100),c.byref(service),None))
def recv(sock,n):
    data=b''
    while len(data)<n:
        part=sock.recv(n-len(data))
        if not part: raise EOFError('Debugserver disconnected')
        data+=part
    return data
def packet(sock,msg):
    data=msg.encode();sock.sendall(b'$'+data+b'#'+f'{sum(data)&255:02x}'.encode())
    while recv(sock,1)!=b'$': pass
    data=b''
    while (ch:=recv(sock,1))!=b'#': data+=ch
    if int(recv(sock,2),16)!=sum(data)&255: raise RuntimeError('Invalid RSP checksum')
    sock.sendall(b'+');return data.decode(errors='replace')
with socket.socket(fileno=service.value) as sock:
    sock.settimeout(20)
    packet(sock,'qSupported')
    reply=packet(sock,'QEnvironment:DYLD_INSERT_LIBRARIES=/Library/MobileSubstrate/DynamicLibraries/CLEOiOS6.dylib')
    if reply!='OK': raise RuntimeError('CLEO environment: '+reply)
    executable=paths[0].encode().hex()
    reply=packet(sock,f'A{len(executable)},0,{executable}')
    if reply!='OK': raise RuntimeError('Launch failed; close GTA first: '+reply)
    try:
        reply=packet(sock,'qLaunchSuccess')
        if reply!='OK': raise RuntimeError('Launch failed: '+reply)
    finally: packet(sock,'D')
print('GTA launched with CLEO enabled.')
