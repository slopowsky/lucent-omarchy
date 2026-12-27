#!/usr/bin/env bash
# Install the complete Lucent suite for Omarchy 4.6+:
#   - Themes: lucent-dark & lucent-light
#   - Icon sets: lucent (colorful) & lucent-glass (theme-adaptive)
#   - Lucent Settings GUI app + launcher icon
#   - Floating windows mode enabled by default (pass --tiling to keep tiling)
#
#   - Shell surfaces synced as per-section overrides so new upstream keys survive
#   - Optional boot splash & login emblem (--with-boot, asks for sudo)
#
# Usage: ./install.sh [lucent-dark|lucent-light] [--tiling] [--icons lucent|lucent-glass] [--no-apply] [--with-boot]
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
THEME_CHOICE="lucent-dark"
ICON_CHOICE="lucent"
ENABLE_FLOATING=1
APPLY_SETTINGS=1
WITH_BOOT=0

while [[ $# -gt 0 ]]; do
  case "$1" in
    lucent-dark|dark) THEME_CHOICE="lucent-dark"; shift ;;
    lucent-light|light) THEME_CHOICE="lucent-light"; shift ;;
    --tiling) ENABLE_FLOATING=0; shift ;;
    --floating) ENABLE_FLOATING=1; shift ;;
    --icons)
      shift
      [[ $# -gt 0 ]] || { echo "Missing value for --icons (use lucent or lucent-glass)" >&2; exit 1; }
      case "$1" in
        lucent|lucent-glass) ICON_CHOICE="$1" ;;
        *) echo "Unknown icon set '$1'. Use lucent or lucent-glass." >&2; exit 1 ;;
      esac
      shift
      ;;
    --no-apply) APPLY_SETTINGS=0; shift ;;
    --with-boot) WITH_BOOT=1; shift ;;
    -h|--help)
      echo "Usage: ./install.sh [lucent-dark|lucent-light] [--tiling] [--icons lucent|lucent-glass] [--no-apply] [--with-boot]"
      exit 0
      ;;
    *)
      echo "Unknown option '$1'. Run ./install.sh --help for usage." >&2
      exit 1
      ;;
  esac
done

THEMES_DEST="${XDG_CONFIG_HOME:-$HOME/.config}/omarchy/themes"
ICONS_DEST="${XDG_CONFIG_HOME:-$HOME/.config}/omarchy/icons"
BIN_DEST="$HOME/.local/bin"
APPS_DEST="${XDG_DATA_HOME:-$HOME/.local/share}/applications"
ICON_APP_DEST="${XDG_DATA_HOME:-$HOME/.local/share}/icons/hicolor/scalable/apps"
TIMESTAMP="$(date +%Y%m%d-%H%M%S)"

mkdir -p "$THEMES_DEST" "$ICONS_DEST" "$BIN_DEST" "$APPS_DEST" "$ICON_APP_DEST"

echo "==> Installing Lucent themes..."
for theme in lucent-dark lucent-light; do
  rm -rf "${THEMES_DEST:?}/$theme"
  cp -r "$HERE/themes/$theme" "$THEMES_DEST/$theme"
  rm -rf "${THEMES_DEST:?}/$theme/.git"
  echo "    Installed $THEMES_DEST/$theme"
done

echo "==> Syncing shell surfaces with this Omarchy release..."
SHELL_TPL="${OMARCHY_PATH:-/usr/share/omarchy}/default/themed/shell.toml.tpl"
for theme in lucent-dark lucent-light; do
  if [[ -f "$SHELL_TPL" ]] && command -v python3 >/dev/null 2>&1; then
    python3 "$HERE/scripts/sync-shell-toml.py" --quiet --theme-dir "$THEMES_DEST/$theme" \
      --fallback "$HERE/shell-fallback/$theme.shell.toml" --template "$SHELL_TPL"
    echo "    $theme: section overrides on Omarchy's generated shell.toml"
  elif ls "$THEMES_DEST/$theme"/shell.*.toml >/dev/null 2>&1; then
    echo "    $theme: upstream shell.toml.tpl not found; keeping bundled section overrides"
  else
    cp "$HERE/shell-fallback/$theme.shell.toml" "$THEMES_DEST/$theme/shell.toml"
    echo "    $theme: bundled full shell.toml"
  fi
done

echo "==> Installing Lucent icon sets..."
for icon_set in lucent lucent-glass; do
  if [[ -d "$ICONS_DEST/$icon_set" ]]; then
    backup="$ICONS_DEST/${icon_set}.backup-${TIMESTAMP}"
    mv "$ICONS_DEST/$icon_set" "$backup"
    echo "    Backed up existing $icon_set -> $backup"
  fi
  cp -r "$HERE/icons/$icon_set" "$ICONS_DEST/$icon_set"
  echo "    Installed $ICONS_DEST/$icon_set"
done

echo "==> Installing Lucent helpers..."
install -m 755 "$HERE/app/lucent-auto-theme" "$BIN_DEST/lucent-auto-theme"
SHARE_DEST="${XDG_DATA_HOME:-$HOME/.local/share}/lucent"
mkdir -p "$SHARE_DEST/systemd" "$SHARE_DEST/scripts"
install -m 644 "$HERE/app/lucent-shortcuts.lua" "$SHARE_DEST/lucent-shortcuts.lua"
install -m 644 "$HERE/app/systemd/lucent-auto-theme.service" "$SHARE_DEST/systemd/lucent-auto-theme.service"
install -m 644 "$HERE/app/systemd/lucent-auto-theme.timer" "$SHARE_DEST/systemd/lucent-auto-theme.timer"
install -m 755 "$HERE/scripts/sync-shell-toml.py" "$SHARE_DEST/scripts/sync-shell-toml.py"
install -m 755 "$HERE/scripts/lucent-glass.py" "$SHARE_DEST/scripts/lucent-glass.py"
install -m 644 "$HERE/shell-fallback/lucent-dark.shell.toml" "$SHARE_DEST/lucent-dark.shell.toml"
install -m 644 "$HERE/shell-fallback/lucent-light.shell.toml" "$SHARE_DEST/lucent-light.shell.toml"
rm -rf "$SHARE_DEST/boot"
cp -r "$HERE/boot" "$SHARE_DEST/"
install -m 755 "$HERE/install-boot.sh" "$SHARE_DEST/install-boot.sh"
echo "    Installed $BIN_DEST/lucent-auto-theme and $SHARE_DEST"

echo "==> Installing Lucent Settings GUI..."
install -m 755 "$HERE/app/lucent-settings" "$BIN_DEST/lucent-settings"
install -m 644 "$HERE/app/lucent-settings.svg" "$ICON_APP_DEST/lucent-settings.svg"
sed "s|^Exec=.*|Exec=$BIN_DEST/lucent-settings|" "$HERE/app/lucent-settings.desktop" > "$APPS_DEST/lucent-settings.desktop"
chmod 644 "$APPS_DEST/lucent-settings.desktop"
if command -v update-desktop-database >/dev/null 2>&1; then
  update-desktop-database "$APPS_DEST" >/dev/null 2>&1 || true
fi
echo "    Installed $BIN_DEST/lucent-settings"
echo "    Installed $APPS_DEST/lucent-settings.desktop"

if [[ "$APPLY_SETTINGS" -eq 0 ]]; then
  echo ""
  echo "Files installed (--no-apply). Launch 'Lucent Settings' to configure."
  exit 0
fi

run_step() {
  local label="$1"; shift
  if "$@" >/dev/null 2>&1; then
    echo "    [ok] $label"
  else
    echo "    [skip] $label (command unavailable on this Omarchy build)"
  fi
}

# Lucent Focus: active windows stay solid (100%), inactive windows soften (88%),
# chrome stays frosted. Overrides Omarchy Glassy's 0.75 fade on every window.
if command -v python3 >/dev/null 2>&1; then
  run_step "Lucent Focus transparency & blur controls" python3 "$SHARE_DEST/scripts/lucent-glass.py" install --no-reload
  if command -v hyprctl >/dev/null 2>&1; then hyprctl reload >/dev/null 2>&1 || true; fi
  command -v omarchy-restart-terminal >/dev/null 2>&1 && omarchy-restart-terminal >/dev/null 2>&1 || true
else
  echo "    [skip] python3 not found; transparency controls unavailable"
fi

echo "==> Applying Lucent defaults..."
if command -v omarchy-theme-set >/dev/null 2>&1; then
  run_step "Theme: $THEME_CHOICE" omarchy-theme-set "$THEME_CHOICE"
elif command -v omarchy >/dev/null 2>&1; then
  run_step "Theme: $THEME_CHOICE" omarchy theme set "$THEME_CHOICE"
else
  echo "    [skip] Omarchy CLI not found in PATH — apply inside Omarchy."
  exit 0
fi

if command -v omarchy-icons-set >/dev/null 2>&1; then
  run_step "Icons: $ICON_CHOICE" omarchy-icons-set "$ICON_CHOICE"
elif command -v omarchy >/dev/null 2>&1; then
  run_step "Icons: $ICON_CHOICE" omarchy icons set "$ICON_CHOICE"
fi

if [[ "$ENABLE_FLOATING" -eq 1 ]]; then
  if command -v omarchy-hyprland-workspace-layout-default >/dev/null 2>&1; then
    run_step "Default window mode: floating" omarchy-hyprland-workspace-layout-default floating
  elif command -v omarchy >/dev/null 2>&1; then
    run_step "Default window mode: floating" omarchy hyprland workspace layout default floating
  fi
  if command -v omarchy-hyprland-workspace-layout-toggle >/dev/null 2>&1; then
    run_step "Active workspace mode: floating" omarchy-hyprland-workspace-layout-toggle floating
  fi
else
  echo "    [keep] Window mode unchanged (--tiling)"
fi

if command -v omarchy-hyprland-window-transparency >/dev/null 2>&1; then
  run_step "Window glass: glassy" omarchy-hyprland-window-transparency glassy
elif command -v omarchy >/dev/null 2>&1; then
  run_step "Window glass: glassy" omarchy hyprland window transparency glassy
fi

if command -v omarchy-bar >/dev/null 2>&1; then
  run_step "Top bar: glassy" omarchy-bar background glassy
elif command -v omarchy >/dev/null 2>&1; then
  run_step "Top bar: glassy" omarchy bar background glassy
fi

if command -v omarchy-dock >/dev/null 2>&1; then
  run_step "Dock position: bottom" omarchy-dock position bottom
  run_step "Dock visibility: always" omarchy-dock visibility always
  run_step "Dock background: glassy" omarchy-dock background glassy
elif command -v omarchy >/dev/null 2>&1; then
  run_step "Dock position: bottom" omarchy dock position bottom
  run_step "Dock visibility: always" omarchy dock visibility always
  run_step "Dock background: glassy" omarchy dock background glassy
fi

if [[ "$WITH_BOOT" -eq 1 ]]; then
  echo "==> Installing Lucent boot splash & login emblem (opt-in, needs sudo)..."
  "$HERE/install-boot.sh" || echo "    [skip] boot emblem not installed"
else
  echo "    [skip] Boot splash & login emblem unchanged (opt in with ./install.sh --with-boot)"
fi

cat <<MSG

Lucent is installed and applied ($THEME_CHOICE, $ICON_CHOICE icons).

Open Lucent Settings anytime:
  - App launcher: Super + Space -> "Lucent Settings"
  - Terminal:     $BIN_DEST/lucent-settings

Quick CLI commands:
  omarchy theme set lucent-dark | lucent-light
  omarchy icons set lucent | lucent-glass
  omarchy hyprland workspace layout default floating | dwindle

Optional boot splash & login emblem:  ./install-boot.sh   (revert: ./install-boot.sh --restore)
MSG
