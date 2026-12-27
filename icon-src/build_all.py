#!/usr/bin/env python3
"""
Rebuild the Lucent icon sets from the bundled pure-vector generator.

  icon-src/build_all.py                 rebuild ../icons/lucent and ../icons/lucent-glass
  icon-src/build_all.py --out DIR       write the sets into DIR instead
  icon-src/build_all.py --check         rebuild into a temp dir and compare with ../icons
  icon-src/build_all.py --render-test   also render lucent-glass through Omarchy's
                                        omarchy-theme-set-templates for both Lucent themes

Only the Python 3 standard library is needed (plus rsvg-convert or
ImageMagick to refresh preview.png with --previews).
"""
import argparse
import filecmp
import importlib.util
import os
import re
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
sys.path.insert(0, HERE)

from glass_core import make_theme  # noqa: E402
import motifs_a  # noqa: E402
import motifs_b  # noqa: E402
from catalog import P, CATALOG  # noqa: E402

# Hand-finished icons that are shipped as-is (not produced by the catalog).
STATIC_ICONS = ["lucent-settings"]
SETS = {"lucent": ".svg", "lucent-glass": ".svg.tpl"}


def load_dock_builders():
    path = os.path.join(HERE, "vendor", "dock_builders.py")
    spec = importlib.util.spec_from_file_location("dock_builders", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return {k: fn().replace("Liquid" + " Glass", "frosted glass") for k, fn in mod.BUILDERS.items()}


def build(out_root):
    motifs = {}
    for mod in (motifs_a, motifs_b):
        for name in dir(mod):
            if name.startswith("m_"):
                motifs[name] = getattr(mod, name)
    dock = load_dock_builders()

    color_dir = os.path.join(out_root, "lucent")
    glass_dir = os.path.join(out_root, "lucent-glass")
    os.makedirs(color_dir, exist_ok=True)
    os.makedirs(glass_dir, exist_ok=True)

    for icon_name, (motif_name, pal_key, dock_key) in sorted(CATALOG.items()):
        fn = motifs[motif_name]
        pal = P[pal_key]
        if dock_key is not None:
            svg_color = dock[dock_key]
        else:
            svg_color = fn(make_theme(pal, mode="color"))
        svg_glass = fn(make_theme(pal, mode="glass"))
        ET.fromstring(svg_color.encode("utf-8"))
        ET.fromstring(svg_glass.encode("utf-8"))
        with open(os.path.join(color_dir, icon_name + ".svg"), "w", encoding="utf-8") as f:
            f.write(svg_color)
        with open(os.path.join(glass_dir, icon_name + ".svg.tpl"), "w", encoding="utf-8") as f:
            f.write(svg_glass)

    # Keep the hand-finished icons and previews from the shipped sets.
    shipped = os.path.join(REPO, "icons")
    for set_name, ext in SETS.items():
        for name in STATIC_ICONS:
            src = os.path.join(shipped, set_name, name + ext)
            if os.path.isfile(src) and os.path.abspath(os.path.join(out_root, set_name)) != os.path.abspath(os.path.join(shipped, set_name)):
                shutil.copy2(src, os.path.join(out_root, set_name, name + ext))
        prev = os.path.join(shipped, set_name, "preview.png")
        dst = os.path.join(out_root, set_name, "preview.png")
        if os.path.isfile(prev) and not os.path.exists(dst):
            shutil.copy2(prev, dst)

    n_color = len([f for f in os.listdir(color_dir) if f.endswith(".svg")])
    n_glass = len([f for f in os.listdir(glass_dir) if f.endswith(".svg.tpl")])
    print(f"Built {n_color} icons in {color_dir}")
    print(f"Built {n_glass} templates in {glass_dir}")
    return color_dir, glass_dir


def compare(out_root):
    ok = True
    for set_name, ext in SETS.items():
        a = os.path.join(REPO, "icons", set_name)
        b = os.path.join(out_root, set_name)
        fa = sorted(f for f in os.listdir(a) if f.endswith(ext))
        fb = sorted(f for f in os.listdir(b) if f.endswith(ext))
        if fa != fb:
            ok = False
            print(f"[DIFF] {set_name}: file lists differ: only shipped={sorted(set(fa)-set(fb))[:5]} only built={sorted(set(fb)-set(fa))[:5]}")
            continue
        changed = [f for f in fa if not filecmp.cmp(os.path.join(a, f), os.path.join(b, f), shallow=False)]
        if changed:
            ok = False
            print(f"[DIFF] {set_name}: {len(changed)} files differ, e.g. {changed[:5]}")
        else:
            print(f"[OK] {set_name}: {len(fa)} files identical to the shipped set")
    return ok


def render_test(glass_dir):
    tool = shutil.which("omarchy-theme-set-templates")
    if not tool:
        print("[skip] omarchy-theme-set-templates not on PATH; render test skipped")
        return True
    ok = True
    for mode in ("lucent-dark", "lucent-light"):
        theme_dir = os.path.join(REPO, "themes", mode)
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run([tool, "--icons", theme_dir, tmp, glass_dir], check=True)
            rendered = sorted(f for f in os.listdir(tmp) if f.endswith(".svg"))
            bad = []
            for fname in rendered:
                raw = open(os.path.join(tmp, fname), encoding="utf-8").read()
                if "{{" in raw or "}}" in raw:
                    bad.append(fname)
                ET.fromstring(raw.encode("utf-8"))
            status = "OK" if rendered and not bad else "FAIL"
            ok = ok and status == "OK"
            print(f"[{status}] {mode}: {len(rendered)} templates rendered, {len(bad)} with leftover tokens")
    return ok


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", help="output directory (default: ../icons)")
    ap.add_argument("--check", action="store_true", help="build in a temp dir and compare with ../icons")
    ap.add_argument("--render-test", action="store_true", help="render lucent-glass via omarchy-theme-set-templates")
    args = ap.parse_args()

    if args.check:
        with tempfile.TemporaryDirectory() as tmp:
            _, glass = build(tmp)
            ok = compare(tmp)
            if args.render_test:
                ok = render_test(glass) and ok
        return 0 if ok else 1

    out_root = os.path.abspath(args.out) if args.out else os.path.join(REPO, "icons")
    _, glass = build(out_root)
    if args.render_test and not render_test(glass):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
