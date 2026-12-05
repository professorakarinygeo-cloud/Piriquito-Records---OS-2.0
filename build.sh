#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p work
cd work
lb config --mode debian --distribution bookworm --architectures amd64 --binary-images iso-hybrid --archive-areas "main contrib non-free-firmware" --bootloaders "syslinux,grub-efi" --debian-installer none --apt-recommends true --bootappend-live "boot=live components locales=pt_BR.UTF-8 keyboard-layouts=br" --iso-volume "PIRIQUITO_OS_2"
cp -a ../config/. config/
lb build
cp live-image-amd64.hybrid.iso ../Piriquito-Records-OS-2.0.iso
