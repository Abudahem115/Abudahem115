"""Builds every graphic in Abudahem115's GitHub profile README
using the exact Victor Studios visual system (palette, layout, animations, icons).

Run: python tools/build.py
Outputs go to assets/dark and assets/light (hero.svg and cta.svg are shared).
"""

from html import escape
from pathlib import Path
import re
import textwrap

ROOT = Path(__file__).resolve().parent.parent
TOOLS = ROOT / "tools"
OUT = ROOT / "assets"
DARK_DIR = OUT / "dark"
LIGHT_DIR = OUT / "light"

for d in (OUT, DARK_DIR, LIGHT_DIR):
    d.mkdir(parents=True, exist_ok=True)

# Victor Studios palette
ORANGE = "#ff6a00"
INK = "#0b0c10"
CREAM = "#f7f0dc"
INDIGO_DEEP = "#1e1670"
PINK = "#f472b6"
VIOLET = "#a855f7"
CYAN = "#22d3ee"

THEMES = {
    "dark": dict(
        bg="#0e0f14",
        card="#13141b",
        card2="#181a23",
        line="rgba(255,255,255,0.09)",
        text="#f7f0dc",
        muted="#9aa0ad",
        chip="#1d1f2a",
        chiptext="#d9dbe2",
        tile="#1b1d27",
    ),
    "light": dict(
        bg="#fbf8f1",
        card="#ffffff",
        card2="#f6f1e4",
        line="rgba(11,12,16,0.10)",
        text="#0b0c10",
        muted="#5d6270",
        chip="#f2ecdd",
        chiptext="#2a2d36",
        tile="#f4efe3",
    ),
}

SANS = "'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "'JetBrains Mono', 'Fira Code', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
DISPLAY = "'Oxanium', 'Inter', 'Segoe UI', sans-serif"

GLOBE = (
    "M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20Zm6.9 6h-2.95a15.7 15.7 0 0 0-1.38-3.56A8.03 8.03 0 0 1 "
    "18.9 8ZM12 4.04c.83 1.2 1.48 2.53 1.91 3.96h-3.82c.43-1.43 1.08-2.76 1.91-3.96ZM4.26 14a8.2 8.2 0 0 1 "
    "0-4h3.38a16.5 16.5 0 0 0 0 4H4.26Zm.84 2h2.95c.32 1.25.78 2.45 1.38 3.56A7.99 7.99 0 0 1 5.1 16Zm2.95-8"
    "H5.1a7.99 7.99 0 0 1 4.33-3.56A15.7 15.7 0 0 0 8.05 8ZM12 19.96A14.1 14.1 0 0 1 10.09 16h3.82A14.1 14.1 0 "
    "0 1 12 19.96ZM14.34 14H9.66a14.7 14.7 0 0 1 0-4h4.68a14.7 14.7 0 0 1 0 4Zm.25 5.56c.6-1.11 1.06-2.31 1.38"
    "-3.56h2.95a8.03 8.03 0 0 1-4.33 3.56ZM16.36 14a16.5 16.5 0 0 0 0-4h3.38a8.2 8.2 0 0 1 0 4h-3.38Z"
)
GITHUB_ICON = (
    "M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04"
    "-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838"
    " 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93"
    " 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006"
    " 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61"
    "-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24"
    " 17.592 24 12.297c0-6.627-5.373-12-12-12"
)
SHIELD_ICON = "M12 2L4 5v6.09c0 5.05 3.41 9.76 8 10.91 4.59-1.15 8-5.86 8-10.91V5l-8-3zm-1 14l-4-4 1.41-1.41L11 13.17l5.59-5.59L18 9l-7 7z"
CPU_ICON = "M9 2v2H7v2H5v2H3v2h2v4H3v2h2v2h2v2h2v2h2v-2h2v2h2v-2h2v-2h2v-2h2v-2h-2v-4h2V8h-2V6h-2V4h-2V2h-2v2h-2V2H9zm0 6h6v8H9V8z"
DOC_ICON = "M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8l-6-6zm2 16H8v-2h8v2zm0-4H8v-2h8v2zm-3-5V3.5L18.5 9H13z"
MAIL_ICON = "M20 4H4c-1.1 0-2 .9-2 2v12c0 1.1.9 2 2 2h16c1.1 0 2-.9 2-2V6c0-1.1-.9-2-2-2zm0 4l-8 5-8-5V6l8 5 8-5v2z"


def icon_path(name: str) -> str:
    src = (TOOLS / "icons" / f"{name}.svg").read_text(encoding="utf-8")
    m = re.search(r'<path[^>]*d="([^"]+)"', src)
    return m.group(1) if m else GLOBE


def icon(name: str, x: float, y: float, size: float, fill: str) -> str:
    s = size / 24
    return f'<path transform="translate({x} {y}) scale({s:.4f})" d="{icon_path(name)}" fill="{fill}"/>'


def raw_icon(d: str, x: float, y: float, size: float, fill: str) -> str:
    s = size / 24
    return f'<path transform="translate({x} {y}) scale({s:.4f})" d="{d}" fill="{fill}"/>'


def save(content: str, *parts: str) -> int:
    p = OUT.joinpath(*parts)
    p.parent.mkdir(parents=True, exist_ok=True)
    data = content.strip() + "\n"
    p.write_text(data, encoding="utf-8")
    return len(data)


def approx_w(s: str, size: float, factor: float = 0.56) -> float:
    return len(s) * size * factor


def hero() -> str:
    W, H = 1280, 560
    chips = [
        ("Next.js", "nextdotjs", 825, 165, 0.0),
        ("Flutter", "flutter", 1105, 130, 1.5),
        ("Python", "python", 835, 390, 3.0),
        ("n8n", "n8n", 1110, 425, 4.5),
    ]
    chip_svg = []
    for label, ic, x, y, delay in chips:
        w = int(approx_w(label, 17, 0.58) + 64)
        chip_svg.append(
            f'<g class="float" style="animation-delay:-{delay}s">'
            f'<rect x="{x}" y="{y}" width="{w}" height="44" rx="22" fill="#ffffff" fill-opacity="0.08" stroke="#ffffff" stroke-opacity="0.18"/>'
            f'{icon(ic, x + 16, y + 12, 20, CREAM)}'
            f'<text x="{x + 44}" y="{y + 28}" font-family="{SANS}" font-size="17" font-weight="600" fill="{CREAM}">{escape(label)}</text>'
            f'</g>'
        )

    phrases = [
        "Full-Stack Web Apps",
        "Embedded AIoT Systems",
        "Static Security Tools",
        "Edge AI & Mobile Apps",
    ]
    px = 310
    period, slot = 16, 4
    tw_defs = []
    tw_groups = []
    for i, ph in enumerate(phrases):
        full_w = approx_w(ph, 32, 0.55)
        n = len(ph)
        t_type, t_hold, t_del = 1.6, 3.0, 3.6
        vals, keys = [], []
        for k in range(n + 1):
            vals.append(full_w * k / n)
            keys.append(t_type * k / n)
        vals.append(full_w)
        keys.append(t_hold)
        for k in range(n, -1, -1):
            vals.append(full_w * k / n)
            keys.append(t_hold + (t_del - t_hold) * (n - k) / n)
        vals.append(0)
        keys.append(period)
        kt = ";".join(f"{k / period:.4f}" for k in keys)
        vv = ";".join(f"{v:.1f}" for v in vals)
        cx = ";".join(f"{px + v + 4:.1f}" for v in vals)
        tw_defs.append(
            f'<clipPath id="tw{i}"><rect x="{px}" y="290" height="44" width="0">'
            f'<animate attributeName="width" values="{vv}" keyTimes="{kt}" calcMode="discrete" dur="{period}s" begin="{i * slot}s" repeatCount="indefinite"/>'
            f'</rect></clipPath>'
        )
        tw_groups.append(
            f'<g clip-path="url(#tw{i})"><text x="{px}" y="322" font-family="{SANS}" font-size="32" font-weight="600" fill="{ORANGE}">{escape(ph)}</text></g>'
            f'<rect x="-20" y="296" width="3" height="34" fill="{ORANGE}" opacity="0">'
            f'<animate attributeName="x" values="{cx}" keyTimes="{kt}" calcMode="discrete" dur="{period}s" begin="{i * slot}s" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;{t_del / period:.4f};{t_del / period + 0.001:.4f};1" calcMode="discrete" dur="{period}s" begin="{i * slot}s" repeatCount="indefinite"/></rect>'
        )

    stats = [("20+", "REPOS"), ("200+", "SAAS USERS"), ("#2", "NCSA CTF"), ("4", "LANGUAGES")]
    stat_svg = []
    for k, (num, lab) in enumerate(stats):
        x = 56 + k * 168
        stat_svg.append(
            f'<g class="up" style="animation-delay:{0.5 + k * 0.12:.2f}s">'
            f'<rect x="{x}" y="446" width="152" height="80" rx="16" fill="#ffffff" fill-opacity="0.06" stroke="#ffffff" stroke-opacity="0.12"/>'
            f'<text x="{x + 18}" y="488" font-family="{DISPLAY}" font-size="34" font-weight="700" fill="{CREAM}">{escape(num)}</text>'
            f'<text x="{x + 18}" y="512" font-family="{MONO}" font-size="11" font-weight="500" letter-spacing="1.5" fill="#b9b3c9">{escape(lab)}</text>'
            f'</g>'
        )

    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
  <defs>
    <clipPath id="frame"><rect width="{W}" height="{H}" rx="28"/></clipPath>
    <radialGradient id="gIndigo" cx="0.22" cy="0.05" r="0.75">
      <stop offset="0" stop-color="#3b22b8" stop-opacity="0.95"/>
      <stop offset="0.45" stop-color="{INDIGO_DEEP}" stop-opacity="0.55"/>
      <stop offset="1" stop-color="{INK}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="gOrange" cx="0.62" cy="1.05" r="0.55">
      <stop offset="0" stop-color="{ORANGE}" stop-opacity="0.75"/>
      <stop offset="0.5" stop-color="#b8430a" stop-opacity="0.25"/>
      <stop offset="1" stop-color="{INK}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="gHalo" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="{ORANGE}" stop-opacity="0.48"/>
      <stop offset="1" stop-color="{ORANGE}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="gName" x1="0" x2="1">
      <stop offset="0" stop-color="{ORANGE}"/>
      <stop offset="0.55" stop-color="{PINK}"/>
      <stop offset="1" stop-color="{VIOLET}"/>
    </linearGradient>
    <pattern id="grid" width="48" height="48" patternUnits="userSpaceOnUse">
      <path d="M48 0H0V48" fill="none" stroke="#ffffff" stroke-opacity="0.045"/>
    </pattern>
    {"".join(tw_defs)}
    <style>
      .up{{opacity:0;animation:up .9s cubic-bezier(.2,.7,.2,1) forwards}}
      @keyframes up{{from{{opacity:0;transform:translateY(14px)}}to{{opacity:1;transform:none}}}}
      .float{{animation:float 6s ease-in-out infinite}}
      @keyframes float{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-10px)}}}}
      .pulse{{animation:pulse 2s ease-out infinite;transform-origin:center;transform-box:fill-box}}
      @keyframes pulse{{0%{{opacity:.8;transform:scale(1)}}100%{{opacity:0;transform:scale(2.6)}}}}
    </style>
  </defs>

  <g clip-path="url(#frame)">
    <rect width="{W}" height="{H}" fill="{INK}"/>
    <rect width="{W}" height="{H}" fill="url(#grid)"/>
    <rect width="{W}" height="{H}" fill="url(#gIndigo)"/>
    <rect width="{W}" height="{H}" fill="url(#gOrange)"/>

    <!-- Right-side Halo + System HUD Core Graphic -->
    <circle cx="1015" cy="300" r="240" fill="url(#gHalo)"/>
    <g transform="translate(885, 175)">
      <rect x="0" y="0" width="260" height="215" rx="20" fill="#0b0c10" fill-opacity="0.72" stroke="#ffffff" stroke-opacity="0.14"/>
      <circle cx="22" cy="22" r="5" fill="#ef4444"/>
      <circle cx="38" cy="22" r="5" fill="#f59e0b"/>
      <circle cx="54" cy="22" r="5" fill="#22c55e"/>
      <text x="72" y="26" font-family="{MONO}" font-size="11" fill="#9aa0ad">sys.telemetry</text>
      <line x1="0" y1="42" x2="260" y2="42" stroke="#ffffff" stroke-opacity="0.08"/>
      <text x="18" y="70" font-family="{MONO}" font-size="12" fill="{ORANGE}">$ whoami</text>
      <text x="18" y="92" font-family="{MONO}" font-size="12" fill="{CREAM}">abudahem115 · CS @ YRU</text>
      <text x="18" y="120" font-family="{MONO}" font-size="12" fill="{ORANGE}">$ role --current</text>
      <text x="18" y="142" font-family="{MONO}" font-size="12" fill="{CREAM}">Intern @ Gravitech Group</text>
      <text x="18" y="170" font-family="{MONO}" font-size="12" fill="{ORANGE}">$ focus</text>
      <text x="18" y="192" font-family="{MONO}" font-size="12" fill="#4ade80">Web · ESP32 · AEGis SAST</text>
    </g>

    {"".join(chip_svg)}

    <!-- Top bar -->
    <rect x="48" y="40" width="48" height="48" rx="14" fill="{ORANGE}"/>
    <text x="72" y="71" text-anchor="middle" font-family="{DISPLAY}" font-size="22" font-weight="800" fill="#ffffff">AM</text>
    <text x="112" y="61" font-family="{MONO}" font-size="15" font-weight="600" letter-spacing="3" fill="{CREAM}">ABUDAHEM115</text>
    <text x="112" y="82" font-family="{MONO}" font-size="13" fill="#b9b3c9">abudahem.me</text>

    <rect x="936" y="44" width="296" height="40" rx="20" fill="#000" fill-opacity="0.35" stroke="#ffffff" stroke-opacity="0.15"/>
    <circle cx="960" cy="64" r="5" fill="#25d366"/>
    <circle class="pulse" cx="960" cy="64" r="5" fill="#25d366"/>
    <text x="976" y="69" font-family="{SANS}" font-size="15" font-weight="500" fill="{CREAM}">Available for opportunities</text>

    <!-- Headline -->
    <g class="up" style="animation-delay:.1s">
      <text x="56" y="158" font-family="{MONO}" font-size="15" font-weight="500" letter-spacing="3" fill="{ORANGE}">FULL-STACK · AIOT · SECURITY</text>
    </g>
    <g class="up" style="animation-delay:.25s">
      <text x="52" y="256" font-family="{SANS}" font-size="88" font-weight="800" letter-spacing="-3" fill="{CREAM}">Meet <tspan fill="url(#gName)">Abudahem</tspan></text>
    </g>

    <!-- Typewriter -->
    <text x="56" y="322" font-family="{SANS}" font-size="32" font-weight="500" fill="#d6d2e4">I design &amp; build </text>
    {"".join(tw_groups)}

    <!-- Intro -->
    <text x="56" y="374" font-family="{SANS}" font-size="20" font-weight="400" fill="#b9b3c9">CS student &amp; Full-Stack Intern shipping production web apps,</text>
    <text x="56" y="404" font-family="{SANS}" font-size="20" font-weight="400" fill="#b9b3c9">Modbus/ESP32 hardware networks, and static security analyzers.</text>

    {"".join(stat_svg)}
  </g>
  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="28" fill="none" stroke="#ffffff" stroke-opacity="0.10"/>
</svg>
"""


def section(t: dict, num: str, label: str, title: str, note: str) -> str:
    W, H = 1280, 116
    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
  <defs>
    <linearGradient id="ln" x1="0" x2="1">
      <stop offset="0" stop-color="{ORANGE}"/>
      <stop offset="0.35" stop-color="{ORANGE}" stop-opacity="0.25"/>
      <stop offset="1" stop-color="{ORANGE}" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <text x="4" y="34" font-family="{MONO}" font-size="15" font-weight="500" letter-spacing="3" fill="{ORANGE}">{escape(num)} / {escape(label)}</text>
  <text x="0" y="86" font-family="{SANS}" font-size="44" font-weight="800" letter-spacing="-1" fill="{t['text']}">{escape(title)}</text>
  <text x="{W - 4}" y="86" text-anchor="end" font-family="{SANS}" font-size="18" font-weight="400" fill="{t['muted']}">{escape(note)}</text>
  <rect x="0" y="108" width="{W}" height="2" fill="url(#ln)"/>
</svg>
"""


def pill(t: dict, label: str, ic: str) -> str:
    w = int(approx_w(label, 16, 0.56) + 66)
    if ic == "globe":
        ic_svg = raw_icon(GLOBE, 18, 13, 20, ORANGE)
    elif ic == "github":
        ic_svg = raw_icon(GITHUB_ICON, 18, 13, 20, ORANGE)
    elif ic == "doc":
        ic_svg = raw_icon(DOC_ICON, 18, 13, 20, ORANGE)
    elif ic == "mail":
        ic_svg = raw_icon(MAIL_ICON, 18, 13, 20, ORANGE)
    else:
        ic_svg = icon(ic, 18, 13, 20, ORANGE)
    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="46" viewBox="0 0 {w} 46">
  <rect x="0.5" y="0.5" width="{w - 1}" height="45" rx="23" fill="{t['card']}" stroke="{t['line']}"/>
  {ic_svg}
  <text x="46" y="29" font-family="{SANS}" font-size="16" font-weight="600" fill="{t['text']}">{escape(label)}</text>
</svg>
"""


def now_strip(t: dict) -> str:
    W, H = 1280, 76
    msg = "Interning @ Gravitech Group · Building AEGis SAST CLI & ESP32 Modbus AIoT systems."
    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
  <defs>
    <style>
      .pulse{{animation:pulse 2s ease-out infinite;transform-origin:center;transform-box:fill-box}}
      @keyframes pulse{{0%{{opacity:.8;transform:scale(1)}}100%{{opacity:0;transform:scale(2.6)}}}}
    </style>
  </defs>
  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="38" fill="{t['card']}" stroke="{t['line']}"/>
  <rect x="14" y="14" width="96" height="48" rx="24" fill="{ORANGE}"/>
  <text x="62" y="44" text-anchor="middle" font-family="{MONO}" font-size="16" font-weight="600" letter-spacing="3" fill="#ffffff">NOW</text>
  <circle cx="140" cy="38" r="5" fill="#25d366"/>
  <circle class="pulse" cx="140" cy="38" r="5" fill="#25d366"/>
  <text x="160" y="44" font-family="{SANS}" font-size="18" font-weight="500" fill="{t['text']}">{escape(msg)}</text>
</svg>
"""


def product_card(t: dict, name: str, tag_code: str, tagline: str, chips: list[str], url_label: str, accent: str) -> str:
    W, H = 412, 560
    lines = textwrap.wrap(tagline, width=38)[:3]
    desc_svg = "".join(
        f'<text x="28" y="{398 + j * 25}" font-family="{SANS}" font-size="17" fill="{t["muted"]}">{escape(ln)}</text>'
        for j, ln in enumerate(lines)
    )
    cx = 28
    chip_svg = []
    for ch in chips:
        cw = int(approx_w(ch, 13, 0.62) + 22)
        chip_svg.append(
            f'<rect x="{cx}" y="470" width="{cw}" height="28" rx="14" fill="{t["chip"]}"/>'
            f'<text x="{cx + 11}" y="489" font-family="{MONO}" font-size="13" fill="{t["chiptext"]}">{escape(ch)}</text>'
        )
        cx += cw + 8

    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
  <defs>
    <clipPath id="cf"><rect width="{W}" height="{H}" rx="24"/></clipPath>
    <radialGradient id="cg" cx="0.5" cy="0.35" r="0.65">
      <stop offset="0" stop-color="{accent}" stop-opacity="0.35"/>
      <stop offset="1" stop-color="{INK}" stop-opacity="0"/>
    </radialGradient>
    <pattern id="pd" width="24" height="24" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="1" fill="#ffffff" fill-opacity="0.08"/>
    </pattern>
  </defs>
  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="24" fill="{t['card']}" stroke="{t['line']}"/>
  <g clip-path="url(#cf)">
    <rect x="0" y="0" width="{W}" height="309" fill="{INK}"/>
    <rect x="0" y="0" width="{W}" height="309" fill="url(#pd)"/>
    <rect x="0" y="0" width="{W}" height="309" fill="url(#cg)"/>
    <rect x="28" y="28" width="{W - 56}" height="253" rx="16" fill="#13141b" stroke="#ffffff" stroke-opacity="0.12"/>
    <circle cx="50" cy="50" r="5" fill="#ef4444"/><circle cx="66" cy="50" r="5" fill="#f59e0b"/><circle cx="82" cy="50" r="5" fill="#22c55e"/>
    <text x="206" y="154" text-anchor="middle" font-family="{DISPLAY}" font-size="42" font-weight="800" fill="{CREAM}">{escape(name)}</text>
    <text x="206" y="192" text-anchor="middle" font-family="{MONO}" font-size="13" letter-spacing="2" fill="{accent}">{escape(tag_code)}</text>
  </g>
  <rect x="0" y="309" width="{W}" height="1" fill="{t['line']}"/>
  <rect x="28" y="336" width="8" height="30" rx="4" fill="{accent}"/>
  <text x="48" y="362" font-family="{DISPLAY}" font-size="30" font-weight="700" fill="{t['text']}">{escape(name)}</text>
  {desc_svg}
  {"".join(chip_svg)}
  <text x="28" y="532" font-family="{SANS}" font-size="17" font-weight="600" fill="{ORANGE}">{escape(url_label)}</text>
  <path d="M{W - 50} 520 l12 0 m0 0 l0 12 m0 -12 l-14 14" stroke="{ORANGE}" stroke-width="2.4" fill="none" stroke-linecap="round"/>
</svg>
"""


def service_card(t: dict, title: str, desc: str, icons_list: list[str], foot: str) -> str:
    W, H = 412, 236
    x = 26
    ic_svg = []
    for ic in icons_list:
        ic_svg.append(f'<rect x="{x}" y="26" width="52" height="52" rx="14" fill="{t["tile"]}" stroke="{t["line"]}"/>')
        if ic == "shield":
            ic_svg.append(raw_icon(SHIELD_ICON, x + 14, 40, 24, ORANGE))
        elif ic == "cpu":
            ic_svg.append(raw_icon(CPU_ICON, x + 14, 40, 24, ORANGE))
        else:
            ic_svg.append(icon(ic, x + 14, 40, 24, ORANGE))
        x += 62
    lines = textwrap.wrap(desc, width=40)[:2]
    desc_svg = "".join(
        f'<text x="26" y="{146 + j * 23}" font-family="{SANS}" font-size="16" fill="{t["muted"]}">{escape(ln)}</text>'
        for j, ln in enumerate(lines)
    )
    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="22" fill="{t['card']}" stroke="{t['line']}"/>
  {"".join(ic_svg)}
  <text x="26" y="116" font-family="{SANS}" font-size="22" font-weight="600" fill="{t['text']}">{escape(title)}</text>
  {desc_svg}
  <rect x="26" y="188" width="{W - 52}" height="1" fill="{t['line']}"/>
  <text x="26" y="216" font-family="{MONO}" font-size="13" letter-spacing="1" fill="{ORANGE}">{escape(foot)}</text>
  <path d="M{W - 42} 202 l9 0 m0 0 l0 9 m0 -9 l-11 11" stroke="{ORANGE}" stroke-width="2" fill="none" stroke-linecap="round"/>
</svg>
"""


def work_card(t: dict, title: str, kind: str, summary: str, accent: str) -> str:
    W, H = 412, 336
    lines = textwrap.wrap(summary, width=36)[:3]
    body_svg = "".join(
        f'<text x="36" y="{134 + j * 24}" font-family="{MONO}" font-size="13" fill="#b9b3c9">{escape(ln)}</text>'
        for j, ln in enumerate(lines)
    )
    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
  <defs><clipPath id="cf"><rect width="{W}" height="{H}" rx="22"/></clipPath></defs>
  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="22" fill="{t['card']}" stroke="{t['line']}"/>
  <g clip-path="url(#cf)">
    <rect x="0" y="0" width="{W}" height="266" fill="{INK}"/>
    <rect x="24" y="24" width="{W - 48}" height="218" rx="14" fill="#13141b" stroke="#ffffff" stroke-opacity="0.1"/>
    <rect x="36" y="42" width="10" height="24" rx="5" fill="{accent}"/>
    <text x="56" y="60" font-family="{MONO}" font-size="13" font-weight="600" fill="{accent}">{escape(kind)}</text>
    <text x="36" y="96" font-family="{SANS}" font-size="20" font-weight="700" fill="{CREAM}">{escape(title)}</text>
    {body_svg}
  </g>
  <rect x="0" y="266" width="{W}" height="1" fill="{t['line']}"/>
  <text x="24" y="306" font-family="{SANS}" font-size="20" font-weight="600" fill="{t['text']}">{escape(title)}</text>
  <text x="{W - 24}" y="306" text-anchor="end" font-family="{MONO}" font-size="12" letter-spacing="1" fill="{t['muted']}">{escape(kind)}</text>
</svg>
"""


def stack(t: dict) -> str:
    W, H = 1280, 150
    names = [
        ("nextdotjs", "Next.js"),
        ("react", "React"),
        ("typescript", "TypeScript"),
        ("tailwindcss", "Tailwind"),
        ("flutter", "Flutter"),
        ("nodedotjs", "Node.js"),
        ("python", "Python"),
        ("supabase", "Supabase"),
        ("firebase", "Firebase"),
        ("openai", "OpenAI"),
        ("claude", "Claude"),
        ("n8n", "n8n"),
        ("figma", "Figma"),
        ("anthropic", "Anthropic"),
    ]
    step = 132
    span = step * len(names)
    items = []
    for rep in range(2):
        for k, (ic, lab) in enumerate(names):
            x = 30 + rep * span + k * step
            items.append(
                f'<rect x="{x}" y="26" width="64" height="64" rx="18" fill="{t["tile"]}" stroke="{t["line"]}"/>'
                f'{icon(ic, x + 18, 44, 28, t["text"])}'
                f'<text x="{x + 32}" y="120" text-anchor="middle" font-family="{MONO}" font-size="13" fill="{t["muted"]}">{escape(lab)}</text>'
            )
    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
  <defs>
    <clipPath id="sc"><rect width="{W}" height="{H}" rx="24"/></clipPath>
    <linearGradient id="edge" x1="0" x2="1">
      <stop offset="0" stop-color="{t['card']}"/>
      <stop offset="0.07" stop-color="{t['card']}" stop-opacity="0"/>
      <stop offset="0.93" stop-color="{t['card']}" stop-opacity="0"/>
      <stop offset="1" stop-color="{t['card']}"/>
    </linearGradient>
    <style>.mq{{animation:mq 38s linear infinite}}@keyframes mq{{from{{transform:translateX(0)}}to{{transform:translateX(-{span}px)}}}}</style>
  </defs>
  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="24" fill="{t['card']}" stroke="{t['line']}"/>
  <g clip-path="url(#sc)"><g class="mq">{"".join(items)}</g></g>
  <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="24" fill="url(#edge)"/>
</svg>
"""


def cta() -> str:
    W, H = 1280, 300
    bx, by = 960, 196
    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
  <defs>
    <clipPath id="cc"><rect width="{W}" height="{H}" rx="28"/></clipPath>
    <radialGradient id="ca" cx="0.15" cy="0" r="0.8">
      <stop offset="0" stop-color="#3b22b8" stop-opacity="0.9"/>
      <stop offset="1" stop-color="{INK}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="cb" cx="0.85" cy="1.1" r="0.7">
      <stop offset="0" stop-color="{ORANGE}" stop-opacity="0.8"/>
      <stop offset="1" stop-color="{INK}" stop-opacity="0"/>
    </radialGradient>
    <pattern id="cg" width="48" height="48" patternUnits="userSpaceOnUse">
      <path d="M48 0H0V48" fill="none" stroke="#fff" stroke-opacity="0.045"/>
    </pattern>
    <linearGradient id="cn" x1="0" x2="1">
      <stop offset="0" stop-color="{ORANGE}"/>
      <stop offset="0.55" stop-color="{PINK}"/>
      <stop offset="1" stop-color="{VIOLET}"/>
    </linearGradient>
    <style>.sh{{animation:sh 3.2s ease-in-out infinite}}@keyframes sh{{0%,100%{{transform:translateX(0)}}50%{{transform:translateX(6px)}}}}</style>
  </defs>
  <g clip-path="url(#cc)">
    <rect width="{W}" height="{H}" fill="{INK}"/>
    <rect width="{W}" height="{H}" fill="url(#cg)"/>
    <rect width="{W}" height="{H}" fill="url(#ca)"/>
    <rect width="{W}" height="{H}" fill="url(#cb)"/>
  </g>
  <text x="64" y="92" font-family="{MONO}" font-size="16" letter-spacing="3" fill="{ORANGE}">HAVE A PROJECT OR ROLE IN MIND?</text>
  <text x="60" y="168" font-family="{SANS}" font-size="68" font-weight="800" letter-spacing="-2" fill="{CREAM}">Let&apos;s build it <tspan fill="url(#cn)">together.</tspan></text>
  <text x="64" y="222" font-family="{SANS}" font-size="20" fill="#c9c3d8">Full-stack web apps, embedded AIoT systems, and security tooling.</text>
  <g class="sh">
    <rect x="{bx}" y="{by}" width="256" height="60" rx="30" fill="{ORANGE}"/>
    <text x="{bx + 34}" y="{by + 38}" font-family="{SANS}" font-size="21" font-weight="600" fill="#ffffff">Get in touch</text>
    <path d="M{bx + 206} {by + 24} l12 0 m0 0 l0 12 m0 -12 l-14 14" stroke="#fff" stroke-width="2.6" fill="none" stroke-linecap="round"/>
  </g>
  <text x="1216" y="92" text-anchor="end" font-family="{MONO}" font-size="15" fill="#c9c3d8">abudahem.me</text>
  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="28" fill="none" stroke="#fff" stroke-opacity="0.1"/>
</svg>
"""


PRODUCTS = [
    ("aegis", "AEGis", "SAST ENGINE · CLI", "Static security analysis CLI detecting CWE vulnerabilities in AI-generated & human code.", ["Python", "Pyright", "SAST"], "View on GitHub", "#4ade80"),
    ("dartaibah", "Dar Taibah", "MULTI-TENANT SAAS", "Production educational SaaS serving 200+ active users with RBAC, NextAuth & Coolify CI/CD.", ["Next.js", "PostgreSQL", "Docker"], "Visit abudahem.me", "#3b82f6"),
    ("pond", "Smart Pond", "MODBUS RTU · AIOT", "ESP32-S RS485 master/slave network monitoring DO, pH, NH4 & turbidity with HMI.", ["ESP32-S", "Modbus", "C++"], "View Repository", PINK),
]

SERVICES = [
    ("web", "Full-Stack Web Apps", "Production Next.js, Nuxt 4 & TypeScript platforms with PostgreSQL, RBAC and Docker.", ["nextdotjs", "typescript"]),
    ("iot", "Embedded & AIoT", "ESP32/C6/S3 firmware, RS485 Modbus RTU, LoRa sensor nodes and custom KiCad PCBs.", ["cpu", "n8n"]),
    ("sec", "Security & Edge AI", "Static analyzers, Z3 SMT verification, NIDS/CTI pipelines and real-time OpenCV vision.", ["shield", "python"]),
]

WORK = [
    ("rs485", "RS485-Sensor-Network", "MODBUS RTU", "ESP32 Master + ESP8266 Slave RS485 network with Blynk IoT and 20x4 LCD.", CYAN),
    ("face", "Employee-face-attendance", "EDGE AI VISION", "Real-time facial recognition attendance pipeline with automated logging.", ORANGE),
    ("flutter", "doctor_appointment_flutter", "MOBILE APP", "Cross-platform healthcare booking application built with Flutter & Dart.", VIOLET),
]

PILLS = [
    ("site", "Website", "globe"),
    ("linkedin", "LinkedIn", "linkedin"),
    ("github", "GitHub", "github"),
    ("resume", "Resume", "doc"),
    ("contact", "Contact", "mail"),
]


def main() -> None:
    sizes = {}
    sizes["hero.svg"] = save(hero(), "hero.svg")
    sizes["cta.svg"] = save(cta(), "cta.svg")
    for name, t in THEMES.items():
        sizes[f"{name}/now"] = save(now_strip(t), name, "now.svg")
        for key, label, title, note in [
            ("01", "FLAGSHIP", "Systems I've built", "Security, SaaS & Embedded AIoT"),
            ("02", "CAPABILITIES", "What I build", "From firmware to cloud deployment"),
            ("03", "REPOSITORIES", "Selected open source", "Pinned projects on GitHub"),
            ("04", "STACK", "Tools I ship with", "Web, Mobile, Embedded, AI & Infra"),
            ("05", "ACTIVITY", "Building in public", "Updated daily by GitHub Actions"),
        ]:
            sizes[f"{name}/s{key}"] = save(section(t, key, label, title, note), name, f"s{key}.svg")
        for slug, nm, tag_code, tagline, chips, url, acc in PRODUCTS:
            sizes[f"{name}/p-{slug}"] = save(product_card(t, nm, tag_code, tagline, chips, url, acc), name, f"p-{slug}.svg")
        for slug, title, desc, icons_list in SERVICES:
            sizes[f"{name}/sv-{slug}"] = save(service_card(t, title, desc, icons_list, "EXPLORE WORK"), name, f"sv-{slug}.svg")
        for slug, title, kind, summary, acc in WORK:
            sizes[f"{name}/w-{slug}"] = save(work_card(t, title, kind, summary, acc), name, f"w-{slug}.svg")
        for slug, label, ic in PILLS:
            sizes[f"{name}/l-{slug}"] = save(pill(t, label, ic), name, f"l-{slug}.svg")
        sizes[f"{name}/stack"] = save(stack(t), name, "stack.svg")
    print(f"Generated {len(sizes)} Victor-Studios style SVGs ({sum(sizes.values()) / 1024:.1f} KB total)")


if __name__ == "__main__":
    main()
