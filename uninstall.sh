#!/usr/bin/env bash
# Uninstall the Lucent suite for Omarchy 4.6+.
# Usage: ./uninstall.sh [--reset-defaults] [--restore-boot]
# Also removes the auto appearance timer, the Familiar Shortcuts block, the Lucent
# fontconfig file, the GTK polish block, the opt-in touchpad gestures, the window tools and,
# with --restore-boot, the Lucent boot splash & login emblem.
set -euo pipefail

RESET_DEFAULTS=0
RESTORE_BOOT=0
for arg in "$@"; do
  case "$arg" in
    --reset-defaults) RESET_DEFAULTS=1 ;;
    --restore-boot) RESTORE_BOOT=1 ;;
    *) echo "Unknown option '$arg'. Usage: ./uninstall.sh [--reset-defaults] [--restore-boot]" >&2; exit 1 ;;
  esac
done
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CONFIG_HOME="${XDG_CONFIG_HOME:-$HOME/.config}"
SHARE_DEST="${XDG_DATA_HOME:-$HOME/.local/share}/lucent"
SYSTEMD_USER_DIR="$CONFIG_HOME/systemd/user"

# Auto appearance timer
if command -v systemctl >/dev/null 2>&1; then
  systemctl --user disable --now lucent-auto-theme.timer >/dev/null 2>&1 || true
fi
rm -f "$SYSTEMD_USER_DIR/lucent-auto-theme.timer" "$SYSTEMD_USER_DIR/lucent-auto-theme.service"
if command -v systemctl >/dev/null 2>&1; then
  systemctl --user daemon-reload >/dev/null 2>&1 || true
fi
rm -f "$CONFIG_HOME/lucent/auto-theme.conf"
rmdir "$CONFIG_HOME/lucent" 2>/dev/null || true

# Familiar Shortcuts block in ~/.config/hypr/bindings.lua
BINDINGS="$CONFIG_HOME/hypr/bindings.lua"
if [[ -f $BINDINGS ]] && grep -q -- "-- BEGIN LUCENT FAMILIAR SHORTCUTS" "$BINDINGS"; then
  cp -p "$BINDINGS" "$BINDINGS.lucent-backup"
  sed -i '/^-- BEGIN LUCENT FAMILIAR SHORTCUTS$/,/^-- END LUCENT FAMILIAR SHORTCUTS$/d' "$BINDINGS"
  echo "Removed Familiar Shortcuts from $BINDINGS (backup: $BINDINGS.lucent-backup)"
fi
rm -f "$CONFIG_HOME/hypr/lucent-shortcuts.lua"

# Lucent Focus transparency: loader block in hyprland.lua, generated lucent-glass.lua,
# glass.json, and the managed blocks in ~/.config/omarchy/shell.toml and Lucent terminal themes.
GLASS_ENGINE="$SHARE_DEST/scripts/lucent-glass.py"
[[ -f $GLASS_ENGINE ]] || GLASS_ENGINE="$HERE/scripts/lucent-glass.py"
if [[ -f $GLASS_ENGINE ]] && command -v python3 >/dev/null 2>&1; then
  python3 "$GLASS_ENGINE" remove --no-reload >/dev/null 2>&1 || true
  echo "Removed Lucent transparency & blur settings"
fi
rm -f "$CONFIG_HOME/lucent/glass.json" "$CONFIG_HOME/hypr/lucent-glass.lua"
rmdir "$CONFIG_HOME/lucent" 2>/dev/null || true

# Typography: Lucent fontconfig file, the Files (folio) font rule and its font-set hook.
rm -f "$CONFIG_HOME/fontconfig/conf.d/99-lucent-fonts.conf"
FOLIO_FONT_HELPER="$HOME/.local/bin/lucent-apply-folio-font"
[[ -x $FOLIO_FONT_HELPER ]] || FOLIO_FONT_HELPER="$HERE/app/lucent-apply-folio-font"
if [[ -x $FOLIO_FONT_HELPER ]]; then
  "$FOLIO_FONT_HELPER" --remove >/dev/null 2>&1 || true
fi
rm -f "$CONFIG_HOME/omarchy/hooks/font-set.d/99-lucent-folio-font" "$HOME/.local/bin/lucent-apply-folio-font"
if command -v fc-cache >/dev/null 2>&1; then fc-cache -f >/dev/null 2>&1 || true; fi

# GTK polish: strip only the marked Lucent block, and remove the theme-set hook.
GTK_HELPER="$HOME/.local/bin/lucent-apply-gtk"
[[ -x $GTK_HELPER ]] || GTK_HELPER="$HERE/app/lucent-apply-gtk"
if [[ -x $GTK_HELPER ]]; then
  "$GTK_HELPER" remove >/dev/null 2>&1 || true
fi
rm -f "$CONFIG_HOME/omarchy/hooks/theme-set.d/lucent-gtk"

# Window tools: remove only the marked block in bindings.lua and stop the edge-snap helper.
WINDOW_TOOLS_HELPER="$HOME/.local/bin/lucent-window-tools"
[[ -x $WINDOW_TOOLS_HELPER ]] || WINDOW_TOOLS_HELPER="$HERE/app/lucent-window-tools"
if [[ -x $WINDOW_TOOLS_HELPER ]]; then
  "$WINDOW_TOOLS_HELPER" disable --no-reload >/dev/null 2>&1 || true
  "$WINDOW_TOOLS_HELPER" stop-daemon >/dev/null 2>&1 || true
fi
# Titlebar buttons: remove only the marked left-alignment block.
BINDINGS_BUTTONS="$CONFIG_HOME/hypr/bindings.lua"
if [[ -f $BINDINGS_BUTTONS ]] && grep -qF -- "-- LUCENT-TITLEBAR-BUTTONS-START" "$BINDINGS_BUTTONS"; then
  tmp="$(mktemp "${BINDINGS_BUTTONS}.lucent.XXXXXX")"
  awk '
    index($0, "-- LUCENT-TITLEBAR-BUTTONS-START") { skip = 1; next }
    index($0, "-- LUCENT-TITLEBAR-BUTTONS-END") { skip = 0; next }
    !skip { print }
  ' "$BINDINGS_BUTTONS" >"$tmp"
  cat "$tmp" >"$BINDINGS_BUTTONS"
  rm -f "$tmp"
fi
if [[ -f $BINDINGS_BUTTONS ]] && grep -qF -- "-- LUCENT-TITLEBAR-STYLE-START" "$BINDINGS_BUTTONS"; then
  tmp="$(mktemp "${BINDINGS_BUTTONS}.lucent.XXXXXX")"
  awk '
    index($0, "-- LUCENT-TITLEBAR-STYLE-START") { skip = 1; next }
    index($0, "-- LUCENT-TITLEBAR-STYLE-END") { skip = 0; next }
    !skip { print }
  ' "$BINDINGS_BUTTONS" >"$tmp"
  cat "$tmp" >"$BINDINGS_BUTTONS"
  rm -f "$tmp"
fi
rm -f "$CONFIG_HOME/hypr/lucent-bindings.lua" "${XDG_RUNTIME_DIR:-/tmp}/lucent-edge-snap.pid"   "${XDG_RUNTIME_DIR:-/tmp}/lucent-edge-snap-geom.json" /tmp/lucent-snap-state.json /tmp/lucent-desktop-state.json

# Opt-in touchpad gestures: remove only the marked block in input.lua.
GESTURES_HELPER="$HOME/.local/bin/lucent-gestures"
[[ -x $GESTURES_HELPER ]] || GESTURES_HELPER="$HERE/app/lucent-gestures"
if [[ -x $GESTURES_HELPER ]]; then
  "$GESTURES_HELPER" disable --no-reload >/dev/null 2>&1 || true
fi
rm -f "$CONFIG_HOME/hypr/lucent-input.lua"
if command -v hyprctl >/dev/null 2>&1 && [[ -n ${HYPRLAND_INSTANCE_SIGNATURE:-} ]]; then
  hyprctl reload >/dev/null 2>&1 || true
fi

# Boot splash & login emblem
if [[ "$RESTORE_BOOT" -eq 1 ]]; then
  if [[ -x $HERE/install-boot.sh ]]; then
    "$HERE/install-boot.sh" --restore || true
  elif [[ -x $SHARE_DEST/install-boot.sh ]]; then
    "$SHARE_DEST/install-boot.sh" --restore || true
  fi
fi

THEMES_DEST="${XDG_CONFIG_HOME:-$HOME/.config}/omarchy/themes"
ICONS_DEST="${XDG_CONFIG_HOME:-$HOME/.config}/omarchy/icons"
BIN_DEST="$HOME/.local/bin"
APPS_DEST="${XDG_DATA_HOME:-$HOME/.local/share}/applications"
ICON_APP_DEST="${XDG_DATA_HOME:-$HOME/.local/share}/icons/hicolor/scalable/apps"

rm -rf "${THEMES_DEST:?}/lucent-dark" "${THEMES_DEST:?}/lucent-light"
rm -rf "${ICONS_DEST:?}/lucent" "${ICONS_DEST:?}/lucent-glass"

# Lucent Folders GTK icon theme: remove it and hand GTK/Qt back to Adwaita if it was selected.
GTK_ICONS_DEST="${XDG_DATA_HOME:-$HOME/.local/share}/icons/lucent-folders"
rm -rf "${GTK_ICONS_DEST:?}"
if command -v gsettings >/dev/null 2>&1 && [[ -n ${DBUS_SESSION_BUS_ADDRESS:-} ]]; then
  if [[ $(gsettings get org.gnome.desktop.interface icon-theme 2>/dev/null) == "'lucent-folders'" ]]; then
    gsettings set org.gnome.desktop.interface icon-theme "Adwaita" >/dev/null 2>&1 || true
  fi
fi
if command -v python3 >/dev/null 2>&1; then
  python3 - "$CONFIG_HOME/qtengine/config.json" <<'PY' 2>/dev/null || true
import json, os, sys
path = sys.argv[1]
if os.path.isfile(path):
    real = os.path.realpath(path)
    with open(real, encoding="utf-8") as f:
        data = json.load(f)
    theme = data.get("theme")
    if isinstance(theme, dict) and theme.get("iconTheme") == "lucent-folders":
        theme["iconTheme"] = "Adwaita"
        with open(real, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
            f.write("\n")
PY
fi
rm -f "$BIN_DEST/lucent-settings" "$BIN_DEST/lucent-auto-theme" "$BIN_DEST/lucent-apply-gtk" "$BIN_DEST/lucent-gestures" \
  "$BIN_DEST/lucent-snap" "$BIN_DEST/lucent-edge-snap" "$BIN_DEST/lucent-cycle-app" "$BIN_DEST/lucent-show-desktop" \
  "$BIN_DEST/lucent-emoji" "$BIN_DEST/lucent-window-tools"
rm -rf "${SHARE_DEST:?}" "$APPS_DEST/lucent-settings.desktop" "$ICON_APP_DEST/lucent-settings.svg"

if command -v update-desktop-database >/dev/null 2>&1; then
  update-desktop-database "$APPS_DEST" >/dev/null 2>&1 || true
fi

if [[ "$RESET_DEFAULTS" -eq 1 ]]; then
  command -v omarchy-icons-set >/dev/null 2>&1 && omarchy-icons-set papercraft || true
  command -v omarchy-hyprland-workspace-layout-default >/dev/null 2>&1 && omarchy-hyprland-workspace-layout-default dwindle || true
  command -v omarchy-hyprland-window-transparency >/dev/null 2>&1 && omarchy-hyprland-window-transparency transparent || true
fi

echo "Lucent uninstalled cleanly."
