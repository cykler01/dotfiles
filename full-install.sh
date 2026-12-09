#!/usr/bin/env bash
set -euo pipefail

# Get the absolute path of the directory where full-install.sh lives
DOTFILES_ROOT="$(cd "$(dirname "$(realpath "$0")")" && pwd)"

echo "Starting system setup..."

# Packages: pacman on Arch, dnf on Fedora
if command -v pacman >/dev/null; then
  "$DOTFILES_ROOT/scripts/installation/pacman.sh"
elif command -v dnf >/dev/null; then
  "$DOTFILES_ROOT/scripts/installation/dnf.sh"
else
  echo "No pacman or dnf here, so skipping the package install." >&2
fi
"$DOTFILES_ROOT/scripts/installation/appimages.sh"
"$DOTFILES_ROOT/scripts/installation/lazyvim-install.sh"
"$DOTFILES_ROOT/scripts/installation/install-bash.sh"
"$DOTFILES_ROOT/scripts/installation/install-fetch.sh"
"$DOTFILES_ROOT/scripts/installation/install-config.sh"
"$DOTFILES_ROOT/scripts/installation/wallpapers.sh"

echo "Bootstrap complete!"
