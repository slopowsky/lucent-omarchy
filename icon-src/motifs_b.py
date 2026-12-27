#!/usr/bin/env python3
"""Lucent frosted-glass icon motifs — Part B: System, Security, Productivity, Comms, Media, Creative, Gaming."""
import math
from glass_core import wrap_svg


def _poly(cx, cy, r, sides, rot_deg=-90):
    pts = []
    for i in range(sides):
        a = math.radians(rot_deg + i * 360.0 / sides)
        pts.append(f"{cx + r * math.cos(a):.1f},{cy + r * math.sin(a):.1f}")
    return "M " + " L ".join(pts) + " Z"


# ---------------------------------------------------------------------------
# OMARCHY CORE, SYSTEM, SECURITY & UTILITIES
# ---------------------------------------------------------------------------

def m_sys_omarchy_halo(t):
    """Signature Omarchy frosted glass O-halo ring with luminous inner diamond."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <circle cx="512" cy="512" r="242" fill="none" stroke="url(#g-frost)" stroke-width="84"/>
      <circle cx="512" cy="512" r="284" fill="none" stroke="url(#g-rim)" stroke-width="4.5"/>
    </g>
    <g filter="url(#sub-shadow)">
      <path d="M 512,386 L 616,512 L 512,638 L 408,512 Z" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="5"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_sys_telemetry(t):
    """Sleek frosted glass telemetry dashboard with activity waveform bars (btop)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <rect x="218" y="256" width="588" height="512" rx="74" fill="url(#g-frost-soft)" stroke="url(#g-rim)" stroke-width="5"/>
    </g>
    <g filter="url(#sub-shadow)">
      <rect x="284" y="544" width="66" height="154" rx="24" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="3.5"/>
      <rect x="380" y="438" width="66" height="260" rx="24" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="3.5"/>
      <rect x="476" y="486" width="66" height="212" rx="24" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="3.5"/>
      <rect x="572" y="346" width="66" height="352" rx="24" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="4"/>
      <rect x="668" y="458" width="66" height="240" rx="24" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="3.5"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_sys_gallery(t):
    """Framed frosted glass mountain & sun landscape gallery card (omaview / loupe / imv)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <rect x="226" y="252" width="572" height="520" rx="68" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5.5"/>
    </g>
    <g filter="url(#sub-shadow)">
      <circle cx="642" cy="382" r="64" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="4"/>
      <path d="M 262,724 L 442,468 L 578,638 L 656,544 L 762,724 Z" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="4.5" stroke-linejoin="round"/>
      <path d="M 262,724 L 442,468 L 548,724 Z" fill="url(#g-frost-soft)"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_sys_lensframe(t):
    """Frosted glass lens frame frame with centered optical shutter aperture (omasnap / rawmakase)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <path d="M 358,248 L 284,248 C 254,248 232,270 232,300 L 232,374" fill="none" stroke="url(#g-frost)" stroke-width="44" stroke-linecap="round"/>
      <path d="M 666,248 L 740,248 C 770,248 792,270 792,300 L 792,374" fill="none" stroke="url(#g-frost)" stroke-width="44" stroke-linecap="round"/>
      <path d="M 358,776 L 284,776 C 254,776 232,754 232,724 L 232,650" fill="none" stroke="url(#g-frost)" stroke-width="44" stroke-linecap="round"/>
      <path d="M 666,776 L 740,776 C 770,776 792,754 792,724 L 792,650" fill="none" stroke="url(#g-frost)" stroke-width="44" stroke-linecap="round"/>
    </g>
    <g filter="url(#sub-shadow)">
      <circle cx="512" cy="512" r="168" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5.5"/>
      <circle cx="512" cy="512" r="92" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="4.5"/>
      <circle cx="484" cy="484" r="28" fill="url(#g-frost)"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_sys_film_cut(t):
    """Frosted glass filmstrip frame with precision diagonal splice (omacut / kdenlive)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <rect x="228" y="274" width="568" height="476" rx="64" fill="url(#g-frost-soft)" stroke="url(#g-rim)" stroke-width="5"/>
      <rect x="274" y="344" width="476" height="148" rx="34" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="4"/>
      <rect x="274" y="532" width="330" height="148" rx="34" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="4.5"/>
    </g>
    <g filter="url(#sub-shadow)">
      <line x1="628" y1="248" x2="628" y2="776" stroke="url(#g-accent)" stroke-width="26" stroke-linecap="round"/>
      <circle cx="628" cy="276" r="34" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="4"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_sys_swatches(t):
    """Layered translucent glass color-swatch fan (aether / gimp)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <rect x="336" y="256" width="212" height="496" rx="64" fill="url(#g-frost-soft)" stroke="url(#g-rim)" stroke-width="4.5" transform="rotate(-24 442 660)"/>
      <rect x="406" y="256" width="212" height="496" rx="64" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="5" transform="rotate(4 512 660)"/>
      <rect x="476" y="256" width="212" height="496" rx="64" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5" transform="rotate(28 582 660)"/>
    </g>
    <circle cx="512" cy="668" r="36" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="4"/>
    '''
    return wrap_svg(t, fg)


def m_sys_snapshot_sync(t):
    """Layered glass snapshot-time disc with circular sync arcs (LimineSnapperSync)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <circle cx="512" cy="512" r="248" fill="url(#g-frost-soft)" stroke="url(#g-rim)" stroke-width="5"/>
      <path d="M 326,448 A 196,196 0 0,1 678,402" fill="none" stroke="url(#g-frost)" stroke-width="48" stroke-linecap="round"/>
      <path d="M 698,576 A 196,196 0 0,1 346,622" fill="none" stroke="url(#g-accent)" stroke-width="48" stroke-linecap="round"/>
    </g>
    <g filter="url(#sub-shadow)">
      <circle cx="512" cy="512" r="88" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="4.5"/>
      <circle cx="512" cy="512" r="36" fill="url(#g-accent)"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_sys_gear_hex(t):
    """Precision frosted glass hexagonal gear/cog wheel (application-x-executable)."""
    teeth = []
    for i in range(6):
        ang = i * 60
        teeth.append(
            f'<rect x="462" y="212" width="100" height="148" rx="34" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="4" transform="rotate({ang} 512 512)"/>'
        )
    fg = f'''
    <g filter="url(#fg-shadow)">
      {"".join(teeth)}
      <circle cx="512" cy="512" r="204" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5.5"/>
    </g>
    <circle cx="512" cy="512" r="96" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="5" filter="url(#sub-shadow)"/>
    '''
    return wrap_svg(t, fg)


def m_sys_containers(t):
    """Stacked frosted glass shipping container blocks over wave arc (Docker)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <rect x="336" y="302" width="108" height="96" rx="22" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="4"/>
      <rect x="460" y="302" width="108" height="96" rx="22" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="4"/>
      <rect x="274" y="416" width="108" height="96" rx="22" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="4"/>
      <rect x="398" y="416" width="108" height="96" rx="22" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="4"/>
      <rect x="522" y="416" width="108" height="96" rx="22" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="4"/>
      <path d="M 224,548 L 798,548 C 774,696 654,764 494,764 C 338,764 242,684 224,548 Z" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5.5"/>
    </g>
    <circle cx="668" cy="624" r="24" fill="url(#g-accent)"/>
    '''
    return wrap_svg(t, fg)


def m_sys_mesh_grid(t):
    """Crisp 3x3 matrix of frosted glass mesh dots (Tailscale)."""
    dots = []
    xs = [322, 512, 702]
    ys = [322, 512, 702]
    active = {(1, 0), (0, 1), (1, 1), (2, 1), (1, 2)}
    for r, y in enumerate(ys):
        for c, x in enumerate(xs):
            fill = "url(#g-accent)" if (c, r) in active else "url(#g-frost-soft)"
            rad = 66 if (c, r) in active else 58
            dots.append(f'<circle cx="{x}" cy="{y}" r="{rad}" fill="{fill}" stroke="url(#g-rim)" stroke-width="4.5"/>')
    fg = f'<g filter="url(#fg-shadow)">{"".join(dots)}</g>'
    return wrap_svg(t, fg)


def m_sec_vault_dial(t):
    """Concentric frosted glass vault dial ring with vertical keyhole (1Password)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <circle cx="512" cy="512" r="270" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5.5"/>
      <circle cx="512" cy="512" r="184" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="5"/>
      <circle cx="512" cy="512" r="118" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="4.5"/>
    </g>
    <rect x="480" y="424" width="64" height="176" rx="32" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="3.5" filter="url(#sub-shadow)"/>
    '''
    return wrap_svg(t, fg)


def m_sec_shield_split(t):
    """Bold symmetrical frosted glass security shield with vertical glass bevel (Bitwarden)."""
    shield = "M 512,218 L 748,296 L 748,526 C 748,662 646,754 512,808 C 378,754 276,662 276,526 L 276,296 Z"
    right = "M 512,218 L 748,296 L 748,526 C 748,662 646,754 512,808 Z"
    fg = f'''
    <g filter="url(#fg-shadow)">
      <path d="{shield}" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5.5"/>
      <path d="{right}" fill="url(#g-accent)" fill-opacity="0.88" stroke="url(#g-rim)" stroke-width="4.5"/>
    </g>
    <path d="M 424,518 L 488,582 L 614,442" fill="none" stroke="url(#g-frost)" stroke-width="44" stroke-linecap="round" stroke-linejoin="round" filter="url(#sub-shadow)"/>
    '''
    return wrap_svg(t, fg)


def m_sys_radar_rings(t):
    """Radiating concentric frosted glass radar-transfer rings (LocalSend)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <circle cx="512" cy="512" r="276" fill="none" stroke="url(#g-frost-soft)" stroke-width="34"/>
      <circle cx="512" cy="512" r="196" fill="none" stroke="url(#g-frost)" stroke-width="36"/>
      <circle cx="512" cy="512" r="116" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="5"/>
    </g>
    <circle cx="672" cy="396" r="40" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="4" filter="url(#sub-shadow)"/>
    <circle cx="356" cy="634" r="34" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="4" filter="url(#sub-shadow)"/>
    '''
    return wrap_svg(t, fg)


def m_sys_disk_ring(t):
    """Layered frosted glass storage platter / radial pie-ring chart (disktree / DiskUtility)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <circle cx="512" cy="512" r="268" fill="url(#g-frost-soft)" stroke="url(#g-rim)" stroke-width="5"/>
      <path d="M 512,244 A 268,268 0 0,1 780,512 L 630,512 A 118,118 0 0,0 512,394 Z" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="4.5"/>
      <path d="M 780,512 A 268,268 0 0,1 356,730 L 444,608 A 118,118 0 0,0 630,512 Z" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="4.5"/>
    </g>
    <circle cx="512" cy="512" r="96" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5" filter="url(#sub-shadow)"/>
    <circle cx="512" cy="512" r="36" fill="url(#g-accent)"/>
    '''
    return wrap_svg(t, fg)


def m_sys_printer(t):
    """Crisp front-facing frosted glass printer body with peeking paper sheet (cups / printer)."""
    fg = '''
    <g filter="url(#sub-shadow)">
      <rect x="334" y="232" width="356" height="176" rx="34" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="4.5"/>
    </g>
    <g filter="url(#fg-shadow)">
      <rect x="226" y="366" width="572" height="258" rx="64" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="5.5"/>
    </g>
    <g filter="url(#sub-shadow)">
      <rect x="334" y="538" width="356" height="248" rx="34" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="4.5"/>
      <rect x="392" y="612" width="240" height="24" rx="12" fill="url(#g-accent)" fill-opacity="0.55"/>
      <rect x="392" y="668" width="176" height="22" rx="11" fill="url(#g-accent)" fill-opacity="0.40"/>
    </g>
    <circle cx="716" cy="442" r="24" fill="url(#g-frost)"/>
    '''
    return wrap_svg(t, fg)


def m_sys_keycap(t):
    """Frosted glass keyboard keycap tile with glyph bars (fcitx / gliff)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <rect x="234" y="234" width="556" height="556" rx="96" fill="url(#g-frost-soft)" stroke="url(#g-rim)" stroke-width="5"/>
      <rect x="292" y="274" width="440" height="440" rx="72" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5"/>
    </g>
    <g filter="url(#sub-shadow)">
      <path d="M 412,598 L 512,374 L 612,598 M 446,530 L 578,530" fill="none" stroke="url(#g-accent)" stroke-width="46" stroke-linecap="round" stroke-linejoin="round"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_sys_window_panes(t):
    """Clean 2x2 symmetrical frosted glass window panes (Windows)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <rect x="236" y="236" width="256" height="256" rx="44" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5"/>
      <rect x="532" y="236" width="256" height="256" rx="44" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="5"/>
      <rect x="236" y="532" width="256" height="256" rx="44" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="5"/>
      <rect x="532" y="532" width="256" height="256" rx="44" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_sys_cloud_box(t):
    """Faceted open frosted glass diamond-box layers (Dropbox)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <path d="M 382,258 L 512,344 L 382,430 L 252,344 Z" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="4.5"/>
      <path d="M 642,258 L 772,344 L 642,430 L 512,344 Z" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="4.5"/>
      <path d="M 382,462 L 512,548 L 382,634 L 252,548 Z" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="4.5"/>
      <path d="M 642,462 L 772,548 L 642,634 L 512,548 Z" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="4.5"/>
      <path d="M 512,584 L 642,670 L 512,756 L 382,670 Z" fill="url(#g-frost-soft)" stroke="url(#g-rim)" stroke-width="4.5"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_sys_twin_cloud(t):
    """Layered plump frosted glass twin-cloud silhouette (OneDrive / GeForce NOW)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <path d="M 332,684 L 694,684 C 756,684 800,638 800,580 C 800,524 758,480 704,474 C 690,378 608,312 512,312 C 424,312 350,368 326,448 C 266,458 224,508 224,570 C 224,634 272,684 332,684 Z" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5.5"/>
      <path d="M 424,684 L 694,684 C 756,684 800,638 800,580 C 800,524 758,480 704,474 C 674,474 646,486 626,506 C 600,458 550,428 492,428 C 408,428 342,494 342,576 C 342,636 378,684 424,684 Z" fill="url(#g-accent)" fill-opacity="0.86" stroke="url(#g-rim)" stroke-width="4.5"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_sys_transfer(t):
    """Bidirectional frosted glass transfer arrows inside rounded gauge (Transmission)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <circle cx="512" cy="512" r="268" fill="url(#g-frost-soft)" stroke="url(#g-rim)" stroke-width="5"/>
      <path d="M 424,656 L 424,386 M 346,464 L 424,376 L 502,464" fill="none" stroke="url(#g-frost)" stroke-width="48" stroke-linecap="round" stroke-linejoin="round"/>
      <path d="M 600,368 L 600,638 M 522,560 L 600,648 L 678,560" fill="none" stroke="url(#g-accent)" stroke-width="48" stroke-linecap="round" stroke-linejoin="round"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_sys_check_badge(t):
    """Bold frosted glass rounded check badge (checkmate / signed)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <circle cx="512" cy="512" r="264" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5.5"/>
      <circle cx="512" cy="512" r="206" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="4.5"/>
    </g>
    <path d="M 386,522 L 474,610 L 648,424" fill="none" stroke="url(#g-frost)" stroke-width="58" stroke-linecap="round" stroke-linejoin="round" filter="url(#sub-shadow)"/>
    '''
    return wrap_svg(t, fg)


def m_sys_cards_stack(t):
    """Fanned triple frosted glass deck cards (cards / herdr)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <rect x="308" y="256" width="336" height="472" rx="54" fill="url(#g-frost-soft)" stroke="url(#g-rim)" stroke-width="4.5" transform="rotate(-14 476 512)"/>
      <rect x="344" y="256" width="336" height="472" rx="54" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="5" transform="rotate(0 512 512)"/>
      <rect x="380" y="256" width="336" height="472" rx="54" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5" transform="rotate(14 548 512)"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_sys_spark_wave(t):
    """Dynamic frosted glass starburst spark wave (hype)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <path d="M 512,216 C 534,376 648,490 808,512 C 648,534 534,648 512,808 C 490,648 376,534 216,512 C 376,490 490,376 512,216 Z" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5.5"/>
      <circle cx="512" cy="512" r="94" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="5"/>
    </g>
    '''
    return wrap_svg(t, fg)


# ---------------------------------------------------------------------------
# PRODUCTIVITY, NOTES, OFFICE, MAIL & CALENDAR
# ---------------------------------------------------------------------------

def m_doc_page_bars(t):
    """Crisp floating frosted glass document page with horizontal rule bars (plain / writer / word / startcenter)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <path d="M 304,218 L 604,218 L 748,362 L 748,746 C 748,780 720,806 686,806 L 304,806 C 270,806 244,780 244,746 L 244,278 C 244,244 270,218 304,218 Z" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5.5"/>
      <path d="M 604,218 L 604,328 C 604,348 620,362 640,362 L 748,362 Z" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="4"/>
    </g>
    <g fill="url(#g-accent)" fill-opacity="0.72">
      <rect x="326" y="424" width="328" height="32" rx="16"/>
      <rect x="326" y="498" width="276" height="28" rx="14" fill-opacity="0.54"/>
      <rect x="326" y="566" width="310" height="28" rx="14" fill-opacity="0.54"/>
      <rect x="326" y="634" width="218" height="28" rx="14" fill-opacity="0.44"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_doc_notion_block(t):
    """Architectural frosted glass page-block with bold N monolith (Notion)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <rect x="242" y="232" width="540" height="560" rx="72" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5.5"/>
    </g>
    <g filter="url(#sub-shadow)">
      <path d="M 358,668 L 358,366 L 444,366 L 598,580 L 598,366 L 672,366 L 672,668 L 588,668 L 432,452 L 432,668 Z" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="4"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_doc_pdf_bookmark(t):
    """Stacked frosted glass PDF pages with bookmark ribbon (org.gnome.Papers)."""
    fg = '''
    <g filter="url(#sub-shadow)">
      <rect x="292" y="218" width="468" height="568" rx="58" fill="url(#g-frost-soft)" stroke="url(#g-rim)" stroke-width="4.5"/>
    </g>
    <g filter="url(#fg-shadow)">
      <rect x="248" y="248" width="468" height="568" rx="58" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5.5"/>
      <path d="M 548,248 L 642,248 L 642,462 L 595,418 L 548,462 Z" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="4"/>
    </g>
    <g fill="url(#g-accent)" fill-opacity="0.52">
      <rect x="312" y="524" width="320" height="28" rx="14"/>
      <rect x="312" y="586" width="248" height="24" rx="12"/>
      <rect x="312" y="644" width="286" height="24" rx="12"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_doc_spreadsheet(t):
    """Frosted glass spreadsheet grid cells with highlighted column (Calc / Excel)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <rect x="234" y="242" width="556" height="540" rx="68" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5.5"/>
      <rect x="278" y="286" width="468" height="104" rx="30" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="4"/>
    </g>
    <g fill="url(#g-accent)" fill-opacity="0.34" stroke="url(#g-rim)" stroke-width="3">
      <rect x="278" y="418" width="218" height="148" rx="28"/>
      <rect x="528" y="418" width="218" height="148" rx="28" fill-opacity="0.68"/>
      <rect x="278" y="594" width="218" height="148" rx="28" fill-opacity="0.55"/>
      <rect x="528" y="594" width="218" height="148" rx="28"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_doc_slides(t):
    """Frosted glass presentation slide with pie-chart & bar accents (Impress / PowerPoint)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <rect x="218" y="274" width="588" height="444" rx="64" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5.5"/>
    </g>
    <g filter="url(#sub-shadow)">
      <circle cx="406" cy="496" r="118" fill="url(#g-accent-soft)" stroke="url(#g-rim)" stroke-width="4"/>
      <path d="M 406,496 L 406,378 A 118,118 0 0,1 524,496 Z" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="4"/>
      <rect x="568" y="418" width="176" height="34" rx="17" fill="url(#g-accent)" fill-opacity="0.78"/>
      <rect x="568" y="482" width="144" height="30" rx="15" fill="url(#g-accent)" fill-opacity="0.52"/>
      <rect x="568" y="542" width="164" height="30" rx="15" fill="url(#g-accent)" fill-opacity="0.42"/>
    </g>
    <rect x="434" y="744" width="156" height="28" rx="14" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="3"/>
    '''
    return wrap_svg(t, fg)


def m_doc_vector_shapes(t):
    """Overlapping frosted glass circle, triangle & square vector primitives (Draw)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <rect x="256" y="346" width="284" height="284" rx="54" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5"/>
      <circle cx="622" cy="412" r="154" fill="url(#g-accent)" fill-opacity="0.88" stroke="url(#g-rim)" stroke-width="5"/>
      <path d="M 464,458 L 728,764 L 308,764 Z" fill="url(#g-frost)" fill-opacity="0.90" stroke="url(#g-rim)" stroke-width="5" stroke-linejoin="round"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_doc_math_root(t):
    """Frosted glass square-root & formula tile (Math)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <rect x="236" y="254" width="552" height="516" rx="74" fill="url(#g-frost-soft)" stroke="url(#g-rim)" stroke-width="5"/>
      <path d="M 304,548 L 382,664 L 484,362 L 716,362" fill="none" stroke="url(#g-frost)" stroke-width="56" stroke-linecap="round" stroke-linejoin="round"/>
    </g>
    <circle cx="622" cy="566" r="78" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="5" filter="url(#sub-shadow)"/>
    '''
    return wrap_svg(t, fg)


def m_mail_envelope(t):
    """Clean frosted glass front-facing envelope with folded V-flap (Outlook / Hey / Thunderbird)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <rect x="218" y="294" width="588" height="436" rx="68" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5.5"/>
    </g>
    <g filter="url(#sub-shadow)">
      <path d="M 244,332 L 512,538 L 780,332" fill="none" stroke="url(#g-accent)" stroke-width="52" stroke-linecap="round" stroke-linejoin="round"/>
      <circle cx="694" cy="342" r="46" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="4.5"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_calendar_card(t):
    """Frosted glass calendar card with colored top header bar and 3x3 day-grid dots."""
    dots = []
    for r in range(3):
        for c in range(3):
            x = 356 + c * 156
            y = 472 + r * 112
            fill = "url(#g-accent)" if (r == 1 and c == 1) else "url(#g-accent-soft)"
            dots.append(f'<circle cx="{x}" cy="{y}" r="34" fill="{fill}" stroke="url(#g-rim)" stroke-width="3"/>')
    fg = f'''
    <g filter="url(#fg-shadow)">
      <rect x="234" y="242" width="556" height="546" rx="74" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5.5"/>
      <path d="M 308,242 L 716,242 C 757,242 790,275 790,316 L 790,388 L 234,388 L 234,316 C 234,275 267,242 308,242 Z" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="4.5"/>
    </g>
    <g fill="url(#g-frost)">
      <rect x="358" y="206" width="44" height="92" rx="22" stroke="url(#g-rim)" stroke-width="3.5"/>
      <rect x="622" y="206" width="44" height="92" rx="22" stroke="url(#g-rim)" stroke-width="3.5"/>
    </g>
    {"".join(dots)}
    '''
    return wrap_svg(t, fg)


def m_contacts_portrait(t):
    """Sculpted frosted glass portrait silhouette inside translucent ring (Contacts)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <circle cx="512" cy="512" r="270" fill="url(#g-frost-soft)" stroke="url(#g-rim)" stroke-width="5.5"/>
    </g>
    <g filter="url(#sub-shadow)">
      <circle cx="512" cy="404" r="98" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5"/>
      <path d="M 322,684 C 338,576 416,528 512,528 C 608,528 686,576 702,684 C 652,732 586,762 512,762 C 438,762 372,732 322,684 Z" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="5"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_map_pin(t):
    """Folded frosted glass map card with luminous location pin (Google Maps / AMap)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <rect x="234" y="274" width="556" height="476" rx="68" fill="url(#g-frost-soft)" stroke="url(#g-rim)" stroke-width="5"/>
      <path d="M 512,232 C 626,232 708,314 708,424 C 708,568 512,776 512,776 C 512,776 316,568 316,424 C 316,314 398,232 512,232 Z" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="5.5"/>
    </g>
    <circle cx="512" cy="422" r="76" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="4.5" filter="url(#sub-shadow)"/>
    '''
    return wrap_svg(t, fg)


def m_photos_pinwheel(t):
    """Symmetrical 4-petal pinwheel of translucent frosted glass petals (Google Photos)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <path d="M 512,512 L 512,248 A 132,132 0 0,1 644,380 L 644,512 Z" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="4.5"/>
      <path d="M 512,512 L 776,512 A 132,132 0 0,1 644,644 L 512,644 Z" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="4.5"/>
      <path d="M 512,512 L 512,776 A 132,132 0 0,1 380,644 L 380,512 Z" fill="url(#g-accent2)" stroke="url(#g-rim)" stroke-width="4.5"/>
      <path d="M 512,512 L 248,512 A 132,132 0 0,1 380,380 L 512,380 Z" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="4.5"/>
    </g>
    <circle cx="512" cy="512" r="46" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="4"/>
    '''
    return wrap_svg(t, fg)


# ---------------------------------------------------------------------------
# COMMUNICATION & SOCIAL
# ---------------------------------------------------------------------------

def m_comm_hash_weave(t):
    """4-bar translucent glass hash-weave capsules (Slack)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <rect x="356" y="236" width="96" height="552" rx="48" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="4.5"/>
      <rect x="572" y="236" width="96" height="552" rx="48" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="4.5"/>
      <rect x="236" y="356" width="552" height="96" rx="48" fill="url(#g-accent2)" fill-opacity="0.88" stroke="url(#g-rim)" stroke-width="4.5"/>
      <rect x="236" y="572" width="552" height="96" rx="48" fill="url(#g-frost)" fill-opacity="0.90" stroke="url(#g-rim)" stroke-width="4.5"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_comm_visor_chat(t):
    """Playful rounded frosted glass dual-visor chat-controller bubble (Discord)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <path d="M 284,334 C 378,282 646,282 740,334 C 788,412 806,548 776,658 C 708,712 632,732 586,732 L 552,684 C 526,690 498,690 472,684 L 438,732 C 392,732 316,712 248,658 C 218,548 236,412 284,334 Z" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5.5"/>
    </g>
    <g filter="url(#sub-shadow)">
      <circle cx="424" cy="512" r="56" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="4"/>
      <circle cx="600" cy="512" r="56" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="4"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_comm_speech_halo(t):
    """Clean frosted glass speech bubble with delicate dashed outer halo (Signal / WhatsApp)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <circle cx="512" cy="512" r="276" fill="none" stroke="url(#g-frost-soft)" stroke-width="24" stroke-dasharray="56 36" stroke-linecap="round"/>
      <path d="M 512,286 C 646,286 748,382 748,504 C 748,626 646,722 512,722 C 470,722 430,712 396,696 L 288,734 L 320,636 C 292,598 276,552 276,504 C 276,382 378,286 512,286 Z" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5.5"/>
    </g>
    <g fill="url(#g-accent)">
      <circle cx="424" cy="504" r="30"/>
      <circle cx="512" cy="504" r="30"/>
      <circle cx="600" cy="504" r="30"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_comm_twin_bubbles(t):
    """Twin overlapping frosted glass chat bubbles (Messages / WeChat)."""
    fg = '''
    <g filter="url(#sub-shadow)">
      <rect x="232" y="274" width="436" height="332" rx="124" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5"/>
    </g>
    <g filter="url(#fg-shadow)">
      <rect x="356" y="424" width="436" height="326" rx="124" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="5.5"/>
    </g>
    <g fill="url(#g-frost)">
      <circle cx="486" cy="588" r="28"/>
      <circle cx="574" cy="588" r="28"/>
      <circle cx="662" cy="588" r="28"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_comm_paper_glider(t):
    """Sleek geometric frosted glass folded paper-glider dart (Telegram / DingTalk)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <path d="M 224,492 L 784,264 L 664,768 L 496,614 Z" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5.5" stroke-linejoin="round"/>
      <path d="M 784,264 L 496,614 L 444,744 L 418,568 Z" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="4.5" stroke-linejoin="round"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_comm_collab_teams(t):
    """Layered frosted glass dual-person collaboration badge (Microsoft Teams)."""
    fg = '''
    <g filter="url(#sub-shadow)">
      <circle cx="634" cy="368" r="78" fill="url(#g-frost-soft)" stroke="url(#g-rim)" stroke-width="4.5"/>
      <rect x="524" y="468" width="248" height="248" rx="74" fill="url(#g-frost-soft)" stroke="url(#g-rim)" stroke-width="4.5"/>
    </g>
    <g filter="url(#fg-shadow)">
      <circle cx="436" cy="356" r="92" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5"/>
      <rect x="256" y="476" width="360" height="274" rx="92" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="5.5"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_comm_video_cam(t):
    """Sleek frosted glass cinema camera body with angled lens cone (Zoom)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <rect x="216" y="346" width="398" height="332" rx="78" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5.5"/>
      <path d="M 636,442 L 798,354 C 810,348 820,356 820,372 L 820,652 C 820,668 810,676 798,670 L 636,582 Z" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="5"/>
    </g>
    <circle cx="414" cy="512" r="78" fill="url(#g-accent-soft)" stroke="url(#g-rim)" stroke-width="4"/>
    '''
    return wrap_svg(t, fg)


def m_social_x_beams(t):
    """Interlocking frosted glass diagonal X beams (X)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <path d="M 272,256 L 386,256 L 752,768 L 638,768 Z" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5"/>
      <path d="M 638,256 L 752,256 L 386,768 L 272,768 Z" fill="url(#g-accent)" fill-opacity="0.90" stroke="url(#g-rim)" stroke-width="5"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_social_play_screen(t):
    """Rounded frosted glass cinema screen with centered translucent play prism (YouTube)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <rect x="208" y="302" width="608" height="420" rx="112" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5.5"/>
    </g>
    <g filter="url(#sub-shadow)">
      <path d="M 442,402 L 642,512 L 442,622 Z" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="5" stroke-linejoin="round"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_social_retro_tv(t):
    """Cute minimalist frosted glass retro TV frame with twin V-antennas (Bilibili)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <line x1="364" y1="224" x2="454" y2="334" stroke="url(#g-frost)" stroke-width="34" stroke-linecap="round"/>
      <line x1="660" y1="224" x2="570" y2="334" stroke="url(#g-frost)" stroke-width="34" stroke-linecap="round"/>
      <rect x="228" y="324" width="568" height="436" rx="92" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5.5"/>
    </g>
    <g filter="url(#sub-shadow)">
      <rect x="358" y="476" width="84" height="48" rx="24" fill="url(#g-accent)" transform="rotate(-12 400 500)"/>
      <rect x="582" y="476" width="84" height="48" rx="24" fill="url(#g-accent)" transform="rotate(12 624 500)"/>
      <path d="M 454,606 Q 512,654 570,606" fill="none" stroke="url(#g-accent)" stroke-width="28" stroke-linecap="round"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_social_broadcast_eye(t):
    """Frosted glass broadcast lens with radiating signal arcs (Weibo)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <path d="M 604,244 A 268,268 0 0,1 780,420" fill="none" stroke="url(#g-frost)" stroke-width="34" stroke-linecap="round"/>
      <path d="M 594,328 A 178,178 0 0,1 698,432" fill="none" stroke="url(#g-accent)" stroke-width="32" stroke-linecap="round"/>
      <ellipse cx="468" cy="566" rx="236" ry="184" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5.5"/>
    </g>
    <circle cx="468" cy="566" r="98" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="4.5" filter="url(#sub-shadow)"/>
    <circle cx="440" cy="538" r="34" fill="url(#g-frost)"/>
    '''
    return wrap_svg(t, fg)


# ---------------------------------------------------------------------------
# MEDIA, CREATIVE & 3D
# ---------------------------------------------------------------------------

def m_media_sound_disc(t):
    """Frosted glass acoustic disc with 3 curved translucent soundwave arcs (Spotify)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <circle cx="512" cy="512" r="272" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5.5"/>
    </g>
    <g fill="none" stroke="url(#g-accent)" stroke-linecap="round" filter="url(#sub-shadow)">
      <path d="M 332,426 Q 512,366 692,438" stroke-width="44"/>
      <path d="M 366,522 Q 512,474 658,532" stroke-width="38"/>
      <path d="M 404,612 Q 512,576 620,620" stroke-width="32"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_media_flow_wave(t):
    """Flowing twin frosted glass audio ribbon over luminous orb (FlowTunes)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <circle cx="512" cy="512" r="236" fill="url(#g-frost-soft)" stroke="url(#g-rim)" stroke-width="5"/>
      <path d="M 224,524 C 316,356 422,356 512,512 C 602,668 708,668 800,500" fill="none" stroke="url(#g-frost)" stroke-width="54" stroke-linecap="round"/>
      <path d="M 224,584 C 316,416 422,416 512,572 C 602,728 708,728 800,560" fill="none" stroke="url(#g-accent)" stroke-width="42" stroke-linecap="round"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_media_play_ring(t):
    """Concentric frosted glass media ring with crisp play prism (mpv)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <circle cx="512" cy="512" r="272" fill="url(#g-frost-soft)" stroke="url(#g-rim)" stroke-width="5.5"/>
      <circle cx="512" cy="512" r="196" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5"/>
    </g>
    <path d="M 456,412 L 622,512 L 456,612 Z" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="4.5" stroke-linejoin="round" filter="url(#sub-shadow)"/>
    '''
    return wrap_svg(t, fg)


def m_media_cone(t):
    """Sculpted front-facing frosted glass striped beacon cone (VLC)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <rect x="242" y="684" width="540" height="82" rx="41" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5"/>
      <path d="M 456,238 L 568,238 L 716,696 L 308,696 Z" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="5" stroke-linejoin="round"/>
      <path d="M 412,380 L 612,380 L 642,472 L 382,472 Z" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="4"/>
      <path d="M 354,558 L 670,558 L 696,638 L 328,638 Z" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="4"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_media_cinema_n(t):
    """Bold folded frosted glass vertical ribbon-N cinema curtain (Netflix)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <rect x="302" y="232" width="124" height="560" rx="34" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="4.5"/>
      <rect x="598" y="232" width="124" height="560" rx="34" fill="url(#g-frost-soft)" stroke="url(#g-rim)" stroke-width="4.5"/>
      <path d="M 316,236 L 434,236 L 708,788 L 590,788 Z" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="5"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_media_studio_blades(t):
    """Triple interlocking frosted glass studio aperture blades (OBS Studio)."""
    blades = []
    for i in range(3):
        ang = i * 120
        fill = "url(#g-accent)" if i == 0 else "url(#g-frost)"
        blades.append(
            f'<path d="M 512,248 C 632,248 708,334 684,444 C 660,542 562,576 476,542 C 546,512 586,442 574,368 C 564,312 542,274 512,248 Z" fill="{fill}" stroke="url(#g-rim)" stroke-width="4.5" transform="rotate({ang} 512 512)"/>'
        )
    fg = f'''
    <g filter="url(#fg-shadow)">
      <circle cx="512" cy="512" r="272" fill="url(#g-frost-soft)" stroke="url(#g-rim)" stroke-width="5"/>
      {"".join(blades)}
    </g>
    <circle cx="512" cy="512" r="64" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="4"/>
    '''
    return wrap_svg(t, fg)


def m_creative_palette(t):
    """Sculpted frosted glass artist palette with translucent paint drops (Pinta)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <path d="M 512,242 C 674,242 786,348 786,492 C 786,584 722,636 648,636 C 602,636 582,662 588,704 C 594,748 564,782 512,782 C 350,782 238,672 238,512 C 238,354 356,242 512,242 Z" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5.5"/>
    </g>
    <g filter="url(#sub-shadow)">
      <circle cx="386" cy="418" r="46" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="3.5"/>
      <circle cx="526" cy="364" r="46" fill="url(#g-accent2)" stroke="url(#g-rim)" stroke-width="3.5"/>
      <circle cx="654" cy="442" r="46" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="3.5"/>
      <circle cx="364" cy="566" r="46" fill="url(#g-accent2)" stroke="url(#g-rim)" stroke-width="3.5"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_creative_bezier_nib(t):
    """Frosted glass bezier-curve pen nib & control handles (Inkscape)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <path d="M 272,344 C 368,248 656,248 752,344" fill="none" stroke="url(#g-frost-soft)" stroke-width="26" stroke-linecap="round"/>
      <circle cx="272" cy="344" r="34" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="4"/>
      <circle cx="752" cy="344" r="34" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="4"/>
      <path d="M 512,286 L 678,566 L 598,748 L 426,748 L 346,566 Z" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5.5" stroke-linejoin="round"/>
    </g>
    <line x1="512" y1="286" x2="512" y2="546" stroke="url(#g-accent)" stroke-width="24" stroke-linecap="round"/>
    <circle cx="512" cy="564" r="48" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="4.5" filter="url(#sub-shadow)"/>
    '''
    return wrap_svg(t, fg)


def m_creative_3d_axes(t):
    """Frosted glass 3D viewport sphere with intersecting orbital axes (Blender)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <ellipse cx="512" cy="512" rx="284" ry="126" fill="none" stroke="url(#g-frost)" stroke-width="38" transform="rotate(-24 512 512)"/>
      <circle cx="512" cy="512" r="192" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="5.5"/>
    </g>
    <circle cx="512" cy="512" r="88" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="4.5" filter="url(#sub-shadow)"/>
    <circle cx="512" cy="512" r="36" fill="url(#g-accent)"/>
    '''
    return wrap_svg(t, fg)


def m_creative_capsules(t):
    """Stacked translucent geometric capsules (Figma)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <rect x="336" y="232" width="176" height="176" rx="88" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="4.5"/>
      <rect x="512" y="232" width="176" height="176" rx="88" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="4.5"/>
      <rect x="336" y="424" width="176" height="176" rx="88" fill="url(#g-accent2)" stroke="url(#g-rim)" stroke-width="4.5"/>
      <circle cx="600" cy="512" r="88" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="4.5"/>
      <rect x="336" y="616" width="176" height="176" rx="88" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="4.5"/>
    </g>
    '''
    return wrap_svg(t, fg)


# ---------------------------------------------------------------------------
# GAMING
# ---------------------------------------------------------------------------

def m_game_crank_nodes(t):
    """Precision mechanical frosted glass crank-arm & dual gear-nodes (Steam)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <circle cx="512" cy="512" r="270" fill="url(#g-frost-soft)" stroke="url(#g-rim)" stroke-width="5"/>
      <line x1="364" y1="628" x2="604" y2="412" stroke="url(#g-frost)" stroke-width="76" stroke-linecap="round"/>
      <circle cx="604" cy="412" r="108" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5"/>
      <circle cx="604" cy="412" r="56" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="4"/>
      <circle cx="364" cy="628" r="84" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="5"/>
      <circle cx="364" cy="628" r="36" fill="url(#g-frost)"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_game_joystick(t):
    """Classic frosted glass arcade joystick & button orb (Lutris)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <rect x="234" y="576" width="556" height="186" rx="74" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5.5"/>
      <rect x="478" y="378" width="68" height="224" rx="34" fill="url(#g-frost-soft)" stroke="url(#g-rim)" stroke-width="4.5"/>
      <circle cx="512" cy="346" r="108" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="5.5"/>
    </g>
    <circle cx="484" cy="316" r="34" fill="url(#g-frost)" fill-opacity="0.65"/>
    <circle cx="688" cy="668" r="34" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="3.5"/>
    '''
    return wrap_svg(t, fg)


def m_game_plasma_orbits(t):
    """Triple intertwined frosted glass orbital plasma rings (Battle.net)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <ellipse cx="512" cy="512" rx="284" ry="108" fill="none" stroke="url(#g-frost)" stroke-width="34" transform="rotate(0 512 512)"/>
      <ellipse cx="512" cy="512" rx="284" ry="108" fill="none" stroke="url(#g-accent)" stroke-width="34" transform="rotate(60 512 512)"/>
      <ellipse cx="512" cy="512" rx="284" ry="108" fill="none" stroke="url(#g-frost)" stroke-width="34" transform="rotate(120 512 512)"/>
    </g>
    <circle cx="512" cy="512" r="78" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="5" filter="url(#sub-shadow)"/>
    '''
    return wrap_svg(t, fg)


def m_game_voxel_cube(t):
    """Clean front-facing isometric frosted glass voxel cube (Minecraft)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <path d="M 512,218 L 764,364 L 512,512 L 260,364 Z" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="5" stroke-linejoin="round"/>
      <path d="M 260,364 L 512,512 L 512,806 L 260,658 Z" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5" stroke-linejoin="round"/>
      <path d="M 764,364 L 512,512 L 512,806 L 764,658 Z" fill="url(#g-frost-soft)" stroke="url(#g-rim)" stroke-width="5" stroke-linejoin="round"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_game_pixel_invader(t):
    """Geometric frosted glass retro pixel-invader emblem (RetroArch)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <rect x="268" y="388" width="488" height="218" rx="54" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5.5"/>
      <rect x="336" y="294" width="76" height="114" rx="28" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="4"/>
      <rect x="612" y="294" width="76" height="114" rx="28" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="4"/>
      <rect x="326" y="596" width="96" height="114" rx="32" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="4"/>
      <rect x="602" y="596" width="96" height="114" rx="32" fill="url(#g-accent)" stroke="url(#g-rim)" stroke-width="4"/>
    </g>
    <g fill="url(#g-accent)">
      <rect x="366" y="458" width="74" height="74" rx="22"/>
      <rect x="584" y="458" width="74" height="74" rx="22"/>
    </g>
    '''
    return wrap_svg(t, fg)


def m_game_x_sphere(t):
    """Frosted glass sphere with crisp intersecting diagonal X-ribbons (Xbox Cloud Gaming)."""
    fg = '''
    <g filter="url(#fg-shadow)">
      <circle cx="512" cy="512" r="270" fill="url(#g-frost)" stroke="url(#g-rim)" stroke-width="5.5"/>
    </g>
    <g fill="none" stroke="url(#g-accent)" stroke-width="54" stroke-linecap="round" filter="url(#sub-shadow)">
      <path d="M 334,334 Q 512,486 690,690"/>
      <path d="M 690,334 Q 512,486 334,690"/>
    </g>
    '''
    return wrap_svg(t, fg)
