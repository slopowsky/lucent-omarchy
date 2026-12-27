#!/usr/bin/env bash
# Install the complete Lucent suite for Omarchy 4.6+:
#   - Themes: lucent-dark & lucent-light
#   - Icon sets: lucent (colorful) & lucent-glass (theme-adaptive)
#   - Lucent Settings GUI app + launcher icon
#   - Floating windows mode enabled by default (pass --tiling to keep tiling)
#
#   - Shell surfaces synced as per-section overrides so new upstream keys survive
#   - Optional boot splash & login emblem (--with-boot, asks for sudo)
#   - Inter interface typography (shell, popovers and Files) via fontconfig and shell.toml, GTK 3/4 polish, optional packages (--install-deps)
#   - Titlebar window buttons on the left by default (toggle in Lucent Settings)
#   - Window Snapping & Edge-Drag, same-app cycling, show desktop and emoji picker shortcut (on by default)
#
# Usage: ./install.sh [lucent-dark|lucent-light] [--tiling] [--icons lucent|lucent-glass] [--no-apply] [--with-boot] [--install-deps]
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
THEME_CHOICE="lucent-dark"
ICON_CHOICE="lucent"
ENABLE_FLOATING=1
APPLY_SETTINGS=1
WITH_BOOT=0
INSTALL_DEPS=0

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
    --install-deps) INSTALL_DEPS=1; shift ;;
    -h|--help)
      echo "Usage: ./install.sh [lucent-dark|lucent-light] [--tiling] [--icons lucent|lucent-glass] [--no-apply] [--with-boot] [--install-deps]"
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

echo "==> Installing Lucent Folders GTK icon theme..."
# Lucent Folders: original GTK folder icon theme (inherits Adwaita for everything else).
GTK_ICONS_DEST="${XDG_DATA_HOME:-$HOME/.local/share}/icons/lucent-folders"
if [[ -d "$HERE/icons-gtk/lucent-folders" ]]; then
  mkdir -p "$(dirname "$GTK_ICONS_DEST")"
  rm -rf "${GTK_ICONS_DEST:?}"
  cp -r "$HERE/icons-gtk/lucent-folders" "$GTK_ICONS_DEST"
  if command -v gtk-update-icon-cache >/dev/null 2>&1; then
    gtk-update-icon-cache -f -t "$GTK_ICONS_DEST" >/dev/null 2>&1 || true
  fi
  echo "    Installed Lucent Folders GTK icon theme: $GTK_ICONS_DEST"
fi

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

echo "==> Installing Lucent typography, GTK polish and gesture helpers..."
install -m 755 "$HERE/app/lucent-apply-gtk" "$BIN_DEST/lucent-apply-gtk"
install -m 755 "$HERE/app/lucent-gestures" "$BIN_DEST/lucent-gestures"
mkdir -p "$SHARE_DEST/gtk"
for css in lucent-dark-gtk4 lucent-light-gtk4 lucent-dark-gtk3 lucent-light-gtk3; do
  install -m 644 "$HERE/assets/gtk/$css.css" "$SHARE_DEST/gtk/$css.css"
done
install -m 644 "$HERE/assets/hypr/lucent-input.lua" "$SHARE_DEST/lucent-input.lua"
FONTCONFIG_DIR="${XDG_CONFIG_HOME:-$HOME/.config}/fontconfig/conf.d"
mkdir -p "$FONTCONFIG_DIR"
install -m 644 "$HERE/assets/fontconfig/99-lucent-fonts.conf" "$FONTCONFIG_DIR/99-lucent-fonts.conf"
# Files (folio) draws its text in the monospace system font; a rule limited to that
# app gives it Inter. The font-set hook puts the rule back whenever
# "omarchy font set" rewrites ~/.config/fontconfig/fonts.conf.
install -m 755 "$HERE/app/lucent-apply-folio-font" "$BIN_DEST/lucent-apply-folio-font"
FONT_HOOK_DIR="${XDG_CONFIG_HOME:-$HOME/.config}/omarchy/hooks/font-set.d"
mkdir -p "$FONT_HOOK_DIR"
install -m 755 "$HERE/assets/hooks/font-set.d/99-lucent-folio-font" "$FONT_HOOK_DIR/99-lucent-folio-font"
if "$BIN_DEST/lucent-apply-folio-font" >/dev/null 2>&1; then
  echo "    [ok] Files (folio) uses Inter; terminals keep the monospace font"
else
  echo "    [skip] Files font rule not applied"
fi
if command -v fc-cache >/dev/null 2>&1; then fc-cache -f >/dev/null 2>&1 || true; fi
HOOK_DIR="${XDG_CONFIG_HOME:-$HOME/.config}/omarchy/hooks/theme-set.d"
mkdir -p "$HOOK_DIR"
install -m 755 "$HERE/assets/hooks/lucent-gtk" "$HOOK_DIR/lucent-gtk"
echo "    Installed $FONTCONFIG_DIR/99-lucent-fonts.conf"
echo "    Installed $BIN_DEST/lucent-apply-gtk, $BIN_DEST/lucent-gestures and the theme-set hook"

# Optional packages come only from the official Arch repositories and are never
# bundled. Without --install-deps a plain ./install.sh only prints a tip, so it
# never stops on a sudo prompt.
# Compare whole family names from a captured list, so pipefail never sees a SIGPIPE.
fc_has_family() {
  local families
  command -v fc-list >/dev/null 2>&1 || return 1
  families="$(fc-list : family 2>/dev/null | tr ',' '\n' | sed 's/^ *//; s/ *$//')"
  grep -qiE -- "$1" <<<"$families"
}
optional_pkg_installed() {
  local pkg="$1"
  if command -v pacman >/dev/null 2>&1 && pacman -Qq "$pkg" >/dev/null 2>&1; then return 0; fi
  case "$pkg" in
    inter-font) fc_has_family '^Inter$' ;;
    ttf-ibmplex-mono-nerd) fc_has_family '^BlexMono Nerd Font$' ;;
    sushi) command -v sushi >/dev/null 2>&1 ;;
    *) return 1 ;;
  esac
}
missing_pkgs=()
for pkg in inter-font ttf-ibmplex-mono-nerd sushi; do
  optional_pkg_installed "$pkg" || missing_pkgs+=("$pkg")
done
if [[ ${#missing_pkgs[@]} -gt 0 ]]; then
  if [[ $INSTALL_DEPS -eq 1 ]] && command -v pacman >/dev/null 2>&1; then
    echo "    Installing optional packages: ${missing_pkgs[*]}"
    if [[ $(id -u) -eq 0 ]]; then
      pacman -S --needed --noconfirm "${missing_pkgs[@]}" || echo "    [skip] optional packages not installed"
    elif command -v sudo >/dev/null 2>&1; then
      sudo pacman -S --needed --noconfirm "${missing_pkgs[@]}" || echo "    [skip] optional packages not installed"
    else
      echo "    [skip] sudo not available; install with: pacman -S --needed ${missing_pkgs[*]}"
    fi
    command -v fc-cache >/dev/null 2>&1 && fc-cache -f >/dev/null 2>&1 || true
  else
    echo "    [tip] Optional packages not installed: ${missing_pkgs[*]}"
    echo "          Add them with: sudo pacman -S --needed ${missing_pkgs[*]}   (or re-run ./install.sh --install-deps)"
  fi
else
  echo "    [ok] Optional packages present (Inter, JetBrains Mono, sushi)"
fi
# The Bibata cursor theme is AUR-only, so it is never passed to pacman.
if [[ ! -d /usr/share/icons/Bibata-Modern-Classic && ! -d /usr/share/icons/Bibata-Modern-Ice && ! -d "$HOME/.local/share/icons/Bibata-Modern-Classic" && ! -d "$HOME/.icons/Bibata-Modern-Classic" ]] \
   && ! { command -v pacman >/dev/null 2>&1 && pacman -Qq bibata-cursor-theme >/dev/null 2>&1; }; then
  echo "    Optional AUR cursor: yay -S bibata-cursor-theme"
fi

echo "==> Installing Lucent window tools..."
for helper in lucent-snap lucent-edge-snap lucent-cycle-app lucent-show-desktop lucent-emoji lucent-window-tools; do
  install -m 755 "$HERE/app/$helper" "$BIN_DEST/$helper"
done
install -m 644 "$HERE/assets/hypr/lucent-bindings.lua" "$SHARE_DEST/lucent-bindings.lua"
# Window Snapping & Edge-Drag is on by default. Someone who turned it off in
# Lucent Settings keeps it off when re-installing or updating.
WINDOW_TOOLS_OPT_OUT="$SHARE_DEST/window-tools.disabled"
if [[ -f $WINDOW_TOOLS_OPT_OUT ]]; then
  echo "    [keep] Window Snapping & Edge-Drag stays off (turned off earlier)"
elif "$BIN_DEST/lucent-window-tools" enable --no-reload >/dev/null 2>&1; then
  echo "    [ok] Window Snapping & Edge-Drag enabled (toggle it in Lucent Settings)"
else
  echo "    [skip] Window Snapping & Edge-Drag not enabled"
fi
echo "    Touchpad Gestures & Natural Scroll stay opt-in (lucent-gestures enable)"
# Titlebar buttons on the left by default. Someone who moved them back to the
# right in Lucent Settings keeps them on the right when re-installing or updating.
if [[ -f $SHARE_DEST/buttons-right ]]; then
  echo "    [keep] Window buttons stay on the right (moved back earlier)"
elif "$BIN_DEST/lucent-window-tools" buttons-left --no-reload >/dev/null 2>&1; then
  echo "    [ok] Window Buttons on Left enabled (toggle it in Lucent Settings)"
else
  echo "    [skip] Window buttons not moved"
fi
# Round titlebar button hover, independent of left/right alignment.
if "$BIN_DEST/lucent-window-tools" titlebar-style --no-reload >/dev/null 2>&1; then
  echo "    [ok] Titlebar button hover is a soft circle"
else
  echo "    [skip] Titlebar button hover not restyled"
fi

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

# Lucent Folders follows the active theme; the theme-set hook keeps it selected
# while a Lucent theme is active (Omarchy itself always selects Adwaita).
if [[ -x $HOOK_DIR/lucent-gtk ]]; then
  "$HOOK_DIR/lucent-gtk" >/dev/null 2>&1 || true
  echo "    [ok] Lucent Folders GTK icon theme follows the active theme"
fi

# The terminal font is the user's choice and is never changed here. The shell and
# Files use Inter through the theme's [font] family and the folio fontconfig rule.
if [[ -x $BIN_DEST/lucent-apply-folio-font ]]; then
  "$BIN_DEST/lucent-apply-folio-font" >/dev/null 2>&1 || true
fi

# GTK polish follows the theme that is active now; the theme-set hook keeps it in sync.
if [[ -x $BIN_DEST/lucent-apply-gtk ]]; then
  if "$BIN_DEST/lucent-apply-gtk" auto >/dev/null 2>&1; then
    echo "    [ok] GTK 3/4 polish: $("$BIN_DEST/lucent-apply-gtk" status)"
  else
    echo "    [skip] GTK polish not applied"
  fi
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

Window Snapping & Edge-Drag (on by default; toggle in Lucent Settings > Desktop & Dock):
  lucent-window-tools enable | disable | status

Optional touchpad feel (natural scrolling + live 3-finger workspace swipe):
  lucent-gestures enable | disable | status

Optional boot splash & login emblem:  ./install-boot.sh   (revert: ./install-boot.sh --restore)
MSG
