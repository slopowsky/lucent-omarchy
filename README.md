# Lucent for Omarchy 4.6+

A complete frosted-glass desktop suite for [Omarchy](https://omarchy.org) 4.6+, bundling matching Dark and Light themes, 211 original pure-vector squircle icons in two variants, floating windows by default, fluid animations, scheduled appearance switching, and a native **Lucent Settings** control center.

## Quick Install

**One-command install** (downloads the single repository zip and runs `./install.sh`):

```bash
curl -fsSL https://raw.githubusercontent.com/slopowsky/lucent-omarchy/main/web-install.sh | bash
```

**Manual single-zip install**:

```bash
curl -fsSL https://github.com/slopowsky/lucent-omarchy/archive/refs/heads/main.zip -o lucent-omarchy.zip && unzip -o lucent-omarchy.zip && cd lucent-omarchy-main && ./install.sh
```

Install from the extracted folder or a local clone with `./install.sh`. Do not use `omarchy theme install <git-url>`: for themes cloned from a git repo, `omarchy-theme-set` drops `*.lua` files, including the theme's `hyprland.lua`.

### Installer options

```bash
./install.sh lucent-light          # Apply Lucent Light instead of Lucent Dark
./install.sh --tiling              # Keep tiling instead of floating
./install.sh --icons lucent-glass  # Apply the theme-adaptive glass icon set
./install.sh --no-apply            # Copy files only
./install.sh --with-boot           # Also install the boot splash & login emblem (asks for sudo)
```

![Lucent Settings](assets/settings-preview.png)

## Features

- **Two sibling themes** (`themes/lucent-dark/`, `themes/lucent-light/`)
  - Native Omarchy 4.6 `hyprland.lua`: 14px continuous rounded corners, 1px neutral hairline borders, soft shadows and frosted compositor blur.
  - Fluid spring-like animations for window open, close, move and workspace changes, defined with Omarchy's `hl.curve` / `hl.animation` Lua API.
  - Frosted glass styling for the bar, launcher, menu, notifications, popups, polkit dialogs and the lock screen. Omarchy 4.6 draws all of these in its own shell, styled by `shell.toml`.
  - Shell styling ships as per-section `shell.<section>.toml` overrides, so sections and keys added by future Omarchy releases keep coming from Omarchy's own template.
  - Lucent colors for the boot splash, login screen and shutdown icon through `splash_*` keys in `colors.toml`.
  - Twenty-four paired ultrawide wallpapers: 12 static 5120×2160 `.jpg` images plus 12 seamless-loop 3440×1440 `.mp4` animated versions (six scenes per mode, each with a static and an animated version). The animated versions are natively supported by Omarchy 4.6's background switcher, and Lucent Settings switches between Static and Animated.
- **Two icon sets** (`icons/lucent/`, `icons/lucent-glass/`): 211 pure-vector icons each, covering all 182 official Omarchy icon names, 28 common aliases and Lucent Settings.
- **Lucent Settings** (`app/lucent-settings`): theme, icons, window mode, bar, dock, wallpapers with a Static / Animated toggle, **Auto Appearance** schedule, optional **Familiar Shortcuts**, and a **Transparency & Blur** panel with solid active windows, frosted inactive depth, and per-element opacity and blur controls.
- **Optional boot splash & login emblem** (`boot/splash/Logo.qml`): a calm frosted-glass orb on Omarchy 4.6's Quickshell boot splash and greetd login screen.
- **Upstream drift tooling**: `scripts/check-upstream.sh`, a weekly GitHub Action, and the bundled icon generator in `icon-src/`.

![Wallpapers](assets/wallpapers-preview.png)

![Icons](assets/icons-preview.png)

## Lucent Settings

Open **Lucent Settings** from the launcher (`Super + Space`) or run `~/.local/bin/lucent-settings`.

- **Auto Appearance**: turns on a `systemd --user` timer (`lucent-auto-theme.timer`) that runs `lucent-auto-theme` every five minutes. It applies Lucent Light from 07:00 and Lucent Dark from 19:00 by default, and only while a Lucent theme is active. Turning it off disables and removes the timer.
- **Familiar Shortcuts** (off by default): adds `Super + H` (minimize to the dock) and `Super + Shift + H` (Lucent Settings). Omarchy 4.6 already binds `Super + C / V / X / A`, `Super + W / Q`, `Super + M` and `Super + Space`. The toggle appends a marked block to `~/.config/hypr/bindings.lua`, which Omarchy loads after its defaults, and writes `~/.config/hypr/lucent-shortcuts.lua`. Turning it off removes only that block.

## Transparency & Blur (Lucent Focus)

Omarchy's **Glassy** window mode, which Lucent turns on for its frosted blur, applies `opacity = "0.75 0.75"` to every window, so the focused window was see-through too. Lucent keeps the active window solid and gives inactive windows and chrome a frosted-glass depth.

Lucent uses that behaviour by default (**Lucent Focus**):

- Active (focused) windows: **100%** solid.
- Inactive windows: **88%**, with frosted blur behind them.
- Top bar, dock, launcher, notifications and menus keep their frosted-glass look.
- **Translucent Terminals** (on by default): Ghostty, Kitty, Alacritty and Foot keep a subtle 92% frost while focused. Turn it off to make terminals solid like other active windows.

How it persists: settings are stored in `~/.config/lucent/glass.json`. `scripts/lucent-glass.py` generates `~/.config/hypr/lucent-glass.lua` and adds a marked loader block at the **end** of `~/.config/hypr/hyprland.lua`. Omarchy loads its toggles (including `window-glassy.lua`) before the end of that file, and Hyprland lets the last matching window rule win, so Lucent's `opacity = "1.00 override 0.88 override"` rule replaces the Glassy fade after every reload, reboot and Dark/Light switch. Surface opacities for the bar, launcher, notifications, menus and the lock card are written to a marked block in `~/.config/omarchy/shell.toml`, which Omarchy layers over the theme and keeps across theme switches. Changes apply live through `hyprctl reload`.

Lucent Settings controls, and what backs each one:

| Control | Backed by |
| --- | --- |
| Transparency Preset (Lucent Focus, Full Glass, Crisp Opaque, Custom) | Lucent window rules; Crisp Opaque also runs `omarchy-hyprland-window-transparency opaque` |
| Active / Inactive Window Opacity | Hyprland `hl.window_rule` opacity with `override` |
| Translucent Terminals + Terminal Opacity | terminal background alpha in the Lucent theme files (`background-opacity`, `background_opacity`, `[window] opacity`, foot `alpha`) |
| Blur, Radius (Size), Depth (Passes), Vibrancy, Blur Popups & Menus | `decoration:blur:enabled`, `size`, `passes`, `vibrancy`, `popups` |
| Top Bar Background + Top Bar Opacity + Top Bar Blur | `omarchy-bar background`; `[bar] background-alpha` (a Glassy bar is capped at 35% by Omarchy); layer rule blur for `omarchy-bar` |
| Dock Shelf Background + Dock Blur | `omarchy-dock background`; layer rule blur for `omarchy-dock`. Omarchy draws the dock shelf at a fixed 35% and has no dock opacity key, so there is no dock opacity slider |
| Launcher, Notifications, Menus & Popups, Lock Screen Card opacity | `[launcher]`, `[notifications]`, `[menu]` + `[popups]`, `[lock]` `background-alpha` |
| Overlay Blur | layer rule blur for `omarchy-menu`, `omarchy-notifications`, `omarchy-osd`, `omarchy-polkit` and the other shell overlays |

Surface opacity sliders marked *Theme* follow the active theme until you move them; double-click one to return it to the theme. `./uninstall.sh` removes the loader block, the generated file and the managed blocks.

## Boot Splash & Login Screen

Omarchy 4.6 does not use a Plymouth theme for boot and replaced SDDM with **greetd**. The drive-unlock boot splash and the login screen are one Quickshell window (`default/splash/ui/Splash.qml`) whose emblem is `default/splash/ui/Logo.qml`. Plymouth remains only for the shutdown screen.

- Colors follow the active Lucent theme automatically (`splash_background`, `splash_foreground`, `splash_accent`, `splash_error`).
- The emblem change is opt-in and needs sudo:

```bash
./install-boot.sh            # back up Logo.qml, install the Lucent orb, rebuild boot images with omarchy-update-boot-splash
./install-boot.sh --status
./install-boot.sh --restore  # put the original emblem back
```

The backup is stored in `~/.local/state/lucent/boot-backup/`. An Omarchy update that replaces `Logo.qml` restores the stock emblem; run `./install-boot.sh` again to reapply.

![Boot, login and lock screens](assets/boot-login-preview.png)

## Upstream Drift Checking

```bash
scripts/check-upstream.sh                    # compare with the latest Omarchy release tag
scripts/check-upstream.sh --omarchy-dir DIR  # compare with a local checkout
```

It reports official icons missing from either Lucent set, `shell.toml.tpl` keys that Lucent's section overrides would drop, new theme templates, removed CLI helpers, and changes to the splash files the boot emblem relies on. Exit status is 1 when drift is found.

`.github/workflows/upstream-drift.yml` runs the check weekly and on demand, and opens or updates an issue when drift is found.

If Omarchy adds keys to a section Lucent overrides, refresh the installed overrides:

```bash
python3 scripts/sync-shell-toml.py --theme-dir themes/lucent-dark --fallback shell-fallback/lucent-dark.shell.toml --template "$OMARCHY_PATH/default/themed/shell.toml.tpl"
```

`install.sh` does this automatically when the host has `shell.toml.tpl`.

## Contributing New Icons

The generator lives in `icon-src/`. Adding an icon is one catalog line plus a rebuild; see [icon-src/README.md](icon-src/README.md).

## Uninstall

```bash
./uninstall.sh                  # Remove themes, icons, Lucent Settings, the auto appearance timer and Familiar Shortcuts
./uninstall.sh --reset-defaults # Also restore papercraft icons, dwindle layout and default transparency
./uninstall.sh --restore-boot   # Also restore the original boot splash & login emblem (asks for sudo)
```

## License

MIT License — see [LICENSE](LICENSE). All artwork, themes, wallpapers and icons are original works.
