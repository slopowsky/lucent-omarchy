#!/usr/bin/env bash
# Restore helper for Omarchy's boot, login and lock screens.
#
# Lucent no longer replaces any of Omarchy's system files for the boot
# drive-unlock screen, the greetd login screen, the startup cover or the lock
# screen. Those files live under /usr/share/omarchy, and an Omarchy update
# overwrites them, so Lucent only styles these screens through its theme files
# (splash_* colors in colors.toml and the [lock] section of shell.toml), which
# live in the user's theme folder and survive updates.
#
# Earlier Lucent versions could replace system files (Logo.qml, and in test
# builds Mark.qml, Splash.qml and lock/LockView.qml). This script puts the
# originals back from the backups those versions made, and removes the extra
# image files they copied next to them.
#
# Usage:
#   ./install-boot.sh            show what is installed (same as --status)
#   ./install-boot.sh --status   show what is installed
#   ./install-boot.sh --restore  put the original Omarchy files back (asks for sudo)
#
# Environment for testing: LUCENT_SPLASH_UI_DIR, LUCENT_LOCK_DIR,
# LUCENT_BOOT_BACKUP_DIR, LUCENT_BOOT_NO_REBUILD=1, LUCENT_SUDO="".
set -euo pipefail

OMARCHY_ROOT="${OMARCHY_PATH:-/usr/share/omarchy}"
UI_DIR="${LUCENT_SPLASH_UI_DIR:-$OMARCHY_ROOT/default/splash/ui}"
LOCK_DIR="${LUCENT_LOCK_DIR:-$OMARCHY_ROOT/shell/plugins/lock}"
MARK="Lucent boot splash / login emblem"
LOCK_MARK="Lucent lock screen."

if [[ -n "${SUDO_USER:-}" && "$SUDO_USER" != "root" ]]; then
  USER_HOME="$(getent passwd "$SUDO_USER" | cut -d: -f6)"
else
  USER_HOME="$HOME"
fi

if [[ -n "${LUCENT_BOOT_BACKUP_DIR:-}" ]]; then
  BACKUP_DIR="$LUCENT_BOOT_BACKUP_DIR"
else
  BACKUP_DIR="$USER_HOME/.local/state/lucent/boot-backup"
fi

if [[ -n "${LUCENT_SUDO+x}" ]]; then
  SUDO="$LUCENT_SUDO"
elif [[ $EUID -eq 0 ]]; then
  SUDO=""
else
  SUDO="sudo"
fi

# installed path | backup name | marker
FILES=(
  "$UI_DIR/Logo.qml|Logo.qml.orig|$MARK"
  "$UI_DIR/Mark.qml|Mark.qml.orig|$MARK"
  "$UI_DIR/Splash.qml|Splash.qml.orig|$MARK"
  "$LOCK_DIR/LockView.qml|LockView.qml.orig|$LOCK_MARK"
)
EXTRAS=(lucent-backdrop-light.jpg lucent-backdrop-dark.jpg lucent-emblem.png)

is_lucent_file() { [[ -f $1 ]] && grep -q "$2" "$1"; }

rebuild() {
  if [[ "${LUCENT_BOOT_NO_REBUILD:-0}" == "1" ]]; then
    echo "    [skip] boot image rebuild (LUCENT_BOOT_NO_REBUILD=1)"
    return 0
  fi
  if command -v omarchy-update-boot-splash >/dev/null 2>&1; then
    echo "==> Rebuilding boot images (omarchy-update-boot-splash)..."
    $SUDO omarchy-update-boot-splash
  fi
}

status() {
  local entry target label marker any=0
  for entry in "${FILES[@]}"; do
    IFS='|' read -r target label marker <<<"$entry"
    if [[ ! -f $target ]]; then
      echo "${label%.orig}: not present at $target"
    elif is_lucent_file "$target" "$marker"; then
      echo "${label%.orig}: replaced by an earlier Lucent version ($target)"
      any=1
    else
      echo "${label%.orig}: Omarchy default ($target)"
    fi
  done
  for b in "${EXTRAS[@]}"; do
    if [[ -f $UI_DIR/$b ]]; then echo "Extra file from an earlier Lucent version: $UI_DIR/$b"; any=1; fi
  done
  if [[ -d $BACKUP_DIR ]]; then echo "Backup: $BACKUP_DIR"; else echo "Backup: none"; fi
  if (( any )); then
    echo "Run ./install-boot.sh --restore to put the original Omarchy files back."
  fi
  echo "Lucent styles the boot, login and lock screens only through its theme files, which Omarchy updates do not overwrite."
}

restore() {
  local entry target label marker restored=0 missing=0
  for entry in "${FILES[@]}"; do
    IFS='|' read -r target label marker <<<"$entry"
    if [[ -f $target ]] && is_lucent_file "$target" "$marker"; then
      if [[ -f $BACKUP_DIR/$label ]]; then
        $SUDO install -m 644 "$BACKUP_DIR/$label" "$target"
        rm -f "$BACKUP_DIR/$label"
        echo "    Restored original ${target##*/}"
        restored=1
      else
        echo "    No backup for ${target##*/} at $BACKUP_DIR/$label; reinstall the omarchy package to restore it." >&2
        missing=1
      fi
    elif [[ -f $BACKUP_DIR/$label ]]; then
      # The file is already Omarchy's own (for example after an update); drop the stale backup.
      rm -f "$BACKUP_DIR/$label"
    fi
  done
  for b in "${EXTRAS[@]}"; do
    if [[ -f $UI_DIR/$b ]]; then
      $SUDO rm -f "$UI_DIR/$b"
      echo "    Removed $UI_DIR/$b"
      restored=1
    fi
  done
  if (( restored )); then
    rebuild
    echo "Original boot, login and lock screens restored."
  elif (( missing )); then
    exit 1
  else
    echo "Nothing to restore: Omarchy's original boot, login and lock screens are in place."
  fi
}

case "${1:-}" in
  ""|--status) status ;;
  --restore) restore ;;
  -h|--help) sed -n '2,22p' "$0" | sed 's/^# \{0,1\}//' ;;
  *)
    echo "Lucent no longer replaces Omarchy's boot, login or lock screen files, because Omarchy updates overwrite them." >&2
    echo "Unknown option '$1'. Use --restore, --status or --help." >&2
    exit 1
    ;;
esac
