#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
command -v lb >/dev/null || { echo 'Instale live-build: sudo apt-get install live-build'; exit 1; }
mkdir -p work
cd work
sudo lb clean --purge 2>/dev/null || true
sudo lb config --mode debian --distribution bookworm --architectures amd64 --binary-images iso-hybrid --archive-areas "main contrib non-free-firmware" --bootloaders "syslinux,grub-efi" --debian-installer none --apt-recommends false --bootappend-live "boot=live components locales=pt_BR.UTF-8 keyboard-layouts=br" --iso-volume "PIRIQUITO_LITE"
sudo cp -a ../config/. config/
sudo lb build
sudo cp live-image-amd64.hybrid.iso ../Piriquito-OS-Lite.iso
sudo chown "$(id -u):$(id -g)" ../Piriquito-OS-Lite.iso
echo "ISO criada em lite/Piriquito-OS-Lite.iso"
