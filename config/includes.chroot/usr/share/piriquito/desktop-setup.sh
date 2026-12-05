#!/bin/sh
sleep 5
desktop=$(xdg-user-dir DESKTOP)
mkdir -p "$desktop"
if [ ! -f "$HOME/.piriquito-desktop-ready" ]; then
for app in piriquito-records piriquito-youtube piriquito-hub piriquito-browser piriquito-studio piriquito-art piriquito-video piriquito-wallpapers; do
src="/usr/share/applications/$app.desktop"
if [ -f "$src" ]; then cp "$src" "$desktop/" && chmod +x "$desktop/$app.desktop"; fi
done
img=/usr/share/backgrounds/moscou.jpg
[ -f "$img" ] || img=/usr/share/backgrounds/piriquito.svg
if [ -f "$img" ]; then
xfconf-query -c xfce4-desktop -l | grep '/last-image$' | while IFS= read -r key; do xfconf-query -c xfce4-desktop -p "$key" -s "$img"; done
fi
touch "$HOME/.piriquito-desktop-ready"
fi
