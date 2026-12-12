"""Build iOS 6 DEBs using only the Python standard library. Run from repo root."""
from pathlib import Path
import gzip,hashlib,io,tarfile

ROOT=Path(__file__).resolve().parent
EPOCH=1796428800
PACKAGE='com.sewerdev.cleoios6'

def tar_gz(items):
    out=io.BytesIO()
    with tarfile.open(fileobj=out,mode='w',format=tarfile.USTAR_FORMAT) as tar:
        for path,data,mode,uid,gid in sorted(items):
            info=tarfile.TarInfo('./'+path);info.mtime=EPOCH;info.mode=mode
            info.uid=uid;info.gid=gid;info.uname='mobile' if uid==501 else 'root';info.gname='mobile' if gid==501 else 'wheel'
            if data is None:info.type=tarfile.DIRTYPE
            else:info.size=len(data)
            tar.addfile(info,None if data is None else io.BytesIO(data))
    return gzip.compress(out.getvalue(),compresslevel=9,mtime=0)

def ar(members):
    result=bytearray(b'!<arch>\n')
    for name,data in members:
        fields=[(name+'/',16),(str(EPOCH),12),('0',6),('0',6),('100644',8),(str(len(data)),10)]
        header=''.join(v.ljust(n) for v,n in fields).encode('ascii')+b'`\n'
        assert len(header)==60
        result+=header+data
        if len(data)%2:result+=b'\n'
    return result

def build(with_scripts):
    payload=[]
    for folder in ['Library','Library/MobileSubstrate','Library/MobileSubstrate/DynamicLibraries']:
        payload.append((folder,None,0o755,0,0))
    for name in ['CLEOiOS6.dylib','CLEOiOS6.plist']:
        payload.append(('Library/MobileSubstrate/DynamicLibraries/'+name,(ROOT/'tweak'/name).read_bytes(),0o644,0,0))
    if with_scripts:
        payload.append(('var/mobile/Documents/CS',None,0o755,501,501))
        for f in sorted((ROOT/'scripts').iterdir()):
            if f.suffix.lower() in ('.csi','.csa','.fxt'):
                payload.append(('var/mobile/Documents/CS/'+f.name,f.read_bytes(),0o644,501,501))
    description='CLEO overlay and compatibility layer for GTA SA 1.06 on iOS 6.'
    if with_scripts:description+=' Includes the bundled mobile scripts.'
    size=sum(len(data) for _,data,*_ in payload if data is not None)
    control=(f'Package: {PACKAGE}\nName: CLEO iOS 6'+(' + Scripts' if with_scripts else '')+f'\nVersion: 1.1\nArchitecture: iphoneos-arm\nMaintainer: Sewerdev <sewerdev@users.noreply.github.com>\nAuthor: Sewerdev\nSection: Tweaks\nPriority: optional\nDepends: mobilesubstrate, firmware (>= 6.0), firmware (<< 7.0)\nInstalled-Size: {(size+1023)//1024}\nHomepage: https://github.com/sewerdev/CLEO-iOS6\nDescription: {description}\n Russian and English overlay, swipe activation and FPS setting.\n Requires the ARMv7 GTA SA 1.06 executable.\n').encode()
    md5=''.join(hashlib.md5(data).hexdigest()+'  '+name+'\n' for name,data,*_ in payload if data is not None).encode()
    metadata=[('control',control,0o644,0,0),('md5sums',md5,0o644,0,0)]
    if with_scripts:
        # Preserve user edits when upgrading/removing the package. Purge removes conffiles.
        configs=''.join('/'+name+'\n' for name,data,*_ in payload if name.startswith('var/') and data is not None).encode()
        metadata.append(('conffiles',configs,0o644,0,0))
    output=ROOT/'packages'/('CLEO-iOS6-1.1-with-scripts.deb' if with_scripts else 'CLEO-iOS6-1.1-core.deb')
    output.parent.mkdir(exist_ok=True)
    output.write_bytes(ar([('debian-binary',b'2.0\n'),('control.tar.gz',tar_gz(metadata)),('data.tar.gz',tar_gz(payload))]))
    print(output.name,output.stat().st_size,'bytes')
    return output

if __name__=='__main__':
    build(False);build(True)
