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
./install.sh --install-deps        # Also install optional Arch packages (Inter, IBM Plex Mono Nerd Font (`BlexMono Nerd Font`), sushi)
```

![Lucent Settings](assets/settings-preview.png)

![Lucent Settings — Transparency & Blur](assets/settings-blur-preview.png)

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
- **Update-safe boot, login and lock styling**: Lucent colors these screens through its theme files only and never replaces Omarchy's system screen files, so an Omarchy update cannot wipe the Lucent look.
- **Upstream drift tooling**: `scripts/check-upstream.sh`, a weekly GitHub Action, and the bundled icon generator in `icon-src/`.

![Wallpapers](assets/wallpapers-preview.png)

![Icons](assets/icons-preview.png)

![Lucent Folders](assets/folders-preview.png)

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

## Boot Splash, Login & Lock Screen

Omarchy 4.6 draws the drive-unlock screen at boot with its native splash, and the greetd login screen and desktop startup cover with its own Quickshell files. The lock screen is Omarchy's `LockView.qml`. Lucent does not replace any of these system files: they live under `/usr/share/omarchy`, and an Omarchy update would overwrite them.

Instead, Lucent styles these screens only through theme files, which live in your theme folder and survive updates:

- The boot drive-unlock screen and the login screen take Lucent's `splash_background`, `splash_foreground`, `splash_accent` and `splash_error` colors from the active theme's `colors.toml`, and show Omarchy's own wordmark.
- The lock screen password field uses the frosted-glass `[lock]` colors in `shell.lock.toml` (a translucent field with a light glass rim). Omarchy draws the lock screen wallpaper with a fixed, heavy blur that no theme setting can change, so the wallpaper stays soft there.

`install-boot.sh` is now only a restore helper for anyone who installed an earlier Lucent emblem, which replaced Omarchy's `Logo.qml`:

```bash
./install-boot.sh            # show whether an earlier Lucent emblem is still installed
./install-boot.sh --status
./install-boot.sh --restore  # put the original Omarchy files back (asks for sudo)
```

Backups from an earlier install are stored in `~/.local/state/lucent/boot-backup/`.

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

## Lucent Folders & Top-Bar Popovers

- **Lucent Folders** (`icons-gtk/lucent-folders/`): an original pure-vector GTK icon theme of frosted sky-blue folders (standard, open, Documents, Downloads, Music, Pictures, Videos, Desktop, Home, Public, Templates, Remote, Saved Search) plus frosted silver-glass Trash icons. It inherits `Adwaita`, so every non-folder icon stays as it is. `install.sh` copies it to `~/.local/share/icons/lucent-folders`. Omarchy 4.6 always selects the Adwaita icon theme and ignores a theme's `icons.theme`, so the Lucent theme-set hook selects Lucent Folders while `lucent-dark` or `lucent-light` is active and returns to Adwaita when you switch away. `themes/*/icons.theme` also names `lucent-folders` for older Omarchy releases that still read it. Omarchy's own Files app draws its folders itself and does not use GTK icon themes. Rebuild the icons with `python3 icon-src/build_lucent_folders.py`.
- **Top-bar popovers**: the shared `[popups]` surface used by the Battery, Wi-Fi, Bluetooth and Audio flyouts is a little more translucent, with a soft floating shadow and a 1px hairline border. Selected pills (such as the battery power profile), checked toggles and the keyboard cursor use Lucent blue (`#007AFF` in Light, `#0A84FF` in Dark) through `[controls] selected-color`. Slider fills are drawn in the shell's text color by Omarchy and have no separate theme token.

## Typography, Shadows, GTK Polish & Touchpad Feel

- **Typography**: `install.sh` copies `assets/fontconfig/99-lucent-fonts.conf` to `~/.config/fontconfig/conf.d/99-lucent-fonts.conf` and refreshes the font cache. It turns on grayscale antialiasing with slight hinting, prefers **Inter** for sans-serif interface text (falling back to Cantarell, then Noto Sans) and **IBM Plex Mono (`BlexMono Nerd Font`)** for monospace. Both themes set `family = "Inter"` in `[font]` (`shell.font.toml`), so the Omarchy shell draws the top bar, popovers, menus and notifications in **Inter**. Files (`folio`) asks for the monospace system font, so `lucent-apply-folio-font` adds a marked rule to `~/.config/fontconfig/fonts.conf` that gives Inter only to the program named `folio`; a `font-set.d` hook puts that rule back whenever `omarchy font set` rewrites the file. Terminals keep the monospace font, and the installer does not change the font chosen with `omarchy font set`. No font files are bundled; Inter comes from the official Arch package `inter-font`.
- **Optional packages**: `inter-font`, `ttf-ibmplex-mono-nerd` and `sushi` (file preview in the file manager) are only installed from the official Arch repositories with `./install.sh --install-deps`. A plain `./install.sh` just prints the `pacman` command for any that are missing. The Bibata cursor theme is only in the AUR, so it is never passed to `pacman`; if it is not installed, the installer prints `Optional AUR cursor: yay -S bibata-cursor-theme`. It is not selected automatically.
- **Window shadows**: both themes use a soft, wide drop shadow (`range = 30`, `render_power = 3`, `offset = 0 8`), `rgba(00000055)` in Dark and `rgba(00000028)` in Light, with a lighter shadow on inactive windows.
- **GTK 3 / GTK 4 polish**: `lucent-apply-gtk` writes original Lucent CSS into a marked block (`/* >>> lucent-gtk-start */` ... `/* <<< lucent-gtk-end */`) in `~/.config/gtk-4.0/gtk.css` and `~/.config/gtk-3.0/gtk.css`. CSS outside the block is kept. A theme-set hook (`~/.config/omarchy/hooks/theme-set.d/lucent-gtk`) switches the block between Dark and Light and removes it when a non-Lucent theme is active.
- **Touchpad feel** (off by default): `lucent-gestures enable` turns on natural scrolling, sets the touchpad scroll factor to 0.6, and replaces Omarchy's 3-finger workspace jumps with a live horizontal workspace swipe. It adds a marked block to `~/.config/hypr/input.lua`. `lucent-gestures disable` removes only that block.

```bash
lucent-apply-gtk [auto|dark|light|remove|status]
lucent-gestures enable|disable|status [--no-reload]
```

`./uninstall.sh` removes the fontconfig file, the Files font rule and its hook, the GTK block and hook, and the gesture block.

## Window Snapping, Edge-Drag, Cycling & Emoji Picker

`install.sh` turns on **Window Snapping & Edge-Drag** by default. It can be switched off and on again in **Lucent Settings > Desktop & Dock**, or with `lucent-window-tools enable|disable|status`. If you switch it off, later installs leave it off. The helper adds a marked block (`-- BEGIN LUCENT WINDOW TOOLS` ... `-- END LUCENT WINDOW TOOLS`) at the end of `~/.config/hypr/bindings.lua`, which Omarchy loads after its own bindings, and copies `lucent-bindings.lua` next to it. Your own lines in `bindings.lua` are kept, and a backup is written to `bindings.lua.lucent-backup`.

| Shortcut | Action |
| --- | --- |
| `Ctrl + Alt + Left / Right` | Snap to the left / right half |
| `Ctrl + Alt + Up / Down` | Snap to the top / bottom half |
| `Ctrl + Alt + U / I / J / K` | Snap to the top-left / top-right / bottom-left / bottom-right quarter |
| `Ctrl + Alt + Return` | Maximize inside the work area; press again to restore |
| `Ctrl + Alt + C` | Center the window |
| `Ctrl + Alt + Backspace` | Restore the size and position the window had before snapping |
| `` Super + ` `` | Next window of the same application (`` Super + Shift + ` `` for the previous) |
| `Super + Alt + D` | Show the desktop; press again to bring the windows back |
| `Super + Ctrl + Space` | Emoji picker |

- **Window Snapping** (`lucent-snap`): places the active window inside its monitor's work area, which is the monitor minus the space reserved by the top bar and the dock. It leaves a 12px gap to the edges and between snapped windows. Tiled windows are floated first. The geometry from before the first snap is saved in `/tmp/lucent-snap-state.json`, so `restore` puts it back. Size and position change together in one `hyprctl --batch` call. Omarchy 4.6 runs `hyprctl dispatch` as Lua, so the helper sends Lua dispatchers (`hl.dsp.window.float`, `resize`, `move`, `fullscreen_state`) first and falls back to the classic dispatcher names only when the Lua call reports an error. `lucent-cycle-app` and `lucent-show-desktop` do the same, and mouse edge-drag snapping goes through `lucent-snap`.
- **Mouse Edge-Drag** (`lucent-edge-snap daemon`): drag a floating window to a screen edge, either by its titlebar or with `Super + left button`, and let go. The left or right edge snaps it to that half, the top edge (including the top bar) maximizes it, and a corner (within 84px of the adjacent edge) snaps it to that quarter. A wide window dragged by the middle of its titlebar also snaps when the window itself is pushed past the left, right or top boundary. Hyprland's window-move drags swallow the mouse-release event, so the helper does not rely on a mouse binding. It talks to Hyprland directly over its Unix sockets: while a normal floating window is active it checks that window's position every 100 ms, and otherwise it waits on the event socket and uses no CPU. A drag is a position change with an unchanged size; when the window has stopped moving for 180 ms the drag is over. It only snaps a floating, non-fullscreen window of at least 160×100 that moved at least 24px while the pointer moved too, so resizing, keyboard moves, tiny popups and selecting text never snap. Movement right after a snap is ignored, so a snap never triggers another one. The helper reconnects if Hyprland reloads, and updating in a live session restarts it so the new version runs without logging out. Set `LUCENT_EDGE_SNAP_DEBUG=1` to log to `$XDG_RUNTIME_DIR/lucent-edge-snap.log`. It is stopped by PID file (`$XDG_RUNTIME_DIR/lucent-edge-snap.pid`). Both themes also turn on Hyprland's built-in edge snap for floating windows (`general.snap`, 12px gaps).
- **Same-App Cycling** (`lucent-cycle-app next|prev`): cycles through mapped windows of the active window's class, on the current workspace when at least two are there and otherwise across all workspaces.
- **Show Desktop** (`lucent-show-desktop`): moves the visible windows of the active workspace to `special:lucent-desktop` and brings them back on the next trigger, keeping floating positions. A 4-finger spread or pinch does the same when Touchpad Gestures are enabled.
- **Emoji picker** (`lucent-emoji`): opens Omarchy's emoji panel, or `walker`, `smile`, `rofimoji` or `wofi-emoji` if one of those is installed. `Super + Ctrl + Space` replaces Omarchy's background switcher on that combo only; `Super + Ctrl + W` still opens the background switcher.
- **Hairline Glass Borders**: both themes draw a 1px translucent border, `rgba(ffffff33)` active and `rgba(ffffff16)` inactive in Dark, and `rgba(00000024)` active and `rgba(00000010)` inactive in Light.

`./uninstall.sh` turns the window tools off, stops the edge-snap helper, removes the marked block and deletes the installed helpers.
- **Window Buttons on Left**: `install.sh` turns this on by default. Floating-window titlebars are drawn by Omarchy's titlebar plugin, and a marked block (`-- LUCENT-TITLEBAR-BUTTONS-START` ... `-- LUCENT-TITLEBAR-BUTTONS-END`) at the end of `~/.config/hypr/bindings.lua` sets `bar_buttons_alignment = "left"`, which moves the close, maximize and minimize buttons to the left. Switch it off in **Lucent Settings > Desktop & Dock**, or with `lucent-window-tools buttons-right`; that records `~/.local/share/lucent/buttons-right`, so later installs leave the buttons on the right. `lucent-window-tools buttons-left` and `buttons-status` are the other commands. The GTK button layout is not changed.

## Uninstall

```bash
./uninstall.sh                  # Remove themes, icons, Lucent Settings, the auto appearance timer and Familiar Shortcuts
./uninstall.sh --reset-defaults # Also restore papercraft icons, dwindle layout and default transparency
./uninstall.sh --restore-boot   # Also restore Omarchy's original boot, login and lock screen files (asks for sudo)
```

## License

MIT License — see [LICENSE](LICENSE). All artwork, themes, wallpapers and icons are original works.
