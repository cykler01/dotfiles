#!/bin/bash
# Fedora version of pacman.sh. Same apps, Fedora's names for them.
#
# Hyprland and its portal aren't in Fedora's repos, so they come from the
# sdegler/hyprland COPR. Apps that are AUR-only on Arch (zen, brave, vesktop,
# obsidian, heroic, vscode...) come from Flathub instead.

# Update system first
sudo dnf upgrade -y

# dnf5 has copr built in, dnf4 needs the plugin; this name works on both
sudo dnf install -y 'dnf-command(copr)'
sudo dnf copr enable -y sdegler/hyprland

# --skip-unavailable: one renamed package shouldn't stop the rest installing.
# /usr/bin/mpris-proxy is the file the Hyprland config runs; dnf installs
# whichever package provides it. That only works for /usr/bin paths (dnf5
# doesn't load the full file lists), so the libexec helpers go by name.
# No polkit-gnome: Fedora retired it, and the caelestia shell has its own
# polkit prompt, which another agent would only take over from.
sudo dnf install -y --skip-unavailable \
  hyprland xdg-desktop-portal-hyprland kitty fish neovim git ufw \
  tesseract-langpack-eng \
  vlc obs-studio \
  btop tree nodejs-npm fuse fuse-libs \
  vim-enhanced openssh nautilus \
  gnome-calendar gnome-keyring gnome-text-editor \
  firefox foot ffmpeg-free kdenlive \
  fastfetch python3 flatpak \
  wl-clipboard cliphist trash-cli gammastep \
  geoclue2-demos \
  /usr/bin/mpris-proxy

# Not in Fedora's repos at all
flatpak remote-add --if-not-exists flathub https://dl.flathub.org/repo/flathub.flatpakrepo
flatpak install -y flathub \
  app.zen_browser.zen \
  com.brave.Browser \
  dev.vencord.Vesktop \
  org.telegram.desktop \
  com.valvesoftware.Steam \
  md.obsidian.Obsidian \
  com.heroicgameslauncher.hgl \
  com.visualstudio.code

# The JetBrains Mono Nerd Font isn't packaged either
font_dir="$HOME/.local/share/fonts/JetBrainsMonoNerd"
if [ ! -d "$font_dir" ]; then
  tmp=$(mktemp -d)
  curl -fsSL -o "$tmp/font.tar.xz" \
    https://github.com/ryanoasis/nerd-fonts/releases/latest/download/JetBrainsMono.tar.xz &&
    mkdir -p "$font_dir" &&
    tar -xJf "$tmp/font.tar.xz" -C "$font_dir" &&
    fc-cache -f "$font_dir" >/dev/null
  rm -rf "$tmp"
fi
