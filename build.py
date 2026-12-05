"""Run from the repository root. LLVM clang/ld.lld must be on PATH."""
from pathlib import Path
import subprocess,sys,shutil
root=Path(__file__).resolve().parent
import os
os.chdir(root)
def run(*args):subprocess.run(args,check=True)
clang=shutil.which('clang');linker=shutil.which('ld.lld')
if not clang or not linker:raise SystemExit('Install LLVM 17 (clang and ld.lld) and add it to PATH.')
run(clang,'-target','armv7-none-eabi','-mcpu=cortex-a9','-mthumb','-mfloat-abi=softfp','-mfpu=neon','-ffixed-r9','-ffreestanding','-fno-builtin','-fno-stack-protector','-fvisibility=hidden','-fPIC','-fno-vectorize','-fno-slp-vectorize','-Oz','-c','src/compiler/runtime.c','-o','src/compiler/runtime.o')
run(linker,'-shared','-Bsymbolic','--no-undefined','-Ttext=0x10010000','--section-start=.rodata=0x10018000','src/compiler/runtime.o','-o','src/compiler/runtime.elf')
run(sys.executable,'src/build_script_loader.py')
shutil.copy2('src/CLEOiOS6.dylib','tweak/CLEOiOS6.dylib')
print('Built tweak/CLEOiOS6.dylib')
