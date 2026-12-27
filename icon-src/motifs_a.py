#!/usr/bin/env python3
"""Lucent frosted-glass icon motifs — Part A: Dock 8 (glass), Browsers, Terminals, Editors, AI & Agents."""
import math
from glass_core import wrap_svg


def _poly(cx, cy, r, sides, rot_deg=-90):
    pts = []
    for i in range(sides):
        a = math.radians(rot_deg + i * 360.0 / sides)
        pts.append(f"{cx + r * math.cos(a):.1f},{cy + r * math.sin(a):.1f}")
    return "M " + " L ".join(pts) + " Z"


def _star(cx, cy, r_out, r_in, points, rot_deg=-90):
    pts = []
    for i in range(points * 2):
        r = r_out if i % 2 == 0 else r_in
        a = math.radians(rot_deg + i * 180.0 / points)
        pts.append(f"{cx + r * math.cos(a):.1f},{cy + r * math.sin(a):.1f}")
    return "M " + " L ".join(pts) + " Z"


# ---------------------------------------------------------------------------
# DOCK 8 (used for lucent-glass; lucent/ uses v3 builders verbatim)
# ---------------------------------------------------------------------------

def m_dock_folio(t):
    back = (
        "M 264,316 L 526,316 C 554,316 568,306 582,288 C 596,270 612,262 638,262 "
        "L 758,262 C 783,262 804,283 804,308 L 804,704 C 804,729 783,750 758,750 "
        "L 264,750 C 239,750 218,729 218,704 L 218,362 C 218,337 239,316 264,316 Z"
    )
    front = (
        "M 260,420 L 434,420 C 448,420 456,426 462,436 C 472,452 486,460 512,460 "
        "C 538,460 552,452 562,436 C 568,426 576,420 590,420 L 764,420 "
        "C 786,420 804,438 804,460 L 804,704 C 804,729 783,750 758,750 "
        "L 264,750 C 239,750 218,729 218,704 L 218,460 C 218,438 236,420 260,420 Z"
    )
    fg = f'''
    <g filter="url(#fg-shadow)">
      <path d="{back}" fill="url(#g-accent-soft)" stroke="url(#g-rim)" stroke-width="5"/>
    </g>
    <g filter="url(#sub-shadow)">
      <rect x="262" y="346" width="500" height="330" rx="28" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="3.5"/>
      <rect x="304" y="376" width="164" height="12" rx="6" fill="url(#g-accent)" fill-opacity="0.55"/>
    </g>
    <g filter="url(#fg-shadow)">
      <path d="{front}" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="5.5"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_dock_browser(t):
    fg = '''
    <g filter="url(#fg-shadow)">
      <circle cx="512" cy="512" r="218" fill="url(#g-accent-soft)" stroke="url(#g-rim)" stroke-width="5.5"/>
    </g>
    <g transform="rotate(32 512 512)">
      <ellipse cx="512" cy="512" rx="292" ry="104" fill="none" stroke="url(#g-frost)" stroke-width="24"/>
    </g>
    <g transform="rotate(-32 512 512)" filter="url(#sub-shadow)">
      <ellipse cx="512" cy="512" rx="292" ry="104" fill="none" stroke="url(#g-accent)" stroke-width="26"/>
    </g>
    <circle cx="728" cy="396" r="34" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="4"/>
    <circle cx="512" cy="512" r="78" fill="url(#g-frost-soft)" stroke="url(#g-rim)" stroke-width="4"/>
    '''
    return wrap_svg(t, fg)


def m_dock_terminal(t):
    fg = '''
    <g filter="url(#fg-shadow)">
      <rect x="218" y="256" width="588" height="512" rx="76" fill="url(#g-card)" stroke="url(#g-rim)" stroke-width="5"/>
    </g>
    <g filter="url(#sub-shadow)">
      <path d="M 332,394 L 466,512 L 332,630" fill="none" stroke="url(#g-accent)" stroke-width="48" stroke-linecap="round" stroke-linejoin="round"/>
      <rect x="514" y="590" width="178" height="44" rx="22" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="3"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_dock_agent(t):
    fg = '''
    <g filter="url(#fg-shadow)">
      <circle cx="436" cy="488" r="188" fill="url(#g-accent-soft)" stroke="url(#g-rim)" stroke-width="5.5"/>
    </g>
    <g filter="url(#fg-shadow)">
      <circle cx="588" cy="536" r="188" fill="url(#g-frost)" fill-opacity="0.82" stroke="url(#g-rim)" stroke-width="5.5"/>
    </g>
    <circle cx="512" cy="512" r="54" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="4"/>
    '''
    return wrap_svg(t, fg)


def m_dock_calc(t):
    fg = '''
    <g filter="url(#sub-shadow)">
      <rect x="224" y="224" width="266" height="266" rx="58" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="4.5"/>
      <rect x="534" y="224" width="266" height="266" rx="58" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="4.5"/>
      <rect x="224" y="534" width="266" height="266" rx="58" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="4.5"/>
      <rect x="534" y="534" width="266" height="266" rx="58" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="5"/>
    </g>
    <g fill="url(#g-card)">
      <rect x="304" y="344" width="106" height="26" rx="13"/>
      <rect x="344" y="304" width="26" height="106" rx="13"/>
      <rect x="614" y="344" width="106" height="26" rx="13"/>
      <g transform="rotate(45 357 667)">
        <rect x="304" y="654" width="106" height="26" rx="13"/>
        <rect x="344" y="614" width="26" height="106" rx="13"/>
      </g>
      <rect x="614" y="632" width="106" height="26" rx="13"/>
      <rect x="614" y="676" width="106" height="26" rx="13"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_dock_write(t):
    fg = '''
    <g filter="url(#fg-shadow)">
      <rect x="242" y="206" width="540" height="612" rx="64" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5"/>
      <path d="M 306,206 L 368,206 L 368,818 L 306,818 C 270,818 242,790 242,754 L 242,270 C 242,234 270,206 306,206 Z" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="4"/>
    </g>
    <g fill="url(#g-card)" fill-opacity="0.72">
      <rect x="424" y="316" width="294" height="26" rx="13"/>
      <rect x="424" y="380" width="244" height="22" rx="11"/>
      <rect x="424" y="438" width="276" height="22" rx="11"/>
      <rect x="424" y="496" width="196" height="22" rx="11"/>
    </g>
    <g filter="url(#sub-shadow)">
      <path d="M 594,698 L 690,564 L 732,606 L 636,740 L 580,752 Z" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="4"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_dock_music(t):
    bars = [(290, 210), (392, 340), (494, 460), (596, 310), (698, 190)]
    rects = []
    for i, (x, h) in enumerate(bars):
        y = 512 - h // 2
        fill = "url(#g-accent)" if i == 2 else "url(#g-frost)"
        rects.append(f'<rect x="{x - 32}" y="{y}" width="64" height="{h}" rx="32" fill="{fill}" stroke="url(#g-rim)" stroke-width="4.5"/>')
    fg = f'<g filter="url(#fg-shadow)">{"".join(rects)}</g>'
    return wrap_svg(t, fg)


def m_dock_games(t):
    fg = '''
    <g filter="url(#fg-shadow)">
      <rect x="206" y="356" width="612" height="312" rx="156" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5.5"/>
    </g>
    <g fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="3">
      <rect x="304" y="492" width="116" height="40" rx="20"/>
      <rect x="342" y="454" width="40" height="116" rx="20"/>
      <circle cx="654" cy="462" r="24"/>
      <circle cx="654" cy="562" r="24"/>
      <circle cx="604" cy="512" r="24"/>
      <circle cx="704" cy="512" r="24"/>
    </g>
    '''
    return wrap_svg(t, fg)


# ---------------------------------------------------------------------------
# BROWSERS (distinct original geometric glass motifs)
# ---------------------------------------------------------------------------

def m_browser_aperture(t):
    """Triple concentric glass aperture arcs around luminous core (Chromium/Chrome)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <circle cx="512" cy="512" r="274" fill="url(#g-frost-soft)" stroke="url(#g-rim)" stroke-width="5.5"/>
      <path d="M 512,238 A 274,274 0 0,1 749,375 L 598,462 A 100,100 0 0,0 512,412 Z" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="4"/>
      <path d="M 749,375 A 274,274 0 0,1 512,786 L 512,612 A 100,100 0 0,0 598,462 Z" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="4"/>
      <path d="M 512,786 A 274,274 0 0,1 275,375 L 426,462 A 100,100 0 0,0 512,612 Z" fill="url(#g-accent2)" stroke="url(#g-rim)" stroke-width="4"/>
    </g>
    <g filter="url(#sub-shadow)">
      <circle cx="512" cy="512" r="112" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5"/>
      <circle cx="512" cy="512" r="64" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="4"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_browser_wave_crescent(t):
    """Swirling dual glass crescent wave around luminous core (Firefox/Edge)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <circle cx="512" cy="512" r="264" fill="url(#g-accent-soft)" stroke="url(#g-rim)" stroke-width="5"/>
      <path d="M 512,248 C 662,248 776,364 776,512 C 776,660 658,776 512,776 C 392,776 292,698 260,588 C 320,664 414,704 514,696 C 626,686 704,598 704,492 C 704,386 626,304 512,296 Z" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5"/>
    </g>
    <g filter="url(#sub-shadow)">
      <circle cx="484" cy="512" r="134" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="5"/>
      <circle cx="464" cy="488" r="54" fill="url(#g-frost-soft)"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_browser_shield_crest(t):
    """Faceted geometric glass shield crest (Brave / Brave Origin / Heroic)."""
    shield = "M 512,218 L 748,308 L 718,576 C 708,668 624,752 512,806 C 400,752 316,668 306,576 L 276,308 Z"
    inner = "M 512,290 L 678,354 L 656,548 C 648,616 588,678 512,718 C 436,678 376,616 368,548 L 346,354 Z"
    fg = f'''
    <g filter="url(#fg-shadow)">
      <path d="{shield}" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5.5"/>
    </g>
    <g filter="url(#sub-shadow)">
      <path d="{inner}" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="4.5"/>
      <path d="M 418,434 L 512,594 L 606,434 L 548,434 L 512,498 L 476,434 Z" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="3.5"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_browser_zen_rings(t):
    """Minimalist concentric Zen ripple glass rings (Zen Browser)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <circle cx="512" cy="512" r="272" fill="none" stroke="url(#g-frost-soft)" stroke-width="38"/>
      <circle cx="512" cy="512" r="190" fill="none" stroke="url(#g-frost)" stroke-width="42"/>
      <circle cx="512" cy="512" r="102" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="5"/>
    </g>
    <circle cx="512" cy="512" r="42" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="3"/>
    '''
    return wrap_svg(t, fg)


def m_browser_ladybird(t):
    """Symmetrical frosted glass dome wings with translucent accent dots (Ladybird)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <circle cx="512" cy="542" r="236" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5.5"/>
      <path d="M 512,306 A 236,236 0 0,1 748,542 L 512,542 Z" fill="url(#g-accent-soft)"/>
      <path d="M 398,334 C 424,254 600,254 626,334 Z" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="4.5"/>
    </g>
    <line x1="512" y1="334" x2="512" y2="778" stroke="url(#g-rim)" stroke-width="10"/>
    <g fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="3">
      <circle cx="424" cy="482" r="34"/>
      <circle cx="600" cy="482" r="34"/>
      <circle cx="444" cy="616" r="28"/>
      <circle cx="580" cy="616" r="28"/>
    </g>
    '''
    return wrap_svg(t, fg)


# ---------------------------------------------------------------------------
# TERMINALS
# ---------------------------------------------------------------------------

def m_term_chevron_a(t):
    """Alacritty-inspired faceted A-chevron glass prism on dark terminal card."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <rect x="218" y="246" width="588" height="532" rx="78" fill="url(#g-frost-soft)" stroke="url(#g-rim)" stroke-width="5"/>
    </g>
    <g filter="url(#sub-shadow)">
      <path d="M 512,312 L 682,684 L 606,684 L 512,470 L 418,684 L 342,684 Z" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="4.5"/>
      <path d="M 512,526 L 566,648 L 512,724 L 458,648 Z" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="4"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_term_ghost(t):
    """Friendly minimalist frosted-glass ghost silhouette (Ghostty)."""
    ghost = (
        "M 326,512 C 326,356 408,266 512,266 C 616,266 698,356 698,512 "
        "L 698,712 C 698,738 672,750 652,734 L 614,704 C 600,694 584,694 570,704 "
        "L 534,734 C 520,744 504,744 490,734 L 454,704 C 440,694 424,694 410,704 "
        "L 372,734 C 352,750 326,738 326,712 Z"
    )
    fg = f'''
    <g filter="url(#fg-shadow)">
      <path d="{ghost}" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5.5"/>
    </g>
    <g filter="url(#sub-shadow)">
      <ellipse cx="448" cy="482" rx="34" ry="44" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="3.5"/>
      <ellipse cx="576" cy="482" rx="34" ry="44" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="3.5"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_term_kitty(t):
    """Geometric cat-ear frosted glass terminal frame with prompt (Kitty)."""
    ears = (
        "M 262,386 L 262,276 C 262,250 294,238 312,258 L 392,336 L 632,336 "
        "L 712,258 C 730,238 762,250 762,276 L 762,386 L 762,676 "
        "C 762,730 718,774 664,774 L 360,774 C 306,774 262,730 262,676 Z"
    )
    fg = f'''
    <g filter="url(#fg-shadow)">
      <path d="{ears}" fill="url(#g-frost-soft)" stroke="url(#g-rim)" stroke-width="5.5"/>
    </g>
    <g filter="url(#sub-shadow)">
      <path d="M 358,476 L 466,556 L 358,636" fill="none" stroke="url(#g-accent)" stroke-width="44" stroke-linecap="round" stroke-linejoin="round"/>
      <rect x="510" y="608" width="148" height="38" rx="19" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="3"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_term_foot(t):
    """Minimalist geometric step-tiles + prompt bar (Foot)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <rect x="236" y="256" width="552" height="512" rx="74" fill="url(#g-frost-soft)" stroke="url(#g-rim)" stroke-width="5"/>
    </g>
    <g filter="url(#sub-shadow)">
      <rect x="316" y="344" width="224" height="92" rx="46" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="4"/>
      <rect x="394" y="468" width="256" height="92" rx="46" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="4.5"/>
      <rect x="478" y="592" width="224" height="92" rx="46" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="4"/>
    </g>
    '''
    return wrap_svg(t, fg)


# ---------------------------------------------------------------------------
# CODE EDITORS & IDEs
# ---------------------------------------------------------------------------

def m_editor_brackets(t):
    """Layered frosted glass folded code brackets < > (VS Code)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <path d="M 412,312 L 244,512 L 412,712" fill="none" stroke="url(#g-frost)" stroke-width="64" stroke-linecap="round" stroke-linejoin="round"/>
      <path d="M 612,312 L 780,512 L 612,712" fill="none" stroke="url(#g-frost)" stroke-width="64" stroke-linecap="round" stroke-linejoin="round"/>
    </g>
    <g filter="url(#sub-shadow)">
      <line x1="556" y1="292" x2="468" y2="732" stroke="url(#g-accent)" stroke-width="54" stroke-linecap="round"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_editor_cursor_prism(t):
    """Sharp faceted translucent glass pointer-cube prism (Cursor)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <path d="M 512,216 L 764,362 L 764,662 L 512,808 L 260,662 L 260,362 Z" fill="url(#g-frost-soft)" stroke="url(#g-rim)" stroke-width="5"/>
      <path d="M 512,216 L 764,362 L 512,512 L 260,362 Z" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="4"/>
      <path d="M 512,512 L 764,362 L 764,662 L 512,808 Z" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="4"/>
    </g>
    <path d="M 384,412 L 664,496 L 528,548 L 474,686 Z" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="4.5" filter="url(#sub-shadow)"/>
    '''
    return wrap_svg(t, fg)


def m_editor_zed(t):
    """Architectural stepped Z glass bars (Zed / zai)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <rect x="242" y="242" width="540" height="540" rx="84" fill="url(#g-frost-soft)" stroke="url(#g-rim)" stroke-width="5"/>
    </g>
    <g filter="url(#sub-shadow)">
      <path d="M 332,344 L 692,344 L 352,680 L 692,680" fill="none" stroke="url(#g-frost)" stroke-width="62" stroke-linecap="round" stroke-linejoin="round"/>
      <line x1="654" y1="344" x2="370" y2="680" stroke="url(#g-accent)" stroke-width="34" stroke-linecap="round"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_editor_nvim(t):
    """Dual overlapping slanted glass pillars forming architectural N prism (Neovim / gVim)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <rect x="278" y="248" width="112" height="528" rx="44" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="4.5"/>
      <rect x="634" y="248" width="112" height="528" rx="44" fill="url(#g-frost-soft)" stroke="url(#g-rim)" stroke-width="4.5"/>
    </g>
    <g filter="url(#sub-shadow)">
      <path d="M 314,264 L 408,264 L 710,760 L 616,760 Z" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="5"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_editor_helix(t):
    """Twin intertwined frosted glass helix wave ribbons (Helix)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <path d="M 336,248 C 336,412 688,412 688,512 C 688,612 336,612 336,776" fill="none" stroke="url(#g-frost)" stroke-width="58" stroke-linecap="round"/>
      <path d="M 688,248 C 688,412 336,412 336,512 C 336,612 688,612 688,776" fill="none" stroke="url(#g-accent)" stroke-width="58" stroke-linecap="round"/>
    </g>
    <g fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="3">
      <rect x="384" y="340" width="256" height="24" rx="12" fill-opacity="0.72"/>
      <rect x="384" y="660" width="256" height="24" rx="12" fill-opacity="0.72"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_editor_emacs(t):
    """Layered frosted glass calligraphic sigma/scroll emblem (Emacs)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <circle cx="512" cy="512" r="270" fill="url(#g-frost-soft)" stroke="url(#g-rim)" stroke-width="5"/>
      <path d="M 642,320 L 386,320 C 350,320 342,364 370,384 L 548,512 L 370,640 C 342,660 350,704 386,704 L 642,704" fill="none" stroke="url(#g-frost)" stroke-width="58" stroke-linecap="round" stroke-linejoin="round"/>
    </g>
    <circle cx="634" cy="512" r="46" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="4"/>
    '''
    return wrap_svg(t, fg)


def m_editor_ribbons(t):
    """Three stacked angled frosted glass ribbon bands (Sublime Text)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <path d="M 278,340 L 746,246 L 746,356 L 278,450 Z" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="4.5"/>
      <path d="M 278,494 L 746,400 L 746,510 L 278,604 Z" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="5"/>
      <path d="M 278,648 L 746,554 L 746,664 L 278,758 Z" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="4.5"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_editor_3pane(t):
    """Clean 3-pane glass code-grid tiles (t3code)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <rect x="224" y="246" width="188" height="532" rx="48" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="5"/>
      <rect x="442" y="246" width="358" height="250" rx="48" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="4.5"/>
      <rect x="442" y="528" width="358" height="250" rx="48" fill="url(#g-frost-soft)" stroke="url(#g-rim)" stroke-width="4.5"/>
    </g>
    <g fill="url(#g-card)" fill-opacity="0.72">
      <rect x="488" y="324" width="212" height="26" rx="13"/>
      <rect x="488" y="378" width="154" height="22" rx="11"/>
      <rect x="488" y="612" width="234" height="26" rx="13"/>
      <rect x="488" y="666" width="166" height="22" rx="11"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_ai_levitate_prism(t):
    """Levitating glass octahedron prism above glowing horizon ring (Antigravity / agy)."""
    fg = '''
    <g filter="url(#sub-shadow)">
      <ellipse cx="512" cy="706" rx="224" ry="54" fill="url(#g-frost-soft)" stroke="url(#g-rim)" stroke-width="4.5"/>
    </g>
    <g filter="url(#fg-shadow)">
      <path d="M 512,214 L 688,468 L 512,642 L 336,468 Z" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5.5"/>
      <path d="M 512,214 L 688,468 L 512,512 Z" fill="url(#g-accent)" fill-opacity="0.88"/>
      <path d="M 512,512 L 688,468 L 512,642 Z" fill="url(#g-accent-soft)"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_ai_spark_bolt(t):
    """Glowing glass lightning-spark prism inside rounded aperture (Amp / amp-desktop)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <circle cx="512" cy="512" r="266" fill="url(#g-frost-soft)" stroke="url(#g-rim)" stroke-width="5"/>
      <path d="M 556,238 L 352,534 L 494,534 L 468,786 L 672,490 L 530,490 Z" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="5"/>
    </g>
    '''
    return wrap_svg(t, fg)


# ---------------------------------------------------------------------------
# AI, CODING AGENTS & MODEL FAMILIES
# ---------------------------------------------------------------------------

def m_ai_sunburst(t):
    """Radiant 8-petal frosted glass sunburst aperture (Claude)."""
    petals = []
    for i in range(8):
        ang = i * 45
        fill = "url(#g-frost)" if i % 2 == 0 else "url(#g-accent)"
        petals.append(
            f'<rect x="478" y="226" width="68" height="218" rx="34" fill="{fill}" stroke="url(#g-rim)" stroke-width="4" transform="rotate({ang} 512 512)"/>'
        )
    fg = f'''
    <g filter="url(#fg-shadow)">
      {"".join(petals)}
    </g>
    <circle cx="512" cy="512" r="76" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5" filter="url(#sub-shadow)"/>
    '''
    return wrap_svg(t, fg)


def m_ai_hex_knot(t):
    """Woven 6-node hexagonal glass knot rosette (ChatGPT / Codex)."""
    loops = []
    for i in range(6):
        ang = i * 60
        fill = "url(#g-frost)" if i % 2 == 0 else "url(#g-accent-soft)"
        loops.append(
            f'<ellipse cx="512" cy="378" rx="82" ry="136" fill="{fill}" stroke="url(#g-rim)" stroke-width="4.5" transform="rotate({ang} 512 512)"/>'
        )
    fg = f'''
    <g filter="url(#fg-shadow)">
      {"".join(loops)}
    </g>
    <path d="{_poly(512, 512, 92, 6, 0)}" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="4.5" filter="url(#sub-shadow)"/>
    '''
    return wrap_svg(t, fg)


def m_ai_eclipse_slash(t):
    """Bold diagonal frosted glass slash-orbit ring / eclipse halo (Grok)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <circle cx="512" cy="512" r="228" fill="none" stroke="url(#g-frost)" stroke-width="62"/>
      <circle cx="512" cy="512" r="228" fill="none" stroke="url(#g-rim)" stroke-width="4"/>
    </g>
    <g filter="url(#sub-shadow)">
      <line x1="302" y1="734" x2="736" y2="274" stroke="url(#g-accent)" stroke-width="68" stroke-linecap="round"/>
      <circle cx="696" cy="316" r="26" fill="url(#g-frost)"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_ai_crystal_star(t):
    """Crystalline intersecting diamond-prism star (Perplexity / Qwen)."""
    fg = f'''
    <g filter="url(#fg-shadow)">
      <path d="{_star(512, 512, 278, 108, 4, -90)}" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5"/>
      <path d="{_star(512, 512, 224, 86, 4, -45)}" fill="url(#g-accent)" fill-opacity="0.88" stroke="url(#g-rim)" stroke-width="4.5"/>
    </g>
    <circle cx="512" cy="512" r="64" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="4.5"/>
    '''
    return wrap_svg(t, fg)


def m_ai_nested_brackets(t):
    """Nested frosted glass square-bracket frames [ ] with luminous core (OpenCode)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <path d="M 382,256 L 268,256 C 244,256 226,274 226,298 L 226,726 C 226,750 244,768 268,768 L 382,768" fill="none" stroke="url(#g-frost)" stroke-width="58" stroke-linecap="round" stroke-linejoin="round"/>
      <path d="M 642,256 L 756,256 C 780,256 798,274 798,298 L 798,726 C 798,750 780,768 756,768 L 642,768" fill="none" stroke="url(#g-frost)" stroke-width="58" stroke-linecap="round" stroke-linejoin="round"/>
    </g>
    <g filter="url(#sub-shadow)">
      <rect x="412" y="388" width="200" height="248" rx="48" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="5"/>
      <circle cx="512" cy="512" r="46" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="3.5"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_ai_neural_sliders(t):
    """Dual layered glass neural-slider console (LM Studio)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <rect x="234" y="254" width="556" height="516" rx="74" fill="url(#g-frost-soft)" stroke="url(#g-rim)" stroke-width="5"/>
    </g>
    <g filter="url(#sub-shadow)">
      <rect x="312" y="352" width="400" height="32" rx="16" fill="url(#g-frost)" fill-opacity="0.55"/>
      <circle cx="432" cy="368" r="44" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="4.5"/>
      <rect x="312" y="496" width="400" height="32" rx="16" fill="url(#g-frost)" fill-opacity="0.55"/>
      <circle cx="604" cy="512" r="44" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="4.5"/>
      <rect x="312" y="640" width="400" height="32" rx="16" fill="url(#g-frost)" fill-opacity="0.55"/>
      <circle cx="486" cy="656" r="44" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="4.5"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_ai_winged_chevron(t):
    """Twin frosted glass winged-chevron emblem (Hermes / Tencent)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <path d="M 218,342 L 486,448 L 486,548 L 264,458 Z" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="4.5"/>
      <path d="M 806,342 L 538,448 L 538,548 L 760,458 Z" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="4.5"/>
      <path d="M 268,496 L 486,580 L 486,672 L 314,598 Z" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="4.5"/>
      <path d="M 756,496 L 538,580 L 538,672 L 710,598 Z" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="4.5"/>
    </g>
    <circle cx="512" cy="368" r="62" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="5" filter="url(#sub-shadow)"/>
    '''
    return wrap_svg(t, fg)


def m_ai_triple_claw(t):
    """Dynamic triple curved frosted glass arc blades (OpenClaw)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <path d="M 278,668 C 282,462 394,306 544,244 C 464,344 414,482 406,668 Z" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="4.5"/>
      <path d="M 434,744 C 446,522 558,360 704,284 C 618,392 566,536 558,744 Z" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="5"/>
      <path d="M 596,772 C 614,606 694,486 792,422 C 734,514 698,622 692,772 Z" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="4.5"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_ai_voice_mic(t):
    """Concentric frosted glass sound ripples around studio mic capsule (Superwhisper)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <circle cx="512" cy="492" r="254" fill="none" stroke="url(#g-frost-soft)" stroke-width="32"/>
      <circle cx="512" cy="492" r="184" fill="none" stroke="url(#g-frost-soft)" stroke-width="30"/>
      <rect x="434" y="294" width="156" height="274" rx="78" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5"/>
    </g>
    <path d="M 374,504 C 374,608 436,668 512,668 C 588,668 650,608 650,504" fill="none" stroke="url(#g-accent)" stroke-width="34" stroke-linecap="round"/>
    <line x1="512" y1="668" x2="512" y2="758" stroke="url(#g-accent)" stroke-width="34" stroke-linecap="round"/>
    <line x1="432" y1="758" x2="592" y2="758" stroke="url(#g-frost)" stroke-width="34" stroke-linecap="round"/>
    '''
    return wrap_svg(t, fg)


def m_ai_voice_bubble(t):
    """Sculpted frosted glass voice-wave speech capsule (Monologue)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <path d="M 248,476 C 248,334 364,242 512,242 C 660,242 776,334 776,476 C 776,618 660,710 512,710 L 418,710 L 314,782 L 336,684 C 280,636 248,562 248,476 Z" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5.5"/>
    </g>
    <g fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="3">
      <rect x="372" y="438" width="44" height="84" rx="22"/>
      <rect x="444" y="380" width="44" height="200" rx="22"/>
      <rect x="516" y="414" width="44" height="132" rx="22"/>
      <rect x="588" y="446" width="44" height="68" rx="22"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_ai_command_key(t):
    """Command-key loop glass tile (commandcode)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <rect x="392" y="392" width="240" height="240" rx="28" fill="none" stroke="url(#g-accent)" stroke-width="54"/>
      <circle cx="338" cy="338" r="82" fill="none" stroke="url(#g-frost)" stroke-width="50"/>
      <circle cx="686" cy="338" r="82" fill="none" stroke="url(#g-frost)" stroke-width="50"/>
      <circle cx="338" cy="686" r="82" fill="none" stroke="url(#g-frost)" stroke-width="50"/>
      <circle cx="686" cy="686" r="82" fill="none" stroke="url(#g-frost)" stroke-width="50"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_ai_visor_goggles(t):
    """Twin visor-lens glass goggles (Copilot)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <rect x="218" y="366" width="588" height="292" rx="146" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5.5"/>
    </g>
    <g filter="url(#sub-shadow)">
      <rect x="278" y="424" width="208" height="176" rx="88" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="4.5"/>
      <rect x="538" y="424" width="208" height="176" rx="88" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="4.5"/>
    </g>
    <circle cx="382" cy="512" r="32" fill="url(#g-frost)"/>
    <circle cx="642" cy="512" r="32" fill="url(#g-frost)"/>
    '''
    return wrap_svg(t, fg)


def m_ai_gem_crystal(t):
    """Faceted gem-crystal prism (Crush / Obsidian)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <path d="M 358,248 L 666,248 L 786,436 L 512,796 L 238,436 Z" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5.5"/>
      <path d="M 358,248 L 512,436 L 238,436 Z" fill="url(#g-accent-soft)"/>
      <path d="M 666,248 L 786,436 L 512,436 Z" fill="url(#g-accent)"/>
      <path d="M 512,436 L 786,436 L 512,796 Z" fill="url(#g-accent-soft)"/>
      <path d="M 358,248 L 666,248 L 512,436 Z" fill="url(#g-frost)" fill-opacity="0.9"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_ai_constellation(t):
    """Orbital 3-node constellation ring (Devin / ThinkingMachines)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <circle cx="512" cy="512" r="218" fill="none" stroke="url(#g-frost-soft)" stroke-width="34"/>
      <line x1="512" y1="294" x2="700" y2="620" stroke="url(#g-frost)" stroke-width="24" stroke-linecap="round"/>
      <line x1="700" y1="620" x2="324" y2="620" stroke="url(#g-frost)" stroke-width="24" stroke-linecap="round"/>
      <line x1="324" y1="620" x2="512" y2="294" stroke="url(#g-frost)" stroke-width="24" stroke-linecap="round"/>
    </g>
    <g filter="url(#sub-shadow)">
      <circle cx="512" cy="294" r="68" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="5"/>
      <circle cx="700" cy="620" r="68" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5"/>
      <circle cx="324" cy="620" r="68" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5"/>
      <circle cx="512" cy="512" r="44" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="4"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_ai_crescent_star(t):
    """Crescent moon & glowing star-dot lens (Kimi / Moonlight / Fantasi)."""
    fg = f'''
    <g filter="url(#fg-shadow)">
      <path d="M 596,246 C 430,254 300,384 300,544 C 300,694 422,796 574,796 C 656,796 728,762 778,706 C 742,718 702,724 662,724 C 522,724 410,612 410,472 C 410,378 462,296 540,254 C 558,248 576,246 596,246 Z" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5.5"/>
    </g>
    <g filter="url(#sub-shadow)">
      <path d="{_star(662, 378, 92, 34, 4, -90)}" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="4"/>
      <circle cx="742" cy="494" r="24" fill="url(#g-frost)"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_ai_arch_pi(t):
    """Architectural frosted glass pi arch (pi)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <rect x="242" y="294" width="540" height="92" rx="46" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="5"/>
      <rect x="332" y="366" width="96" height="394" rx="48" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5"/>
      <path d="M 594,366 L 690,366 L 690,644 C 690,718 726,734 756,734 L 756,760 L 664,760 C 620,760 594,724 594,664 Z" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_ai_origami_bird(t):
    """Folded origami glass bird/diamond (ori)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <path d="M 228,536 L 512,248 L 626,488 L 418,756 Z" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5"/>
      <path d="M 512,248 L 796,418 L 626,488 Z" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="4.5"/>
      <path d="M 626,488 L 764,686 L 418,756 Z" fill="url(#g-accent-soft)" stroke="url(#g-rim)" stroke-width="4.5"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_ai_twin_peak_m(t):
    """Architectural twin-peak M glass bars (mcode / Basecamp)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <path d="M 248,732 L 382,312 L 512,566 L 642,312 L 776,732 Z" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5.5" stroke-linejoin="round"/>
      <path d="M 382,312 L 512,566 L 642,312 L 512,732 Z" fill="url(#g-accent)" fill-opacity="0.86" stroke="url(#g-rim)" stroke-width="4.5" stroke-linejoin="round"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_ai_wave_fin(t):
    """Twin-wave glass ocean arc (DeepSeek)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <path d="M 232,588 C 282,368 442,272 626,284 C 722,290 778,354 778,448 C 778,616 646,742 468,742 C 352,742 268,684 232,588 Z" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5.5"/>
    </g>
    <g filter="url(#sub-shadow)">
      <path d="M 326,568 C 392,462 528,434 654,484 C 588,596 456,646 326,568 Z" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="4.5"/>
      <circle cx="586" cy="414" r="32" fill="url(#g-accent)"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_ai_server_cube(t):
    """Layered local server-rack glass cube (models-local / libreoffice-base)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <rect x="248" y="246" width="528" height="148" rx="46" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5"/>
      <rect x="248" y="438" width="528" height="148" rx="46" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="5"/>
      <rect x="248" y="630" width="528" height="148" rx="46" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5"/>
    </g>
    <g fill="url(#g-card)">
      <circle cx="336" cy="320" r="24"/>
      <circle cx="336" cy="512" r="24"/>
      <circle cx="336" cy="704" r="24"/>
      <rect x="404" y="306" width="292" height="28" rx="14" fill-opacity="0.65"/>
      <rect x="404" y="498" width="292" height="28" rx="14" fill-opacity="0.75"/>
      <rect x="404" y="690" width="292" height="28" rx="14" fill-opacity="0.65"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_ai_spiral_eye(t):
    """Spiral-eye optical glass aperture (Nvidia)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <path d="M 224,512 C 304,344 414,284 512,284 C 610,284 720,344 800,512 C 720,680 610,740 512,740 C 414,740 304,680 224,512 Z" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5.5"/>
    </g>
    <g filter="url(#sub-shadow)">
      <circle cx="512" cy="512" r="144" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="5"/>
      <circle cx="512" cy="512" r="64" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="4"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_ai_k_facet(t):
    """Geometric K faceted glass tile (kilo)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <rect x="292" y="242" width="108" height="540" rx="46" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5"/>
      <path d="M 426,512 L 664,256 L 748,334 L 552,512 L 748,690 L 664,768 Z" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="5"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_ai_harmonic_lyre(t):
    """Harmonic triple-arc lyre glass lens (muse / omp)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <path d="M 294,658 C 294,412 402,272 512,272 C 622,272 730,412 730,658" fill="none" stroke="url(#g-frost)" stroke-width="52" stroke-linecap="round"/>
      <path d="M 384,684 C 384,504 446,392 512,392 C 578,392 640,504 640,684" fill="none" stroke="url(#g-accent)" stroke-width="46" stroke-linecap="round"/>
    </g>
    <circle cx="512" cy="642" r="66" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5" filter="url(#sub-shadow)"/>
    '''
    return wrap_svg(t, fg)


def m_ai_beacon_diamond(t):
    """Stepped diamond-beacon glass prism (kiro-cli / dsh / freebuff)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <path d="M 512,218 L 778,512 L 512,806 L 246,512 Z" fill="url(#g-frost-soft)" stroke="url(#g-rim)" stroke-width="5.5"/>
      <path d="M 512,316 L 690,512 L 512,708 L 334,512 Z" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5"/>
      <path d="M 512,412 L 602,512 L 512,612 L 422,512 Z" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="4.5"/>
    </g>
    '''
    return wrap_svg(t, fg)
