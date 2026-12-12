"""Optional Windows AFC2 startup repair for the supported ARMv7 GTA SA build.
Close GTA first. Backs up the original executable locally before changing it.
Python 3 and Apple Mobile Device Support required. No developer image needed.
"""
from pathlib import Path
import struct,hashlib,argparse
LIBRARY=b'/Library/MobileSubstrate/DynamicLibraries/CLEOiOS6.dylib'

def patch_macho(raw):
    if len(raw)<28 or struct.unpack_from('<I',raw)[0]!=0xfeedface:
        raise ValueError('Expected a thin 32-bit Mach-O executable')
    cpu,subtype,kind,ncmds,sizeofcmds=struct.unpack_from('<5I',raw,4)
    if cpu!=12 or (subtype&0xffffff)!=9 or kind!=2:
        raise ValueError('Expected the supported ARMv7 GTA SA executable')
    for address,expected in [(0x4060c8,'f0b503af2de9000d'),(0x11d114,'f0b503af2de9000d'),(0x36a890,'f0b503af89b00546')]:
        if raw[address-0x4000:address-0x4000+8]!=bytes.fromhex(expected):
            raise ValueError('Unsupported GTA executable layout')
    end=28+sizeofcmds
    if not 0<ncmds<512 or end>len(raw): raise ValueError('Invalid load commands')
    pos=28;first=len(raw);existing=None;text_base=None
    for _ in range(ncmds):
        if pos+8>end: raise ValueError('Truncated load command')
        cmd,size=struct.unpack_from('<II',raw,pos)
        if size<8 or size%4 or pos+size>end: raise ValueError('Invalid load command size')
        if cmd in (12,0x80000018):
            if size<24: raise ValueError('Truncated dylib command')
            nameoff=struct.unpack_from('<I',raw,pos+8)[0]
            if 24<=nameoff<size and raw[pos+nameoff:pos+size].split(b'\0')[0]==LIBRARY: existing=pos
        if cmd==1:
            if size<56: raise ValueError('Truncated segment')
            if raw[pos+8:pos+24].split(b'\0')[0]==b'__TEXT':text_base=struct.unpack_from('<I',raw,pos+24)[0]
            count=struct.unpack_from('<I',raw,pos+48)[0]
            if 56+count*68>size:raise ValueError('Invalid sections')
            for i in range(count):
                secsize,secoff=struct.unpack_from('<II',raw,pos+56+i*68+36)
                if secoff and secsize:first=min(first,secoff)
        pos+=size
    if pos!=end or text_base!=0x4000:raise ValueError('Unsupported load command layout')
    out=bytearray(raw)
    if existing is not None:
        struct.pack_into('<I',out,existing,0x80000018)
        struct.pack_into('<II',out,existing+16,0,0)
        return bytes(out)
    size=(24+len(LIBRARY)+1+3)&~3
    if end+size>first or any(raw[end:end+size]):raise ValueError('No free header padding')
    command=(struct.pack('<6I',0x80000018,size,24,0,0,0)+LIBRARY+b'\0').ljust(size,b'\0')
    out[end:end+size]=command;struct.pack_into('<II',out,16,ncmds+1,sizeofcmds+size)
    return bytes(out)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--backup-dir',type=Path,default=Path('cleo-startup-backups'))
    args=parser.parse_args()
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
    op=fn('AFCFileRefOpen',[P,S,c.c_uint64,P]);rd=fn('AFCFileRefRead',[P,c.c_uint64,P,P]);wr=fn('AFCFileRefWrite',[P,c.c_uint64,P,c.c_uint32]);cl=fn('AFCFileRefClose',[P,c.c_uint64])
    def read(path):
        h=c.c_uint64();check('open',op(conn,path.encode(),1,c.byref(h)));data=bytearray();buf=c.create_string_buffer(65536)
        try:
            while True:
                n=c.c_uint32(len(buf));check('read',rd(conn,h,buf,c.byref(n)))
                if not n.value:return bytes(data)
                data.extend(buf.raw[:n.value])
        finally:check('close',cl(conn,h))
    def put(path,data):
        h=c.c_uint64();check('open existing file',op(conn,path.encode(),2,c.byref(h)))
        try:check('write',wr(conn,h,c.create_string_buffer(data),len(data)))
        finally:check('close',cl(conn,h))
        if read(path)!=data:raise RuntimeError('Read-back verification failed')
    paths=[]
    for name in ls('/var/mobile/Applications'):
        folder='/var/mobile/Applications/'+name
        try:
            if 'gta3sa.app' in ls(folder):paths.append(folder+'/gta3sa.app/gta3sa')
        except RuntimeError:pass
    if len(paths)!=1:raise RuntimeError('Expected exactly one installed GTA SA')
    read(LIBRARY.decode()) # Refuse to patch before the tweak has been installed.
    game=paths[0];original=read(game);patched=patch_macho(original)
    if original==patched:
        print('CLEO startup dependency is already correct.');return
    args.backup_dir.mkdir(parents=True,exist_ok=True)
    backup=args.backup_dir/('gta3sa-'+hashlib.sha256(original).hexdigest()+'.backup')
    if backup.exists():
        if backup.read_bytes()!=original:raise RuntimeError('Backup mismatch')
    else:
        with backup.open('xb') as f:f.write(original)
    try:put(game,patched)
    except BaseException:
        put(game,original);raise
    print('CLEO startup fixed. Backup:',backup.resolve())
    print('Open GTA from its icon. To undo, close GTA and copy the backup over',game)

if __name__=='__main__':main()
