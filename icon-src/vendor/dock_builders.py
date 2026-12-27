#!/usr/bin/env python3
"""
Lucent Dock Icons v3 — 100% Original Pure Precision Vector SVGs
Crafted in frosted glass style (exact n=5 superellipse, calm 2-stop gradients,
front-facing 0-degree orthographic geometry, layered frosted glass with crisp specular rims)
with 100% unique, original metaphors and color pairings — fully original artwork.
"""
import math
import os
import xml.etree.ElementTree as ET

OUT_DIR = "/workspace/lucent-dock-icons-v3/lucent"
os.makedirs(OUT_DIR, exist_ok=True)

ALIASES = {
    "folio": ["folio", "nautilus", "org.gnome.Nautilus", "thunar", "org.xfce.thunar", "dolphin", "org.kde.dolphin"],
    "browser": ["omarchy-browser", "chromium", "brave-desktop", "firefox"],
    "terminal": ["omarchy-terminal", "Alacritty", "com.mitchellh.ghostty", "ghostty", "kitty", "foot"],
    "agent": ["omarchy-agent", "omarchy"],
    "calc": ["omacalc", "org.gnome.Calculator"],
    "write": ["omawrite", "text-editor", "org.gnome.TextEditor"],
    "music": ["cliamp", "omarchy-spotify"],
    "games": ["omarchy-game-vibes"],
}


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


def wrap_svg(icon_id, defs_extra, bg_grad_stops, fg_markup, light_bg=False, extra_bg_markup=""):
    """Wrap an icon in the uniform frosted glass superellipse squircle canvas."""
    rim_top = "0.72" if not light_bg else "0.92"
    rim_mid = "0.18" if not light_bg else "0.32"
    rim_bot = "0.14" if not light_bg else "0.16"
    outer_border = "rgba(0,0,0,0.10)" if light_bg else "rgba(0,0,0,0.18)"
    sheen_top = "0.14" if not light_bg else "0.30"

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
      {bg_grad_stops}
    </linearGradient>
    <linearGradient id="sq-rim" x1="100" y1="100" x2="924" y2="924" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="{rim_top}"/>
      <stop offset="45%" stop-color="#FFFFFF" stop-opacity="{rim_mid}"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="{rim_bot}"/>
    </linearGradient>
    <linearGradient id="sq-top-sheen" x1="0" y1="100" x2="0" y2="300" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="{sheen_top}"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>
    {defs_extra}
  </defs>

  <!-- Squircle body with ambient downward shadow -->
  <g filter="url(#sq-shadow)">
    <path d="{SQUIRCLE_PATH}" fill="url(#bg-grad)"/>
  </g>

  <!-- Clipped interior layers -->
  <g clip-path="url(#sq-clip)">
    {extra_bg_markup}
    {fg_markup}
    <!-- Subtle top glass sheen -->
    <rect x="100" y="100" width="824" height="200" fill="url(#sq-top-sheen)"/>
    <!-- Crisp 3px inner frosted glass specular rim -->
    <path d="{SQUIRCLE_PATH}" fill="none" stroke="url(#sq-rim)" stroke-width="6"/>
  </g>

  <!-- Delicate 1px outer hairline border for crispness on any dock -->
  <path d="{SQUIRCLE_PATH}" fill="none" stroke="{outer_border}" stroke-width="1.5"/>
</svg>
'''


def build_folio():
    """
    1. Folio (Files):
    Cool-mist background + sculpted layered translucent architectural folio /
    stacked glass document sleeves in Arctic Teal-to-Cerulean with a top-right
    index tab, peeking frosted-white document card, and luminous front glass
    pocket with a centered pill grip notch.
    """
    # Back sleeve with clean rounded top-right index tab (x=220..804, y=268..748)
    back_path = (
        "M 264,316 L 526,316 "
        "C 554,316 568,306 582,288 "
        "C 596,270 612,262 638,262 "
        "L 758,262 "
        "C 783,262 804,283 804,308 "
        "L 804,704 "
        "C 804,729 783,750 758,750 "
        "L 264,750 "
        "C 239,750 218,729 218,704 "
        "L 218,362 "
        "C 218,337 239,316 264,316 Z"
    )

    # Front luminous teal-cyan frosted glass pocket with centered pill grip notch
    front_path = (
        "M 260,420 L 434,420 "
        "C 448,420 456,426 462,436 "
        "C 472,452 486,460 512,460 "
        "C 538,460 552,452 562,436 "
        "C 568,426 576,420 590,420 "
        "L 764,420 "
        "C 786,420 804,438 804,460 "
        "L 804,704 "
        "C 804,729 783,750 758,750 "
        "L 264,750 "
        "C 239,750 218,729 218,704 "
        "L 218,460 "
        "C 218,438 236,420 260,420 Z"
    )

    defs = f'''
    <clipPath id="folio-back-clip"><path d="{back_path}"/></clipPath>
    <clipPath id="folio-front-clip"><path d="{front_path}"/></clipPath>
    <filter id="folio-shadow" x="-15%" y="-15%" width="130%" height="140%">
      <feDropShadow dx="0" dy="18" stdDeviation="22" flood-color="#0369A1" flood-opacity="0.22"/>
      <feDropShadow dx="0" dy="4" stdDeviation="6" flood-color="#0F766E" flood-opacity="0.10"/>
    </filter>
    <filter id="doc-shadow" x="-12%" y="-18%" width="124%" height="136%">
      <feDropShadow dx="0" dy="-4" stdDeviation="10" flood-color="#0F172A" flood-opacity="0.14"/>
    </filter>
    <filter id="pocket-shadow" x="-10%" y="-18%" width="120%" height="136%">
      <feDropShadow dx="0" dy="-8" stdDeviation="14" flood-color="#0369A1" flood-opacity="0.22"/>
    </filter>
    <linearGradient id="back-sleeve-grad" x1="218" y1="262" x2="804" y2="750" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#14B8A6"/>
      <stop offset="100%" stop-color="#0284C7"/>
    </linearGradient>
    <linearGradient id="doc-card-grad" x1="512" y1="344" x2="512" y2="660" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.98"/>
      <stop offset="100%" stop-color="#E0F2FE" stop-opacity="0.90"/>
    </linearGradient>
    <linearGradient id="front-pocket-grad" x1="218" y1="420" x2="804" y2="750" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#2DD4BF" stop-opacity="0.88"/>
      <stop offset="52%" stop-color="#0EA5E9" stop-opacity="0.86"/>
      <stop offset="100%" stop-color="#0284C7" stop-opacity="0.92"/>
    </linearGradient>
    <linearGradient id="pocket-sheen" x1="512" y1="420" x2="512" y2="570" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.46"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="glass-rim" x1="218" y1="420" x2="804" y2="750" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.92"/>
      <stop offset="48%" stop-color="#FFFFFF" stop-opacity="0.34"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0.14"/>
    </linearGradient>
    '''

    bg_stops = '''
      <stop offset="0%" stop-color="#F5F8FB"/>
      <stop offset="100%" stop-color="#E2E9F2"/>
    '''

    fg = f'''
    <!-- Back translucent glass sleeve with top-right index tab -->
    <g filter="url(#folio-shadow)">
      <path d="{back_path}" fill="url(#back-sleeve-grad)"/>
    </g>
    <g clip-path="url(#folio-back-clip)">
      <path d="{back_path}" fill="none" stroke="url(#glass-rim)" stroke-width="5"/>
    </g>

    <!-- Middle crisp frosted-white document card peeking cleanly above front pocket -->
    <g filter="url(#doc-shadow)">
      <rect x="262" y="346" width="500" height="340" rx="28" fill="url(#doc-card-grad)"/>
      <rect x="262" y="346" width="500" height="340" rx="28" fill="none" stroke="#FFFFFF" stroke-opacity="0.95" stroke-width="3"/>
      <!-- Subtle architectural document header bars -->
      <rect x="304" y="376" width="164" height="12" rx="6" fill="#0EA5E9" fill-opacity="0.28"/>
      <rect x="304" y="398" width="248" height="10" rx="5" fill="#64748B" fill-opacity="0.16"/>
    </g>

    <!-- Front luminous teal-cyan frosted glass pocket with centered grip notch -->
    <g filter="url(#pocket-shadow)">
      <path d="{front_path}" fill="url(#front-pocket-grad)"/>
    </g>
    <g clip-path="url(#folio-front-clip)">
      <rect x="218" y="420" width="586" height="150" fill="url(#pocket-sheen)"/>
      <path d="{front_path}" fill="none" stroke="url(#glass-rim)" stroke-width="6"/>
    </g>
    '''
    return wrap_svg("folio", defs, bg_stops, fg, light_bg=True)


def build_browser():
    """
    2. Browser (omarchy-browser):
    Deep ocean-to-cobalt gradient + sleek orbital frosted glass globe / horizon portal.
    Centered translucent frosted-glass sphere, two crisp intersecting frosted-white
    frosted glass elliptical orbital rings (+32 deg, -32 deg), and a glowing orbital node.
    Zero compass, zero needle, 0% browser logos.
    """
    # Compute exact node position on the +32° rotated ellipse (rx=290, ry=104) at angle t=-28°
    rx, ry = 290.0, 104.0
    rot = math.radians(-32.0)
    t = math.radians(-8.0)
    ex, ey = rx * math.cos(t), ry * math.sin(t)
    nx = 512.0 + ex * math.cos(rot) - ey * math.sin(rot)
    ny = 512.0 + ex * math.sin(rot) + ey * math.cos(rot)

    defs = '''
    <clipPath id="globe-clip">
      <circle cx="512" cy="512" r="244"/>
    </clipPath>
    <filter id="globe-shadow" x="-18%" y="-18%" width="136%" height="140%">
      <feDropShadow dx="0" dy="18" stdDeviation="24" flood-color="#0C1E5B" flood-opacity="0.42"/>
      <feDropShadow dx="0" dy="4" stdDeviation="6" flood-color="#081542" flood-opacity="0.18"/>
    </filter>
    <filter id="orbit-shadow" x="-18%" y="-18%" width="136%" height="140%">
      <feDropShadow dx="0" dy="10" stdDeviation="12" flood-color="#0B2266" flood-opacity="0.34"/>
    </filter>
    <filter id="node-glow" x="-60%" y="-60%" width="220%" height="220%">
      <feDropShadow dx="0" dy="0" stdDeviation="14" flood-color="#BAE6FD" flood-opacity="0.85"/>
      <feDropShadow dx="0" dy="6" stdDeviation="8" flood-color="#0C246B" flood-opacity="0.35"/>
    </filter>
    <radialGradient id="sphere-glass" cx="40%" cy="32%" r="68%">
      <stop offset="0%" stop-color="#E0F2FE" stop-opacity="0.52"/>
      <stop offset="48%" stop-color="#7DD3FC" stop-opacity="0.24"/>
      <stop offset="100%" stop-color="#1E3A8A" stop-opacity="0.20"/>
    </radialGradient>
    <linearGradient id="sphere-sheen" x1="512" y1="268" x2="512" y2="490" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.46"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="sphere-rim" x1="268" y1="268" x2="756" y2="756" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.88"/>
      <stop offset="45%" stop-color="#BAE6FD" stop-opacity="0.34"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0.16"/>
    </linearGradient>
    <linearGradient id="ring-front" x1="220" y1="360" x2="804" y2="660" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.96"/>
      <stop offset="50%" stop-color="#E0F2FE" stop-opacity="0.82"/>
      <stop offset="100%" stop-color="#BAE6FD" stop-opacity="0.62"/>
    </linearGradient>
    <linearGradient id="ring-back" x1="220" y1="640" x2="804" y2="380" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#E0F2FE" stop-opacity="0.78"/>
      <stop offset="50%" stop-color="#FFFFFF" stop-opacity="0.92"/>
      <stop offset="100%" stop-color="#BAE6FD" stop-opacity="0.54"/>
    </linearGradient>
    <radialGradient id="node-grad" cx="35%" cy="30%" r="70%">
      <stop offset="0%" stop-color="#FFFFFF"/>
      <stop offset="65%" stop-color="#E0F2FE"/>
      <stop offset="100%" stop-color="#7DD3FC"/>
    </radialGradient>
    '''

    bg_stops = '''
      <stop offset="0%" stop-color="#0EA5E9"/>
      <stop offset="55%" stop-color="#0284C7"/>
      <stop offset="100%" stop-color="#1E40AF"/>
    '''

    fg = f'''
    <!-- Centered translucent frosted glass sphere -->
    <g filter="url(#globe-shadow)">
      <circle cx="512" cy="512" r="244" fill="url(#sphere-glass)"/>
    </g>

    <!-- Subtle internal meridian & horizon arcs inside the glass sphere -->
    <g clip-path="url(#globe-clip)">
      <ellipse cx="512" cy="512" rx="116" ry="244" fill="none" stroke="#FFFFFF" stroke-opacity="0.20" stroke-width="5"/>
      <line x1="268" y1="512" x2="756" y2="512" stroke="#FFFFFF" stroke-opacity="0.20" stroke-width="5"/>
      <ellipse cx="512" cy="340" rx="190" ry="96" fill="url(#sphere-sheen)"/>
    </g>
    <circle cx="512" cy="512" r="242" fill="none" stroke="url(#sphere-rim)" stroke-width="4.5"/>

    <!-- Intersecting frosted glass elliptical orbital rings (+32° and -32°) -->
    <g filter="url(#orbit-shadow)">
      <!-- Ring A: tilted +32° -->
      <ellipse cx="512" cy="512" rx="290" ry="104" transform="rotate(32 512 512)"
               fill="none" stroke="url(#ring-back)" stroke-width="26"/>
      <ellipse cx="512" cy="512" rx="290" ry="104" transform="rotate(32 512 512)"
               fill="none" stroke="#FFFFFF" stroke-opacity="0.55" stroke-width="3.5"/>

      <!-- Ring B: tilted -32° (foreground orbit) -->
      <ellipse cx="512" cy="512" rx="290" ry="104" transform="rotate(-32 512 512)"
               fill="none" stroke="url(#ring-front)" stroke-width="28"/>
      <ellipse cx="512" cy="512" rx="290" ry="104" transform="rotate(-32 512 512)"
               fill="none" stroke="#FFFFFF" stroke-opacity="0.72" stroke-width="4"/>
    </g>

    <!-- Glowing frosted-white frosted glass orbital node -->
    <g filter="url(#node-glow)">
      <circle cx="{nx:.1f}" cy="{ny:.1f}" r="34" fill="url(#node-grad)"/>
      <circle cx="{nx:.1f}" cy="{ny:.1f}" r="32.5" fill="none" stroke="#FFFFFF" stroke-width="3.5"/>
    </g>
    '''
    return wrap_svg("browser", defs, bg_stops, fg, light_bg=False)


def build_terminal():
    """
    3. Terminal (omarchy-terminal):
    Deep obsidian-slate gradient (NO metallic silver bezel!) + floating frosted dark-glass
    inner terminal card holding a bold, razor-sharp luminous Emerald-Mint frosted glass
    prompt chevron (❯) paired with a clean frosted-white rounded pill cursor (▬).
    """
    # Sharp yet smoothly rounded geometric chevron (❯)
    chevron_path = (
        "M 314,392 "
        "C 324,381 341,381 352,391 "
        "L 462,492 "
        "C 474,503 474,521 462,532 "
        "L 352,633 "
        "C 341,643 324,643 314,632 "
        "C 304,621 305,604 316,594 "
        "L 405,512 "
        "L 316,430 "
        "C 305,420 304,403 314,392 Z"
    )

    defs = f'''
    <clipPath id="term-card-clip">
      <rect x="192" y="218" width="640" height="588" rx="68"/>
    </clipPath>
    <filter id="card-shadow" x="-14%" y="-14%" width="128%" height="134%">
      <feDropShadow dx="0" dy="16" stdDeviation="20" flood-color="#000000" flood-opacity="0.45"/>
    </filter>
    <filter id="prompt-glow" x="-25%" y="-25%" width="150%" height="150%">
      <feDropShadow dx="0" dy="0" stdDeviation="16" flood-color="#10B981" flood-opacity="0.42"/>
      <feDropShadow dx="0" dy="8" stdDeviation="10" flood-color="#000000" flood-opacity="0.38"/>
    </filter>
    <filter id="cursor-shadow" x="-20%" y="-40%" width="140%" height="200%">
      <feDropShadow dx="0" dy="8" stdDeviation="10" flood-color="#000000" flood-opacity="0.35"/>
    </filter>
    <linearGradient id="term-card-fill" x1="512" y1="218" x2="512" y2="806" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#334155" stop-opacity="0.54"/>
      <stop offset="100%" stop-color="#1E293B" stop-opacity="0.34"/>
    </linearGradient>
    <linearGradient id="term-card-sheen" x1="512" y1="218" x2="512" y2="390" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.12"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="term-card-rim" x1="192" y1="218" x2="832" y2="806" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.48"/>
      <stop offset="45%" stop-color="#94A3B8" stop-opacity="0.18"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0.10"/>
    </linearGradient>
    <linearGradient id="emerald-grad" x1="308" y1="384" x2="472" y2="640" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#6EE7B7"/>
      <stop offset="45%" stop-color="#34D399"/>
      <stop offset="100%" stop-color="#10B981"/>
    </linearGradient>
    <linearGradient id="emerald-rim" x1="308" y1="384" x2="472" y2="640" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.92"/>
      <stop offset="55%" stop-color="#A7F3D0" stop-opacity="0.40"/>
      <stop offset="100%" stop-color="#34D399" stop-opacity="0.18"/>
    </linearGradient>
    <linearGradient id="cursor-grad" x1="506" y1="590" x2="704" y2="636" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.96"/>
      <stop offset="100%" stop-color="#D1FAE5" stop-opacity="0.82"/>
    </linearGradient>
    '''

    bg_stops = '''
      <stop offset="0%" stop-color="#1E2430"/>
      <stop offset="100%" stop-color="#0E1117"/>
    '''

    fg = f'''
    <!-- Floating frosted dark-glass inner terminal card -->
    <g filter="url(#card-shadow)">
      <rect x="192" y="218" width="640" height="588" rx="68" fill="url(#term-card-fill)"/>
    </g>
    <g clip-path="url(#term-card-clip)">
      <rect x="192" y="218" width="640" height="172" fill="url(#term-card-sheen)"/>
      <rect x="192" y="218" width="640" height="588" rx="68" fill="none" stroke="url(#term-card-rim)" stroke-width="5"/>
    </g>

    <!-- Luminous Emerald-Mint frosted glass prompt chevron (❯) -->
    <g filter="url(#prompt-glow)">
      <path d="{chevron_path}" fill="url(#emerald-grad)"/>
      <path d="{chevron_path}" fill="none" stroke="url(#emerald-rim)" stroke-width="3.5"/>
    </g>

    <!-- Clean frosted-white rounded pill cursor (▬) -->
    <g filter="url(#cursor-shadow)">
      <rect x="506" y="590" width="198" height="46" rx="23" fill="url(#cursor-grad)"/>
      <rect x="507.5" y="591.5" width="195" height="43" rx="21.5" fill="none" stroke="#FFFFFF" stroke-opacity="0.85" stroke-width="3"/>
    </g>
    '''
    return wrap_svg("terminal", defs, bg_stops, fg, light_bg=False)


def build_agent():
    """
    4. AI Agent (omarchy-agent):
    Calm midnight-indigo gradient + dual overlapping frosted glass optical prism lenses:
    - Back: glowing cyan-to-violet translucent rounded-diamond lens
    - Front: crisp frosted-white-to-ice-blue faceted four-point spark/aperture
    - Center: luminous glass focal point
    """
    # Four-point optical spark / aperture path centered at (512, 512), outer radius 264, inner waist 78
    spark_path = (
        "M 512,248 "
        "C 526,386 544,442 586,474 "
        "C 628,504 682,506 776,512 "
        "C 682,518 628,520 586,550 "
        "C 544,582 526,638 512,776 "
        "C 498,638 480,582 438,550 "
        "C 396,520 342,518 248,512 "
        "C 342,506 396,504 438,474 "
        "C 480,442 498,386 512,248 Z"
    )
    # Subtle top-left faceted glass plane on spark
    spark_facet = (
        "M 512,248 "
        "C 526,386 544,442 586,474 "
        "L 512,512 "
        "L 248,512 "
        "C 342,506 396,504 438,474 "
        "C 480,442 498,386 512,248 Z"
    )

    defs = f'''
    <filter id="prism-back-shadow" x="-22%" y="-22%" width="144%" height="144%">
      <feDropShadow dx="0" dy="16" stdDeviation="24" flood-color="#05081A" flood-opacity="0.52"/>
    </filter>
    <filter id="spark-shadow" x="-20%" y="-20%" width="140%" height="140%">
      <feDropShadow dx="0" dy="12" stdDeviation="16" flood-color="#0B1033" flood-opacity="0.46"/>
    </filter>
    <filter id="core-glow" x="-80%" y="-80%" width="260%" height="260%">
      <feDropShadow dx="0" dy="0" stdDeviation="12" flood-color="#38BDF8" flood-opacity="0.90"/>
    </filter>
    <radialGradient id="agent-aura" cx="50%" cy="50%" r="48%">
      <stop offset="0%" stop-color="#6366F1" stop-opacity="0.34"/>
      <stop offset="60%" stop-color="#38BDF8" stop-opacity="0.12"/>
      <stop offset="100%" stop-color="#1E2246" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="diamond-grad" x1="322" y1="322" x2="702" y2="702" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#38BDF8" stop-opacity="0.78"/>
      <stop offset="52%" stop-color="#6366F1" stop-opacity="0.72"/>
      <stop offset="100%" stop-color="#818CF8" stop-opacity="0.68"/>
    </linearGradient>
    <linearGradient id="diamond-rim" x1="322" y1="322" x2="702" y2="702" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.88"/>
      <stop offset="48%" stop-color="#BAE6FD" stop-opacity="0.38"/>
      <stop offset="100%" stop-color="#C7D2FE" stop-opacity="0.22"/>
    </linearGradient>
    <linearGradient id="spark-grad" x1="320" y1="260" x2="704" y2="764" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.98"/>
      <stop offset="55%" stop-color="#EFF6FF" stop-opacity="0.92"/>
      <stop offset="100%" stop-color="#BFDBFE" stop-opacity="0.84"/>
    </linearGradient>
    <linearGradient id="spark-rim" x1="280" y1="260" x2="740" y2="760" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.98"/>
      <stop offset="50%" stop-color="#E0F2FE" stop-opacity="0.50"/>
      <stop offset="100%" stop-color="#93C5FD" stop-opacity="0.25"/>
    </linearGradient>
    <radialGradient id="focal-grad" cx="38%" cy="35%" r="65%">
      <stop offset="0%" stop-color="#FFFFFF"/>
      <stop offset="55%" stop-color="#7DD3FC"/>
      <stop offset="100%" stop-color="#6366F1"/>
    </radialGradient>
    '''

    bg_stops = '''
      <stop offset="0%" stop-color="#1E2246"/>
      <stop offset="100%" stop-color="#0E1128"/>
    '''

    extra_bg = '<circle cx="512" cy="512" r="370" fill="url(#agent-aura)"/>'

    fg = f'''
    <!-- Back translucent cyan-to-violet rounded-diamond optical lens -->
    <g filter="url(#prism-back-shadow)" transform="rotate(45 512 512)">
      <rect x="334" y="334" width="356" height="356" rx="76" fill="url(#diamond-grad)"/>
      <rect x="336" y="336" width="352" height="352" rx="74" fill="none" stroke="url(#diamond-rim)" stroke-width="4.5"/>
    </g>

    <!-- Front frosted-white faceted four-point frosted glass spark / aperture -->
    <g filter="url(#spark-shadow)">
      <path d="{spark_path}" fill="url(#spark-grad)"/>
      <path d="{spark_facet}" fill="#FFFFFF" fill-opacity="0.34"/>
      <path d="{spark_path}" fill="none" stroke="url(#spark-rim)" stroke-width="3.5"/>
    </g>

    <!-- Luminous center focal point -->
    <g filter="url(#core-glow)">
      <circle cx="512" cy="512" r="32" fill="url(#focal-grad)"/>
      <circle cx="512" cy="512" r="30.5" fill="none" stroke="#FFFFFF" stroke-opacity="0.95" stroke-width="3"/>
    </g>
    '''
    return wrap_svg("agent", defs, bg_stops, fg, light_bg=False, extra_bg_markup=extra_bg)


def build_calc():
    """
    5. Calculator (omacalc):
    Clean cool-porcelain gradient + bold symmetrical 2x2 tactile frosted glass operator tiles:
    - Top-left (+), top-right (-), bottom-left (x): frosted-white-to-cool-silver glass tiles
      with deep-slate (#334155) geometric symbols
    - Bottom-right (=): vibrant Cobalt-Blue frosted glass tile with pure-white (=) symbol
    Zero dark-graphite + orange column overlap!
    """
    # 2x2 grid: tile=254, gap=36 => total=544, start=240
    t = 254
    g = 36
    x1, x2 = 240, 240 + t + g  # 240, 530
    y1, y2 = 240, 240 + t + g  # 240, 530
    c1, c2 = x1 + t / 2, x2 + t / 2  # 367, 657

    defs = '''
    <filter id="tile-shadow" x="-16%" y="-14%" width="132%" height="138%">
      <feDropShadow dx="0" dy="12" stdDeviation="14" flood-color="#0F172A" flood-opacity="0.11"/>
      <feDropShadow dx="0" dy="3" stdDeviation="4" flood-color="#0F172A" flood-opacity="0.06"/>
    </filter>
    <filter id="eq-shadow" x="-18%" y="-14%" width="136%" height="140%">
      <feDropShadow dx="0" dy="14" stdDeviation="16" flood-color="#1D4ED8" flood-opacity="0.34"/>
      <feDropShadow dx="0" dy="4" stdDeviation="5" flood-color="#1E3A8A" flood-opacity="0.16"/>
    </filter>
    <linearGradient id="white-tile" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#FFFFFF"/>
      <stop offset="100%" stop-color="#E2E8F0"/>
    </linearGradient>
    <linearGradient id="white-tile-rim" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.98"/>
      <stop offset="50%" stop-color="#FFFFFF" stop-opacity="0.55"/>
      <stop offset="100%" stop-color="#CBD5E1" stop-opacity="0.35"/>
    </linearGradient>
    <linearGradient id="cobalt-tile" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#3B82F6"/>
      <stop offset="100%" stop-color="#1D4ED8"/>
    </linearGradient>
    <linearGradient id="cobalt-sheen" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.34"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="cobalt-rim" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.88"/>
      <stop offset="50%" stop-color="#93C5FD" stop-opacity="0.36"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0.16"/>
    </linearGradient>
    '''

    bg_stops = '''
      <stop offset="0%" stop-color="#EEF2F8"/>
      <stop offset="100%" stop-color="#D8E0EC"/>
    '''

    def frosted_tile(x, y):
        return f'''
      <g filter="url(#tile-shadow)">
        <rect x="{x}" y="{y}" width="{t}" height="{t}" rx="60" fill="url(#white-tile)"/>
        <rect x="{x+2}" y="{y+2}" width="{t-4}" height="{t-4}" rx="58" fill="none" stroke="url(#white-tile-rim)" stroke-width="4"/>
        <rect x="{x}" y="{y}" width="{t}" height="{t}" rx="60" fill="none" stroke="rgba(15,23,42,0.06)" stroke-width="1.5"/>
      </g>'''

    arm = 48
    x_arm = 36

    fg = f'''
    <!-- Top-left (+), Top-right (−), Bottom-left (×) frosted glass tiles -->
    {frosted_tile(x1, y1)}
    {frosted_tile(x2, y1)}
    {frosted_tile(x1, y2)}

    <!-- Bottom-right (=) vibrant Cobalt-Blue frosted glass tile -->
    <g filter="url(#eq-shadow)">
      <rect x="{x2}" y="{y2}" width="{t}" height="{t}" rx="60" fill="url(#cobalt-tile)"/>
      <rect x="{x2+16}" y="{y2+10}" width="{t-32}" height="96" rx="44" fill="url(#cobalt-sheen)"/>
      <rect x="{x2+2}" y="{y2+2}" width="{t-4}" height="{t-4}" rx="58" fill="none" stroke="url(#cobalt-rim)" stroke-width="4"/>
    </g>

    <!-- Crisp geometric deep-slate operator glyphs (+, −, ×) -->
    <g stroke="#334155" stroke-width="24" stroke-linecap="round">
      <!-- + -->
      <line x1="{c1 - arm:.0f}" y1="{c1:.0f}" x2="{c1 + arm:.0f}" y2="{c1:.0f}"/>
      <line x1="{c1:.0f}" y1="{c1 - arm:.0f}" x2="{c1:.0f}" y2="{c1 + arm:.0f}"/>
      <!-- − -->
      <line x1="{c2 - arm:.0f}" y1="{c1:.0f}" x2="{c2 + arm:.0f}" y2="{c1:.0f}"/>
      <!-- × -->
      <line x1="{c1 - x_arm:.0f}" y1="{c2 - x_arm:.0f}" x2="{c1 + x_arm:.0f}" y2="{c2 + x_arm:.0f}"/>
      <line x1="{c1 + x_arm:.0f}" y1="{c2 - x_arm:.0f}" x2="{c1 - x_arm:.0f}" y2="{c2 + x_arm:.0f}"/>
    </g>

    <!-- Bold pure-white (=) glyph on Cobalt tile -->
    <g stroke="#FFFFFF" stroke-width="24" stroke-linecap="round">
      <line x1="{c2 - arm:.0f}" y1="{c2 - 22:.0f}" x2="{c2 + arm:.0f}" y2="{c2 - 22:.0f}"/>
      <line x1="{c2 - arm:.0f}" y1="{c2 + 22:.0f}" x2="{c2 + arm:.0f}" y2="{c2 + 22:.0f}"/>
    </g>
    '''
    return wrap_svg("calc", defs, bg_stops, fg, light_bg=True)


def build_write():
    """
    6. Omawrite (Notes / Writer):
    Warm editorial alabaster gradient + vertical glossy Terracotta-Coral frosted glass
    spine/bookmark along the left edge (NO yellow top header!), 3 calm softly rounded
    translucent slate-glass editorial text lines, and a crisp minimal frosted-slate &
    terracotta-coral geometric fountain-pen nib floating cleanly in the lower-right.
    """
    # Fountain pen nib drawn upright around (0,0) then rotated -38° and placed at (676, 650)
    # Tip at (0, -112), shoulders at (±66, 12), base at (±38, 86), collar below at y=86..120
    nib_body = (
        "M 0,-112 "
        "C 18,-68 58,-28 66,14 "
        "C 70,36 52,66 40,86 "
        "L -40,86 "
        "C -52,66 -70,36 -66,14 "
        "C -58,-28 -18,-68 0,-112 Z"
    )
    nib_highlight = (
        "M 0,-112 "
        "C -18,-68 -58,-28 -66,14 "
        "C -70,36 -52,66 -40,86 "
        "L 0,86 Z"
    )

    defs = '''
    <filter id="spine-shadow" x="-10%" y="-5%" width="145%" height="110%">
      <feDropShadow dx="10" dy="0" stdDeviation="14" flood-color="#9A3412" flood-opacity="0.20"/>
    </filter>
    <filter id="nib-shadow" x="-30%" y="-25%" width="160%" height="160%">
      <feDropShadow dx="0" dy="14" stdDeviation="16" flood-color="#1E293B" flood-opacity="0.26"/>
      <feDropShadow dx="0" dy="4" stdDeviation="5" flood-color="#0F172A" flood-opacity="0.12"/>
    </filter>
    <linearGradient id="spine-grad" x1="100" y1="100" x2="262" y2="924" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#F47264"/>
      <stop offset="100%" stop-color="#DC4C3E"/>
    </linearGradient>
    <linearGradient id="spine-sheen" x1="100" y1="100" x2="262" y2="100" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.28"/>
      <stop offset="65%" stop-color="#FFFFFF" stop-opacity="0.06"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0.32"/>
    </linearGradient>
    <linearGradient id="line-glass" x1="330" y1="0" x2="770" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#475569" stop-opacity="0.30"/>
      <stop offset="100%" stop-color="#64748B" stop-opacity="0.18"/>
    </linearGradient>
    <linearGradient id="nib-grad" x1="-66" y1="-112" x2="66" y2="86" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#475569" stop-opacity="0.94"/>
      <stop offset="100%" stop-color="#1E293B" stop-opacity="0.96"/>
    </linearGradient>
    <linearGradient id="nib-collar" x1="-44" y1="86" x2="44" y2="122" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#F47264"/>
      <stop offset="100%" stop-color="#DC4C3E"/>
    </linearGradient>
    <linearGradient id="nib-rim" x1="-66" y1="-112" x2="66" y2="120" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.86"/>
      <stop offset="50%" stop-color="#FFFFFF" stop-opacity="0.30"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0.14"/>
    </linearGradient>
    '''

    bg_stops = '''
      <stop offset="0%" stop-color="#FCFBF7"/>
      <stop offset="100%" stop-color="#EFECE3"/>
    '''

    fg = f'''
    <!-- Vertical Terracotta-Coral frosted glass spine/bookmark along left edge -->
    <g filter="url(#spine-shadow)">
      <rect x="100" y="100" width="162" height="824" fill="url(#spine-grad)"/>
      <rect x="100" y="100" width="162" height="824" fill="url(#spine-sheen)"/>
      <line x1="259" y1="100" x2="259" y2="924" stroke="#FFFFFF" stroke-opacity="0.62" stroke-width="3.5"/>
    </g>

    <!-- 3 calm, softly rounded translucent slate-glass editorial text lines -->
    <g>
      <rect x="332" y="308" width="444" height="24" rx="12" fill="url(#line-glass)"/>
      <rect x="332" y="308" width="444" height="24" rx="12" fill="none" stroke="#FFFFFF" stroke-opacity="0.60" stroke-width="1.5"/>

      <rect x="332" y="394" width="382" height="24" rx="12" fill="url(#line-glass)"/>
      <rect x="332" y="394" width="382" height="24" rx="12" fill="none" stroke="#FFFFFF" stroke-opacity="0.60" stroke-width="1.5"/>

      <rect x="332" y="480" width="276" height="24" rx="12" fill="url(#line-glass)"/>
      <rect x="332" y="480" width="276" height="24" rx="12" fill="none" stroke="#FFFFFF" stroke-opacity="0.60" stroke-width="1.5"/>
    </g>

    <!-- Minimal frosted-slate & terracotta-coral geometric fountain-pen nib (lower-right) -->
    <g filter="url(#nib-shadow)" transform="translate(658, 650) rotate(-36) scale(1.12)">
      <path d="{nib_body}" fill="url(#nib-grad)"/>
      <path d="{nib_highlight}" fill="#FFFFFF" fill-opacity="0.16"/>
      <path d="{nib_body}" fill="none" stroke="url(#nib-rim)" stroke-width="3.5"/>
      <!-- Precision nib slit & breather hole -->
      <line x1="0" y1="-108" x2="0" y2="-4" stroke="#FCFBF7" stroke-opacity="0.88" stroke-width="5" stroke-linecap="round"/>
      <circle cx="0" cy="-2" r="14" fill="#FCFBF7" fill-opacity="0.94"/>
      <circle cx="0" cy="-2" r="14" fill="none" stroke="#F47264" stroke-opacity="0.65" stroke-width="3"/>
      <!-- Terracotta-coral frosted glass collar -->
      <rect x="-44" y="84" width="88" height="36" rx="14" fill="url(#nib-collar)"/>
      <rect x="-42.5" y="85.5" width="85" height="33" rx="12.5" fill="none" stroke="#FFFFFF" stroke-opacity="0.72" stroke-width="3"/>
    </g>
    '''
    return wrap_svg("write", defs, bg_stops, fg, light_bg=True)


def build_music():
    """
    7. cliamp (Music):
    Warm Sunset-Amber to Magenta-Rose gradient (#FB923C -> #EC4899) +
    sculpted 5-bar translucent frosted-white frosted glass acoustic waveform
    floating over a subtle frosted circular resonance ring. Zero eighth-note!
    """
    # 5 symmetrical harmonic vertical glass pills centered at y=512
    bar_w = 66
    bar_gap = 34
    heights = [176, 336, 468, 336, 176]
    total_w = 5 * bar_w + 4 * bar_gap  # 466
    x0 = (1024 - total_w) / 2  # 279

    bars_markup = []
    for i, h in enumerate(heights):
        bx = x0 + i * (bar_w + bar_gap)
        by = 512 - h / 2
        bars_markup.append(f'''
      <rect x="{bx:.1f}" y="{by:.1f}" width="{bar_w}" height="{h}" rx="{bar_w/2:.1f}" fill="url(#bar-grad)"/>
      <rect x="{bx+8:.1f}" y="{by+6:.1f}" width="{bar_w-16}" height="{min(h*0.42, 120):.1f}" rx="{(bar_w-16)/2:.1f}" fill="url(#bar-sheen)"/>
      <rect x="{bx+1.75:.1f}" y="{by+1.75:.1f}" width="{bar_w-3.5:.1f}" height="{h-3.5:.1f}" rx="{(bar_w-3.5)/2:.1f}" fill="none" stroke="url(#bar-rim)" stroke-width="3.5"/>''')

    defs = '''
    <filter id="wave-shadow" x="-18%" y="-15%" width="136%" height="136%">
      <feDropShadow dx="0" dy="16" stdDeviation="20" flood-color="#9D174D" flood-opacity="0.34"/>
      <feDropShadow dx="0" dy="4" stdDeviation="6" flood-color="#831843" flood-opacity="0.16"/>
    </filter>
    <linearGradient id="ring-res" x1="220" y1="220" x2="804" y2="804" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.42"/>
      <stop offset="50%" stop-color="#FFFFFF" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0.28"/>
    </linearGradient>
    <linearGradient id="bar-grad" x1="512" y1="278" x2="512" y2="746" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.97"/>
      <stop offset="55%" stop-color="#FFF1F2" stop-opacity="0.90"/>
      <stop offset="100%" stop-color="#FFE4E6" stop-opacity="0.80"/>
    </linearGradient>
    <linearGradient id="bar-sheen" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.58"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="bar-rim" x1="279" y1="278" x2="745" y2="746" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.98"/>
      <stop offset="48%" stop-color="#FFFFFF" stop-opacity="0.46"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0.22"/>
    </linearGradient>
    '''

    bg_stops = '''
      <stop offset="0%" stop-color="#FB923C"/>
      <stop offset="52%" stop-color="#F45B7A"/>
      <stop offset="100%" stop-color="#EC4899"/>
    '''

    fg = f'''
    <!-- Subtle translucent frosted circular resonance ring -->
    <circle cx="512" cy="512" r="286" fill="none" stroke="url(#ring-res)" stroke-width="18"/>
    <circle cx="512" cy="512" r="218" fill="none" stroke="#FFFFFF" stroke-opacity="0.14" stroke-width="6"/>

    <!-- Sculpted 5-bar translucent frosted-white frosted glass acoustic waveform -->
    <g filter="url(#wave-shadow)">
      {"".join(bars_markup)}
    </g>
    '''
    return wrap_svg("music", defs, bg_stops, fg, light_bg=False)


def build_games():
    """
    8. Game Vibes (omarchy-game-vibes):
    Rich Electric Violet-to-Indigo gradient (#7C3AED -> #4338CA) + clean, symmetrical,
    strictly front-facing frosted-white frosted glass minimalist gamepad with an extra
    translucent inner glass contour layer, crisp + D-pad on left, 4 diamond dots on right.
    """
    ctrl_path = (
        "M 370,342 "
        "L 654,342 "
        "C 730,342 778,390 794,472 "
        "L 812,570 "
        "C 822,632 790,692 734,698 "
        "C 692,703 654,676 630,634 "
        "L 609,596 "
        "C 596,572 576,562 548,562 "
        "L 476,562 "
        "C 448,562 428,572 415,596 "
        "L 394,634 "
        "C 370,676 332,703 290,698 "
        "C 234,692 202,632 212,570 "
        "L 230,472 "
        "C 246,390 294,342 370,342 Z"
    )
    # Subtle inner glass contour bridge for added dimensional frosted glass depth
    inner_contour = (
        "M 382,366 "
        "L 642,366 "
        "C 706,366 748,406 762,474 "
        "L 776,554 "
        "C 782,592 762,626 728,632 "
        "C 698,636 672,616 654,586 "
        "L 636,554 "
        "C 620,528 598,518 566,518 "
        "L 458,518 "
        "C 426,518 404,528 388,554 "
        "L 370,586 "
        "C 352,616 326,636 296,632 "
        "C 262,626 242,592 248,554 "
        "L 262,474 "
        "C 276,406 318,366 382,366 Z"
    )

    dx, dy = 362, 462
    rx, ry = 662, 462
    d_off = 40

    defs = f'''
    <clipPath id="ctrl-clip"><path d="{ctrl_path}"/></clipPath>
    <filter id="ctrl-shadow" x="-15%" y="-15%" width="130%" height="140%">
      <feDropShadow dx="0" dy="18" stdDeviation="22" flood-color="#1E105E" flood-opacity="0.42"/>
      <feDropShadow dx="0" dy="4" stdDeviation="6" flood-color="#140B42" flood-opacity="0.18"/>
    </filter>
    <linearGradient id="ctrl-grad" x1="512" y1="342" x2="512" y2="700" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.96"/>
      <stop offset="55%" stop-color="#F3F0FF" stop-opacity="0.90"/>
      <stop offset="100%" stop-color="#DDD6FE" stop-opacity="0.82"/>
    </linearGradient>
    <linearGradient id="ctrl-inner" x1="512" y1="366" x2="512" y2="634" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.52"/>
      <stop offset="100%" stop-color="#C4B5FD" stop-opacity="0.14"/>
    </linearGradient>
    <linearGradient id="ctrl-sheen" x1="512" y1="342" x2="512" y2="478" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.58"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="ctrl-rim" x1="212" y1="342" x2="812" y2="700" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.95"/>
      <stop offset="48%" stop-color="#FFFFFF" stop-opacity="0.38"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0.18"/>
    </linearGradient>
    <linearGradient id="pad-recess" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#5B21B6" stop-opacity="0.88"/>
      <stop offset="100%" stop-color="#4F46E5" stop-opacity="0.76"/>
    </linearGradient>
    '''

    bg_stops = '''
      <stop offset="0%" stop-color="#7C3AED"/>
      <stop offset="55%" stop-color="#5B21B6"/>
      <stop offset="100%" stop-color="#4338CA"/>
    '''

    fg = f'''
    <g filter="url(#ctrl-shadow)">
      <path d="{ctrl_path}" fill="url(#ctrl-grad)"/>
    </g>
    <g clip-path="url(#ctrl-clip)">
      <path d="{inner_contour}" fill="url(#ctrl-inner)" stroke="#FFFFFF" stroke-opacity="0.55" stroke-width="2.5"/>
      <rect x="200" y="342" width="624" height="136" fill="url(#ctrl-sheen)"/>
      <path d="{ctrl_path}" fill="none" stroke="url(#ctrl-rim)" stroke-width="6.5"/>
    </g>

    <!-- Minimal recessed glass + D-pad (left) -->
    <g>
      <rect x="{dx - 49}" y="{dy - 16}" width="98" height="32" rx="12" fill="url(#pad-recess)"/>
      <rect x="{dx - 16}" y="{dy - 49}" width="32" height="98" rx="12" fill="url(#pad-recess)"/>
    </g>

    <!-- 4 crisp circular glass dots in a diamond (right) -->
    <g fill="url(#pad-recess)" stroke="#FFFFFF" stroke-opacity="0.50" stroke-width="2">
      <circle cx="{rx}" cy="{ry - d_off}" r="18"/>
      <circle cx="{rx}" cy="{ry + d_off}" r="18"/>
      <circle cx="{rx - d_off}" cy="{ry}" r="18"/>
      <circle cx="{rx + d_off}" cy="{ry}" r="18"/>
    </g>
    '''
    return wrap_svg("games", defs, bg_stops, fg, light_bg=False)


BUILDERS = {
    "folio": build_folio,
    "browser": build_browser,
    "terminal": build_terminal,
    "agent": build_agent,
    "calc": build_calc,
    "write": build_write,
    "music": build_music,
    "games": build_games,
}


def main():
    total = 0
    for key, builder in BUILDERS.items():
        svg = builder()
        ET.fromstring(svg.encode("utf-8"))
        for alias in ALIASES[key]:
            path = os.path.join(OUT_DIR, f"{alias}.svg")
            with open(path, "w", encoding="utf-8") as f:
                f.write(svg)
            total += 1
    print(f"Generated and XML-validated {total} pure vector SVGs in {OUT_DIR}")
    for key in BUILDERS:
        primary = ALIASES[key][0]
        sz = os.path.getsize(os.path.join(OUT_DIR, f"{primary}.svg"))
        print(f"  {primary}.svg: {sz:,} bytes")


if __name__ == "__main__":
    main()
