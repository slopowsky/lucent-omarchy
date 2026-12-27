#!/usr/bin/env python3
"""Lucent glass engine: solid active windows, frosted inactive depth, and per-element blur for Omarchy 4.6+.

Omarchy 4.6 loads Hyprland config in this order:
  Omarchy defaults -> current theme hyprland.lua -> ~/.config/hypr/*.lua
  -> toggles (~/.local/state/omarchy/toggles/hypr/*.lua, incl. window-glassy.lua)
  -> the rest of ~/.config/hypr/hyprland.lua

Omarchy's "Glassy" window mode (which Lucent turns on for its frosted blur) adds
  o.window(".*", { opacity = "0.75 0.75" })
so every window, the focused one included, is 75% see-through. Lucent fixes this
with a small block at the END of ~/.config/hypr/hyprland.lua that loads
~/.config/hypr/lucent-glass.lua after the toggles. Later window rules win, so
Lucent's rules replace the 0.75/0.75 glassy opacity with Lucent Focus defaults:
active windows 100% solid, inactive windows 88% with frosted blur behind them.

Settings live in ~/.config/lucent/glass.json and survive reboots, Hyprland
reloads and Dark/Light theme switches (theme switches only replace the theme
folder; the user config and the generated files stay).

Usage:
  lucent-glass apply [--no-reload]      # (re)write generated files from glass.json
  lucent-glass install [--no-reload]    # create defaults if missing, hook, apply
  lucent-glass reset [--no-reload]      # back to the Lucent Focus defaults
  lucent-glass remove [--no-reload]     # undo everything (uninstall)
  lucent-glass show                    # print the current settings as JSON
  lucent-glass set key=value [...]      # change settings (CLI)
"""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

HOME = Path.home()
CONFIG_HOME = Path(os.environ.get("XDG_CONFIG_HOME", str(HOME / ".config")))
STATE_HOME = Path(os.environ.get("XDG_STATE_HOME", str(HOME / ".local/state")))
LUCENT_DIR = CONFIG_HOME / "lucent"
GLASS_JSON = LUCENT_DIR / "glass.json"
HYPR_DIR = CONFIG_HOME / "hypr"
HYPRLAND_LUA = HYPR_DIR / "hyprland.lua"
GLASS_LUA = HYPR_DIR / "lucent-glass.lua"
USER_SHELL_TOML = CONFIG_HOME / "omarchy" / "shell.toml"
THEMES_DIR = CONFIG_HOME / "omarchy" / "themes"
CURRENT_THEME = STATE_HOME / "omarchy" / "current"
TOGGLES_DIR = STATE_HOME / "omarchy" / "toggles" / "hypr"
LUCENT_THEMES = ("lucent-dark", "lucent-light")

HOOK_BEGIN = "-- BEGIN LUCENT GLASS (managed by Lucent Settings; removed by uninstall.sh)"
HOOK_END = "-- END LUCENT GLASS"
HOOK_BLOCK = HOOK_BEGIN + """
-- Loaded last, after Omarchy's toggles (window-glassy.lua), so Lucent's
-- Lucent Focus opacity and blur settings win over the Glassy 0.75 window fade.
do
  local path = (os.getenv("XDG_CONFIG_HOME") or (os.getenv("HOME") .. "/.config")) .. "/hypr/lucent-glass.lua"
  local f = io.open(path, "r")
  if f then
    f:close()
    local ok, err = pcall(dofile, path)
    if not ok then
      io.stderr:write("lucent-glass.lua: " .. tostring(err) .. "\\n")
    end
  end
end
""" + HOOK_END + "\n"

SHELL_BEGIN = "# BEGIN LUCENT GLASS (managed by Lucent Settings)"
SHELL_END = "# END LUCENT GLASS"
TERM_BEGIN = "# BEGIN LUCENT GLASS (managed by Lucent Settings)"
TERM_END = "# END LUCENT GLASS"

# Numeric settings: key -> (min, max, default)
RANGES = {
    "active_opacity": (0.70, 1.00, 1.00),
    "inactive_opacity": (0.50, 1.00, 0.88),
    "terminal_opacity": (0.60, 1.00, 0.92),
    "blur_size": (1, 16, 8),
    "blur_passes": (1, 5, 3),
    "blur_vibrancy": (0.00, 1.00, 0.22),
    "bar_opacity": (0.00, 1.00, None),
    "launcher_opacity": (0.30, 1.00, None),
    "notifications_opacity": (0.30, 1.00, None),
    "menu_opacity": (0.30, 1.00, None),
    "lock_opacity": (0.20, 1.00, None),
}
BOOLS = {
    "translucent_terminals": True,
    "blur_enabled": True,
    "blur_popups": True,
    "bar_blur": True,
    "dock_blur": True,
    "overlay_blur": True,
}
INTS = {"blur_size", "blur_passes"}
PRESETS = {
    "lucent-focus": {"active_opacity": 1.00, "inactive_opacity": 0.88, "blur_enabled": True},
    "full-glass": {"active_opacity": 0.92, "inactive_opacity": 0.84, "blur_enabled": True},
    "crisp-opaque": {"active_opacity": 1.00, "inactive_opacity": 1.00, "blur_enabled": False},
}
# Older installs stored the previous focus preset name; map those keys forward.
_LEGACY_FOCUS_PRESETS = {
    "mac" + "os-focus",
    "mac" + "os_focus",
    "mac" + "osfocus",
}


def canonical_preset(name: str) -> str:
    key = str(name or "").strip().lower().replace("_", "-")
    compact = key.replace("-", "")
    if key in _LEGACY_FOCUS_PRESETS or compact in {item.replace("-", "").replace("_", "") for item in _LEGACY_FOCUS_PRESETS}:
        return "lucent-focus"
    if key == "lucent-focus" or compact == "lucentfocus":
        return "lucent-focus"
    return key


def defaults() -> dict:
    cfg = {k: v[2] for k, v in RANGES.items()}
    cfg.update(BOOLS)
    cfg["preset"] = "lucent-focus"
    return cfg


def clamp(key: str, value):
    lo, hi, default = RANGES[key]
    if value is None:
        return None
    try:
        v = float(value)
    except (TypeError, ValueError):
        return default
    if v != v:
        return default
    v = max(lo, min(hi, v))
    return int(round(v)) if key in INTS else round(v, 3)


def normalize(raw: dict) -> dict:
    cfg = defaults()
    if isinstance(raw, dict):
        for k in RANGES:
            if k in raw:
                cfg[k] = clamp(k, raw[k])
        for k in BOOLS:
            if k in raw:
                cfg[k] = bool(raw[k])
    cfg["preset"] = detect_preset(cfg)
    return cfg


def detect_preset(cfg: dict) -> str:
    base = defaults()
    for name, vals in PRESETS.items():
        ok = all(abs(float(cfg[k]) - float(v)) < 0.005 if isinstance(v, float) else cfg[k] == v for k, v in vals.items())
        # A preset also means the chrome/overlay opacities are untouched and terminals default.
        ok = ok and all(cfg[k] == base[k] for k in ("bar_opacity", "launcher_opacity",
                                                     "notifications_opacity", "menu_opacity", "lock_opacity"))
        # Crisp Opaque turns translucent terminals off, so match that preset against its own value.
        want_terminals = False if name == "crisp-opaque" else base["translucent_terminals"]
        ok = ok and cfg["translucent_terminals"] == want_terminals
        ok = ok and all(cfg[k] is True for k in ("blur_popups", "bar_blur", "dock_blur", "overlay_blur"))
        if name != "crisp-opaque":
            ok = ok and cfg["blur_size"] == base["blur_size"] and cfg["blur_passes"] == base["blur_passes"] \
                and abs(cfg["blur_vibrancy"] - base["blur_vibrancy"]) < 0.005
        if ok:
            return name
    return "custom"


def load() -> dict:
    if GLASS_JSON.is_file():
        try:
            return normalize(json.loads(GLASS_JSON.read_text(encoding="utf-8")))
        except (OSError, ValueError):
            pass
    return defaults()


def save(cfg: dict) -> None:
    LUCENT_DIR.mkdir(parents=True, exist_ok=True)
    tmp = GLASS_JSON.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(cfg, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    tmp.replace(GLASS_JSON)


def glassy_windows_on() -> bool:
    return (TOGGLES_DIR / "window-glassy.lua").is_file()


def current_theme_name() -> str:
    try:
        return (CURRENT_THEME / "theme.name").read_text(encoding="utf-8").strip()
    except OSError:
        return ""


def f2(v: float) -> str:
    return f"{float(v):.2f}"


# ---------------------------------------------------------------- Hyprland lua

OVERLAY_NS = ("omarchy-menu|omarchy-notifications|omarchy-osd|omarchy-polkit|omarchy-reminders|omarchy-clipboard|"
              "omarchy-emojis|omarchy-image-selector|omarchy-keyboard-panel|omarchy-network-qr|omarchy-dock-apps")


def render_lua(cfg: dict) -> str:
    a = f2(cfg["active_opacity"])
    i = f2(cfg["inactive_opacity"])
    glassy = glassy_windows_on()
    blur_on = bool(cfg["blur_enabled"])
    L = []
    L.append("-- Generated by Lucent (lucent-glass). Do not edit: change these in Lucent Settings.")
    L.append("-- Loaded at the end of ~/.config/hypr/hyprland.lua, after Omarchy's toggles.")
    L.append(f"-- Preset: {cfg['preset']}")
    L.append("local glassy_windows = " + ("true" if glassy else "false"))
    L.append("")
    L.append("hl.config({")
    L.append("  decoration = {")
    if glassy:
        L.append(f"    active_opacity = {a},")
        L.append(f"    inactive_opacity = {i},")
    L.append("    blur = {")
    L.append(f"      enabled = {'true' if blur_on else 'false'},")
    L.append(f"      size = {int(cfg['blur_size'])},")
    L.append(f"      passes = {int(cfg['blur_passes'])},")
    L.append(f"      vibrancy = {f2(cfg['blur_vibrancy'])},")
    L.append(f"      popups = {'true' if cfg['blur_popups'] else 'false'},")
    L.append("    },")
    L.append("  },")
    L.append("})")
    L.append("")
    if glassy:
        L.append("-- Lucent Focus: the active window stays solid, inactive windows soften.")
        L.append("-- 'override' makes these absolute, replacing Omarchy Glassy's 0.75 0.75 rule.")
        L.append(f'hl.window_rule({{ match = {{ class = ".*" }}, opacity = "{a} override {i} override" }})')
    L.append("")
    L.append("-- Per-surface blur behind the shell's layer surfaces.")
    for label, ns, key in (
        ("Top bar", "^omarchy-bar$", "bar_blur"),
        ("Dock shelf", "^omarchy-dock$", "dock_blur"),
        ("Overlays: launcher/menu, notifications, OSD, dialogs", f"^({OVERLAY_NS})$", "overlay_blur"),
    ):
        on = blur_on and bool(cfg[key])
        L.append(f"-- {label}")
        L.append(f'hl.layer_rule({{ match = {{ namespace = "{ns}" }}, blur = {"true" if on else "false"}, ignore_alpha = 0.2 }})')
    L.append("return true")
    return "\n".join(L) + "\n"


def ensure_hook() -> None:
    """Append the loader block, always as the very last thing in hyprland.lua."""
    HYPR_DIR.mkdir(parents=True, exist_ok=True)
    text = HYPRLAND_LUA.read_text(encoding="utf-8") if HYPRLAND_LUA.is_file() else ""
    if HOOK_BEGIN in text:
        if text.rstrip().endswith(HOOK_END) and HOOK_BLOCK.strip() in text:
            return
        text = remove_block(text, HOOK_BEGIN, HOOK_END)
    if text and not text.endswith("\n"):
        text += "\n"
    HYPRLAND_LUA.write_text(text + ("\n" if text else "") + HOOK_BLOCK, encoding="utf-8")


def remove_block(text: str, begin: str, end: str) -> str:
    pattern = re.compile(r"\n*" + re.escape(begin) + r".*?" + re.escape(end) + r"[^\n]*\n?", re.S)
    out = pattern.sub("\n", text)
    return out


def remove_hook() -> None:
    if HYPRLAND_LUA.is_file():
        text = HYPRLAND_LUA.read_text(encoding="utf-8")
        if HOOK_BEGIN in text:
            HYPRLAND_LUA.write_text(remove_block(text, HOOK_BEGIN, HOOK_END).lstrip("\n") if text.startswith(HOOK_BEGIN) else remove_block(text, HOOK_BEGIN, HOOK_END), encoding="utf-8")


# ---------------------------------------------------------------- shell.toml

SHELL_KEYS = {
    "bar_opacity": ("bar", "background-alpha"),
    "launcher_opacity": ("launcher", "background-alpha"),
    "notifications_opacity": ("notifications", "background-alpha"),
    "lock_opacity": ("lock", "background-alpha"),
}


def write_user_shell(cfg: dict | None) -> None:
    """Merge Lucent's managed block into ~/.config/omarchy/shell.toml (user keys win over the theme)."""
    text = USER_SHELL_TOML.read_text(encoding="utf-8") if USER_SHELL_TOML.is_file() else ""
    had_block = SHELL_BEGIN in text
    if had_block:
        text = remove_block(text, SHELL_BEGIN, SHELL_END)
    lines: list[str] = []
    if cfg is not None:
        sections: dict[str, list[str]] = {}
        for key, (section, name) in SHELL_KEYS.items():
            if cfg[key] is not None:
                sections.setdefault(section, []).append(f"{name} = {f2(cfg[key])}")
        if cfg["menu_opacity"] is not None:
            sections.setdefault("menu", []).append(f"background-alpha = {f2(cfg['menu_opacity'])}")
            sections.setdefault("popups", []).append(f"background-alpha = {f2(cfg['menu_opacity'])}")
        for section, kv in sections.items():
            lines.append(f"[{section}]")
            lines.extend(kv)
    if not lines:
        if had_block:
            if text.strip():
                USER_SHELL_TOML.write_text(text.rstrip("\n") + "\n", encoding="utf-8")
            else:
                USER_SHELL_TOML.unlink(missing_ok=True)
        return
    block = SHELL_BEGIN + "\n" + "\n".join(lines) + "\n" + SHELL_END + "\n"
    USER_SHELL_TOML.parent.mkdir(parents=True, exist_ok=True)
    base = text.rstrip("\n")
    USER_SHELL_TOML.write_text((base + "\n\n" if base else "") + block, encoding="utf-8")


# ---------------------------------------------------------------- terminals

def terminal_targets() -> list[tuple[Path, str]]:
    out = []
    dirs = [THEMES_DIR / t for t in LUCENT_THEMES]
    if current_theme_name() in LUCENT_THEMES:
        dirs.append(CURRENT_THEME / "theme")
    for d in dirs:
        for name in ("ghostty.conf", "kitty.conf", "alacritty.toml", "foot.ini"):
            p = d / name
            if p.is_file() and not p.is_symlink():
                out.append((p, name))
    return out


def terminal_lines(name: str, alpha: float) -> str:
    v = f2(alpha)
    if name == "ghostty.conf":
        return f"background-opacity = {v}"
    if name == "kitty.conf":
        return f"background_opacity {v}"
    # foot picks [colors-dark] or [colors-light] by color scheme; set both.
    return f"[colors-dark]\nalpha={v}\n[colors-light]\nalpha={v}"


def set_alacritty_opacity(text: str, alpha: float | None) -> str:
    """Set (or restore) opacity inside alacritty's existing [window] table.

    A second [window] table would be invalid TOML, so the value is edited in place.
    The original line is kept in a comment so remove() can put it back.
    """
    lines = text.split("\n")
    out = []
    in_window = False
    done = False
    for line in lines:
        st = line.strip()
        if st.startswith("["):
            if in_window and not done and alpha is not None:
                out.append(f"opacity = {f2(alpha)}  # lucent-glass")
                done = True
            in_window = st == "[window]"
        m = re.match(r"^(\s*)opacity\s*=\s*([^#\s]+)\s*(#.*)?$", line)
        if in_window and m and not done:
            comment = m.group(3) or ""
            orig = re.search(r"lucent-orig=([0-9.]+)", comment)
            original = orig.group(1) if orig else m.group(2)
            if alpha is None:
                out.append(f"{m.group(1)}opacity = {original}")
            else:
                out.append(f"{m.group(1)}opacity = {f2(alpha)}  # lucent-glass lucent-orig={original}")
            done = True
            continue
        out.append(line)
    if in_window and not done and alpha is not None:
        out.append(f"opacity = {f2(alpha)}  # lucent-glass")
    return "\n".join(out)


def write_terminals(cfg: dict | None) -> None:
    for path, name in terminal_targets():
        text = path.read_text(encoding="utf-8", errors="ignore")
        if name == "alacritty.toml":
            alpha = None if cfg is None else (float(cfg["terminal_opacity"]) if cfg["translucent_terminals"] else 1.0)
            path.write_text(set_alacritty_opacity(text, alpha), encoding="utf-8")
            continue
        if TERM_BEGIN in text:
            text = remove_block(text, TERM_BEGIN, TERM_END)
        if cfg is not None:
            alpha = float(cfg["terminal_opacity"]) if cfg["translucent_terminals"] else 1.0
            block = TERM_BEGIN + "\n" + terminal_lines(name, alpha) + "\n" + TERM_END + "\n"
            text = text.rstrip("\n") + "\n\n" + block
        path.write_text(text, encoding="utf-8")


# ---------------------------------------------------------------- apply

def run(args: list[str], timeout: float = 15.0) -> None:
    if not shutil.which(args[0]):
        return
    try:
        subprocess.run(args, capture_output=True, text=True, timeout=timeout, check=False)
    except Exception:
        pass


def reload_live(terminals: bool = True) -> None:
    if shutil.which("hyprctl") and (os.environ.get("HYPRLAND_INSTANCE_SIGNATURE") or (STATE_HOME.parent / "run").exists()):
        run(["hyprctl", "reload"])
    if terminals:
        run(["omarchy-restart-terminal"])
        run(["omarchy-theme-set-foot"])


def apply(cfg: dict, reload: bool = True) -> dict:
    cfg = normalize(cfg)
    save(cfg)
    HYPR_DIR.mkdir(parents=True, exist_ok=True)
    GLASS_LUA.write_text(render_lua(cfg), encoding="utf-8")
    ensure_hook()
    write_user_shell(cfg)
    write_terminals(cfg)
    if reload:
        reload_live()
    return cfg


def remove(reload: bool = True) -> None:
    remove_hook()
    GLASS_LUA.unlink(missing_ok=True)
    write_user_shell(None)
    write_terminals(None)
    GLASS_JSON.unlink(missing_ok=True)
    if reload:
        reload_live()


def set_transparency_mode(cfg: dict) -> None:
    """Crisp Opaque uses Omarchy's opaque windows; the glass presets use Glassy (blur behind windows)."""
    want = "opaque" if cfg["preset"] == "crisp-opaque" else "glassy"
    if shutil.which("omarchy-hyprland-window-transparency"):
        run(["omarchy-hyprland-window-transparency", want], timeout=30)
    elif shutil.which("omarchy"):
        run(["omarchy", "hyprland", "window", "transparency", want], timeout=30)


def main(argv: list[str]) -> int:
    cmd = argv[1] if len(argv) > 1 else "show"
    reload = "--no-reload" not in argv
    args = [a for a in argv[2:] if a != "--no-reload"]
    if cmd == "show":
        print(json.dumps(load(), indent=2, sort_keys=True))
        return 0
    if cmd == "install":
        cfg = load()
        apply(cfg, reload=False)
        if reload:
            reload_live()
        return 0
    if cmd == "apply":
        apply(load(), reload=reload)
        return 0
    if cmd == "reset":
        apply(defaults(), reload=reload)
        return 0
    if cmd == "remove":
        remove(reload=reload)
        return 0
    if cmd == "set":
        cfg = load()
        for item in args:
            if "=" not in item:
                continue
            k, v = item.split("=", 1)
            preset_name = canonical_preset(v) if k == "preset" else ""
            if k == "preset" and preset_name in PRESETS:
                base = defaults()
                base.update(PRESETS[preset_name])
                if preset_name == "crisp-opaque":
                    base["translucent_terminals"] = False
                cfg = base
            elif k in RANGES:
                cfg[k] = None if v in ("", "theme", "default", "none") else clamp(k, v)
            elif k in BOOLS:
                cfg[k] = v.lower() in ("1", "true", "yes", "on")
        cfg = apply(cfg, reload=False)
        if any(a.startswith("preset=") for a in args):
            set_transparency_mode(cfg)
            cfg = apply(load(), reload=False)
        if reload:
            reload_live()
        print(json.dumps(cfg, indent=2, sort_keys=True))
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
