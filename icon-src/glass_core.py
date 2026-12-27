#!/usr/bin/env python3
"""Core Lucent vector frosted-glass geometry and SVG wrapper (color & theme-adaptive glass)."""
import math

def superellipse_path(cx=512.0, cy=512.0, a=412.0, b=412.0, n=5.0, steps=160):
    """Exact continuous superellipse |x/a|^n + |y/b|^n = 1."""
    pts = []
    exp = 2.0 / n
    for i in range(steps):
        t = 2.0 * math.pi * i / steps
        ct = math.cos(t)
        st = math.sin(t)
        x = cx + a * (1 if ct >= 0 else -1) * (abs(ct) ** exp)
        y = cy + b * (1 if st >= 0 else -1) * (abs(st) ** exp)
        pts.append(f"{x:.1f},{y:.1f}")
    return "M " + " L ".join(pts) + " Z"


SQUIRCLE_PATH = superellipse_path(512, 512, 412, 412, n=5.0, steps=160)


def make_theme(palette, mode="color"):
    """
    Resolve a palette dict into concrete SVG color tokens for either:
      - mode="color": vibrant curated Lucent palette
      - mode="glass": Omarchy v4.6.3 theme-adaptive template tokens ({{ ... }})
    """
    if mode == "glass":
        return {
            "bg0": "{{ mix icon_body icon_paper 18% }}",
            "bg1": "{{ mix icon_body icon_shadow 14% }}",
            "light_bg": False,
            "is_glass": True,
            "a0": "{{ icon_main_end }}",
            "a1": "{{ icon_main }}",
            "b0": "{{ mix icon_main icon_paper 42% }}",
            "b1": "{{ mix icon_main icon_body 18% }}",
            "f0": "{{ mix foreground icon_body 8% }}",
            "f1": "{{ mix foreground icon_body 32% }}",
            "card0": "{{ mix icon_body foreground 16% }}",
            "card1": "{{ mix icon_body foreground 8% }}",
            "ink": "{{ foreground }}",
            "muted": "{{ icon_ink }}",
            "rim": "{{ icon_paper }}",
            "outer": "{{ icon_edge }}",
            "outer_op": "0.52",
            "shadow": "{{ icon_shadow }}",
            "hi": "{{ icon_mark }}",
        }
    bg0, bg1 = palette["bg"]
    light_bg = palette.get("light", False)
    a0, a1 = palette.get("accent", ("#FFFFFF", "#E2ECFA"))
    b0, b1 = palette.get("accent2", (a0, a1))
    if light_bg:
        f0 = palette.get("f0", "#FFFFFF")
        f1 = palette.get("f1", "#E6EEF8")
        ink = palette.get("ink", "#1E293B")
        card0 = palette.get("card0", "#FFFFFF")
        card1 = palette.get("card1", "#EDF2F8")
    else:
        f0 = palette.get("f0", "#FFFFFF")
        f1 = palette.get("f1", "#DCE8FA")
        ink = palette.get("ink", "#FFFFFF")
        card0 = palette.get("card0", "#FFFFFF")
        card1 = palette.get("card1", "#DDE8F8")
    return {
        "bg0": bg0,
        "bg1": bg1,
        "light_bg": light_bg,
        "is_glass": False,
        "a0": a0,
        "a1": a1,
        "b0": b0,
        "b1": b1,
        "f0": f0,
        "f1": f1,
        "card0": card0,
        "card1": card1,
        "ink": ink,
        "muted": palette.get("muted", "#94A3B8"),
        "rim": "#FFFFFF",
        "outer": "#000000",
        "outer_op": "0.10" if light_bg else "0.20",
        "shadow": palette.get("shadow", "#0A1020"),
        "hi": palette.get("hi", a0),
    }


def std_defs(t):
    """Standard reusable frosted-glass gradients and soft drop shadow filters."""
    return f"""
    <filter id="fg-shadow" x="-22%" y="-22%" width="144%" height="148%">
      <feDropShadow dx="0" dy="18" stdDeviation="20" flood-color="{t['shadow']}" flood-opacity="0.28"/>
      <feDropShadow dx="0" dy="4" stdDeviation="5" flood-color="{t['shadow']}" flood-opacity="0.12"/>
    </filter>
    <filter id="sub-shadow" x="-20%" y="-20%" width="140%" height="144%">
      <feDropShadow dx="0" dy="10" stdDeviation="12" flood-color="{t['shadow']}" flood-opacity="0.22"/>
    </filter>
    <linearGradient id="g-frost" x1="260" y1="220" x2="760" y2="800" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{t['f0']}" stop-opacity="0.95"/>
      <stop offset="55%" stop-color="{t['f1']}" stop-opacity="0.82"/>
      <stop offset="100%" stop-color="{t['f1']}" stop-opacity="0.68"/>
    </linearGradient>
    <linearGradient id="g-frost-soft" x1="260" y1="220" x2="760" y2="800" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{t['f0']}" stop-opacity="0.52"/>
      <stop offset="100%" stop-color="{t['f1']}" stop-opacity="0.24"/>
    </linearGradient>
    <linearGradient id="g-accent" x1="260" y1="220" x2="760" y2="800" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{t['a0']}" stop-opacity="0.96"/>
      <stop offset="100%" stop-color="{t['a1']}" stop-opacity="0.96"/>
    </linearGradient>
    <linearGradient id="g-accent-soft" x1="260" y1="220" x2="760" y2="800" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{t['a0']}" stop-opacity="0.68"/>
      <stop offset="100%" stop-color="{t['a1']}" stop-opacity="0.46"/>
    </linearGradient>
    <linearGradient id="g-accent2" x1="260" y1="220" x2="760" y2="800" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{t['b0']}" stop-opacity="0.94"/>
      <stop offset="100%" stop-color="{t['b1']}" stop-opacity="0.92"/>
    </linearGradient>
    <linearGradient id="g-card" x1="260" y1="220" x2="760" y2="800" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{t['card0']}" stop-opacity="0.92"/>
      <stop offset="100%" stop-color="{t['card1']}" stop-opacity="0.78"/>
    </linearGradient>
    <linearGradient id="g-rim" x1="220" y1="200" x2="800" y2="820" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{t['rim']}" stop-opacity="0.92"/>
      <stop offset="50%" stop-color="{t['rim']}" stop-opacity="0.28"/>
      <stop offset="100%" stop-color="{t['rim']}" stop-opacity="0.16"/>
    </linearGradient>
    <linearGradient id="g-sheen" x1="0" y1="220" x2="0" y2="500" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{t['rim']}" stop-opacity="0.34"/>
      <stop offset="100%" stop-color="{t['rim']}" stop-opacity="0"/>
    </linearGradient>
"""


def wrap_svg(t, fg_markup, defs_extra="", extra_bg_markup=""):
    """Wrap foreground layers in the exact uniform Lucent superellipse squircle canvas."""
    light_bg = t["light_bg"]
    is_glass = t["is_glass"]
    rim_top = "0.80" if is_glass else ("0.92" if light_bg else "0.72")
    rim_mid = "0.24" if is_glass else ("0.32" if light_bg else "0.18")
    rim_bot = "0.14" if is_glass else ("0.16" if light_bg else "0.14")
    sheen_top = "0.22" if is_glass else ("0.30" if light_bg else "0.14")
    outer_w = "2.2" if is_glass else "1.5"

    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" width="1024" height="1024">
  <defs>
    <clipPath id="sq-clip">
      <path d="{SQUIRCLE_PATH}"/>
    </clipPath>
    <filter id="sq-shadow" x="-15%" y="-12%" width="130%" height="134%">
      <feDropShadow dx="0" dy="18" stdDeviation="24" flood-color="#000000" flood-opacity="0.22"/>
      <feDropShadow dx="0" dy="4" stdDeviation="6" flood-color="#000000" flood-opacity="0.08"/>
    </filter>
    <linearGradient id="bg-grad" x1="0" y1="100" x2="0" y2="924" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{t['bg0']}"/>
      <stop offset="100%" stop-color="{t['bg1']}"/>
    </linearGradient>
    <linearGradient id="sq-rim" x1="100" y1="100" x2="924" y2="924" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{t['rim']}" stop-opacity="{rim_top}"/>
      <stop offset="45%" stop-color="{t['rim']}" stop-opacity="{rim_mid}"/>
      <stop offset="100%" stop-color="{t['rim']}" stop-opacity="{rim_bot}"/>
    </linearGradient>
    <linearGradient id="sq-top-sheen" x1="0" y1="100" x2="0" y2="300" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{t['rim']}" stop-opacity="{sheen_top}"/>
      <stop offset="100%" stop-color="{t['rim']}" stop-opacity="0"/>
    </linearGradient>
    {std_defs(t)}
    {defs_extra}
  </defs>

  <g filter="url(#sq-shadow)">
    <path d="{SQUIRCLE_PATH}" fill="url(#bg-grad)"/>
  </g>

  <g clip-path="url(#sq-clip)">
    {extra_bg_markup}
    {fg_markup}
    <rect x="100" y="100" width="824" height="200" fill="url(#sq-top-sheen)"/>
    <path d="{SQUIRCLE_PATH}" fill="none" stroke="url(#sq-rim)" stroke-width="6"/>
  </g>

  <path d="{SQUIRCLE_PATH}" fill="none" stroke="{t['outer']}" stroke-opacity="{t['outer_op']}" stroke-width="{outer_w}"/>
</svg>
'''
