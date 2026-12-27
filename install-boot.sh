#!/usr/bin/env bash
# Opt-in Lucent boot splash & login screen emblem for Omarchy 4.6.x.
#
# Omarchy 4.6 draws the boot (drive-unlock) splash and the greetd login screen
# with one Quickshell window (default/splash/ui/Splash.qml). Its emblem is
# default/splash/ui/Logo.qml, which the desktop startup cover loads too.
# This script swaps that one file for Lucent's frosted-glass orb, after backing
# up the original, then rebuilds the boot images with Omarchy's own
# omarchy-update-boot-splash (which calls omarchy-boot-rebuild, or mkinitcpio -P
# where Omarchy manages no boot loader).
#
# Colors need no change here: the splash and login screen take
# splash_background / splash_foreground / splash_accent / splash_error from the
# active theme's colors.toml through omarchy-theme-set-splash.
#
# Usage:
#   ./install-boot.sh            install the Lucent emblem (asks for sudo)
#   ./install-boot.sh --restore  put the original emblem back
#   ./install-boot.sh --status   show what is installed
#
# Environment for testing: LUCENT_SPLASH_UI_DIR, LUCENT_BOOT_BACKUP_DIR,
# LUCENT_BOOT_NO_REBUILD=1, LUCENT_SUDO="".
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
OMARCHY_ROOT="${OMARCHY_PATH:-/usr/share/omarchy}"
UI_DIR="${LUCENT_SPLASH_UI_DIR:-$OMARCHY_ROOT/default/splash/ui}"
TARGET="$UI_DIR/Logo.qml"
SOURCE="$HERE/boot/splash/Logo.qml"
MARK="Lucent boot splash / login emblem"

if [[ -n "${LUCENT_BOOT_BACKUP_DIR:-}" ]]; then
  BACKUP_DIR="$LUCENT_BOOT_BACKUP_DIR"
elif [[ -n "${SUDO_USER:-}" && "$SUDO_USER" != "root" ]]; then
  BACKUP_DIR="$(getent passwd "$SUDO_USER" | cut -d: -f6)/.local/state/lucent/boot-backup"
else
  BACKUP_DIR="${XDG_STATE_HOME:-$HOME/.local/state}/lucent/boot-backup"
fi
BACKUP="$BACKUP_DIR/Logo.qml.orig"

if [[ -n "${LUCENT_SUDO+x}" ]]; then
  SUDO="$LUCENT_SUDO"
elif [[ $EUID -eq 0 ]]; then
  SUDO=""
else
  SUDO="sudo"
fi

is_lucent() { [[ -f $TARGET ]] && grep -q "$MARK" "$TARGET"; }

rebuild() {
  if [[ "${LUCENT_BOOT_NO_REBUILD:-0}" == "1" ]]; then
    echo "    [skip] boot image rebuild (LUCENT_BOOT_NO_REBUILD=1)"
    return 0
  fi
  if command -v omarchy-update-boot-splash >/dev/null 2>&1; then
    echo "==> Rebuilding boot images (omarchy-update-boot-splash)..."
    $SUDO omarchy-update-boot-splash
  else
    echo "    [note] omarchy-update-boot-splash not found; the login screen changes now,"
    echo "           the boot splash changes after the next boot image rebuild."
  fi
}

status() {
  if [[ ! -f $TARGET ]]; then
    echo "Splash emblem: not found at $TARGET (this Omarchy build has no Quickshell splash)"
  elif is_lucent; then
    echo "Splash emblem: Lucent ($TARGET)"
  else
    echo "Splash emblem: Omarchy default ($TARGET)"
  fi
  if [[ -f $BACKUP ]]; then echo "Backup: $BACKUP"; else echo "Backup: none"; fi
  if [[ -f /var/lib/omarchy/login/colors ]]; then
    echo "Splash colors (/var/lib/omarchy/login/colors):"
    sed 's/^/    /' /var/lib/omarchy/login/colors
  fi
}

install_lucent() {
  [[ -f $SOURCE ]] || { echo "Missing $SOURCE" >&2; exit 1; }
  if [[ ! -f $TARGET ]]; then
    echo "No $TARGET on this system. Omarchy 4.6's Quickshell splash is not installed here; nothing changed." >&2
    exit 1
  fi
  mkdir -p "$BACKUP_DIR"
  if is_lucent; then
    echo "    Lucent emblem already installed; refreshing it."
  elif [[ ! -f $BACKUP ]]; then
    cp -p "$TARGET" "$BACKUP"
    echo "    Backed up original emblem -> $BACKUP"
  fi
  $SUDO install -m 644 "$SOURCE" "$TARGET"
  echo "    Installed Lucent emblem -> $TARGET"
  rebuild
  echo
  echo "Lucent boot & login emblem installed. It shows from the next boot / login screen."
  echo "Revert with: ./install-boot.sh --restore"
}

restore() {
  if [[ ! -f $BACKUP ]]; then
    if is_lucent; then
      echo "No backup found at $BACKUP, and the Lucent emblem is installed." >&2
      echo "Reinstall the omarchy package to restore its original Logo.qml." >&2
      exit 1
    fi
    echo "Nothing to restore: the original emblem is in place."
    return 0
  fi
  $SUDO install -m 644 "$BACKUP" "$TARGET"
  echo "    Restored original emblem -> $TARGET"
  rebuild
  echo "Original boot & login emblem restored."
}

case "${1:-}" in
  "") install_lucent ;;
  --restore) restore ;;
  --status) status ;;
  -h|--help) sed -n '2,20p' "$0" | sed 's/^# \{0,1\}//' ;;
  *) echo "Unknown option '$1'. Use --restore, --status or --help." >&2; exit 1 ;;
esac
