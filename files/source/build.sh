#!/bin/sh
# Build kbdarmac.dll for all Windows architectures with clang + lld-link (no Windows needed).
set -e
cd "$(dirname "$0")"
llvm-rc -no-preprocess -fo kbdarmac.res kbdarmac.rc
for t in x64:x86_64:x64 arm64:aarch64:arm64 x86:i686:x86 wow64:i686:x86; do
  a=$(echo $t|cut -d: -f1); tr=$(echo $t|cut -d: -f2); m=$(echo $t|cut -d: -f3)
  ex=""; [ $a = wow64 ] && ex=-DWOW64BUILD
  mkdir -p $a
  clang --target=$tr-pc-windows-msvc -O2 -fno-stack-protector -ffreestanding -fms-extensions -Wall $ex -c kbdarmac.c -o $a/kbdarmac.obj
  lld-link /dll /noentry /nodefaultlib /subsystem:native,5.0 /machine:$m /release \
    /merge:.rdata=.data /merge:.text=.data /merge:.bss=.data /section:.data,RE \
    /def:kbdarmac.def /out:$a/kbdarmac.dll $a/kbdarmac.obj kbdarmac.res
  rm -f $a/kbdarmac.obj $a/kbdarmac.lib $a/kbdarmac.exp
done
rm -f kbdarmac.res
