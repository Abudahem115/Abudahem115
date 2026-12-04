"""Builds every graphic in Abudahem115's GitHub profile README.

Monochrome Black - Gray - White edition with embedded Geist / GeistMono / Oxanium
WOFF fonts and transparent-cutout Batman hero visual.
Run: .venv/Scripts/python.exe tools/build.py
"""

import base64
import io
import logging
import os
import re
from html import escape

from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from PIL import Image

logging.getLogger("fontTools").setLevel(logging.ERROR)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOLS = os.path.join(ROOT, "tools")
MEDIA = os.path.join(TOOLS, "media")
OUT = os.path.join(ROOT, "assets")

# Monochrome Black - Gray - White palette
WHITE = "#ffffff"
SILVER = "#e4e4e7"
GRAY_LIGHT = "#a1a1aa"
GRAY_MID = "#71717a"
GRAY_DARK = "#27272a"
INK = "#09090b"

THEMES = {
    "dark": dict(
        bg="#09090b",
        card="#111114",
        card2="#18181b",
        line="rgba(255,255,255,0.11)",
        text="#ffffff",
        muted="#a1a1aa",
        chip="#1f1f23",
        chiptext="#e4e4e7",
        tile="#18181b",
        accent="#ffffff",
        on_accent="#09090b",
    ),
    "light": dict(
        bg="#fafafa",
        card="#ffffff",
        card2="#f4f4f5",
        line="rgba(9,9,11,0.12)",
        text="#09090b",
        muted="#52525b",
        chip="#e4e4e7",
        chiptext="#18181b",
        tile="#f4f4f5",
        accent="#09090b",
        on_accent="#ffffff",
    ),
}

# ---------------------------------------------------------------- fonts

FONT_SRC = {
    "geist": os.path.join(TOOLS, "fonts", "Geist.ttf"),
    "mono": os.path.join(TOOLS, "fonts", "GeistMono.ttf"),
    "oxanium": os.path.join(TOOLS, "fonts", "Oxanium.ttf"),
}
_static = {}


def static_font(key, weight):
    k = (key, weight)
    if k not in _static:
        f = TTFont(FONT_SRC[key])
        _static[k] = instancer.instantiateVariableFont(f, {"wght": weight})
    return _static[k]


def text_width(s, key, weight, size, spacing=0.0):
    f = static_font(key, weight)
    cmap = f.getBestCmap()
    hmtx = f["hmtx"]
    upm = f["head"].unitsPerEm
    w = 0
    for ch in s:
        g = cmap.get(ord(ch))
        w += hmtx[g][0] if g else upm * 0.5
    return w * size / upm + spacing * len(s)


def font_face(key, weight, family, chars):
    f = static_font(key, weight)
    buf = io.BytesIO()
    f.save(buf)
    buf.seek(0)
    sub = TTFont(buf)
    opts = subset.Options()
    opts.flavor = "woff"
    opts.layout_features = ["kern", "liga"]
    s = subset.Subsetter(opts)
    s.populate(text="".join(sorted(set(chars))) + " ")
    s.subset(sub)
    out = io.BytesIO()
    sub.flavor = "woff"
    sub.save(out)
    b64 = base64.b64encode(out.getvalue()).decode()
    return f"@font-face{{font-family:'{family}';src:url(data:font/woff;base64,{b64}) format('woff');}}"


FAMILIES = {
    "G4": ("geist", 400),
    "G5": ("geist", 500),
    "G6": ("geist", 600),
    "G8": ("geist", 800),
    "M5": ("mono", 500),
    "X7": ("oxanium", 700),
}


class Svg:
    """Collects text per font family so only the used glyphs get embedded."""

    def __init__(self, w, h):
        self.w, self.h = w, h
        self.parts = []
        self.defs = []
        self.css = []
        self.used = {}

    def add(self, s):
        self.parts.append(s)

    def text(self, x, y, s, fam, size, fill, anchor="start", spacing=0, extra="", cls=""):
        self.used.setdefault(fam, set()).update(s)
        ls = f' letter-spacing="{spacing}"' if spacing else ""
        c = f' class="{cls}"' if cls else ""
        self.add(
            f'<text x="{x}" y="{y}" font-family="{fam}" font-size="{size}" fill="{fill}" '
            f'text-anchor="{anchor}"{ls}{c} {extra}>{escape(s)}</text>'
        )

    def render(self):
        faces = "".join(font_face(*FAMILIES[f], f, chars) for f, chars in self.used.items())
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'width="{self.w}" height="{self.h}" viewBox="0 0 {self.w} {self.h}">'
            f'<defs><style>{faces}{"".join(self.css)}</style>{"".join(self.defs)}</defs>'
            f'{"".join(self.parts)}</svg>'
        )


def save(svg, *path):
    p = os.path.join(OUT, *path)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    data = svg.render() if isinstance(svg, Svg) else svg
    with open(p, "w", encoding="utf-8") as fh:
        fh.write(data)
    return len(data)


# ---------------------------------------------------------------- images & icons


def img_uri(path, w, h=None, crop=None, fmt="JPEG", q=82, cover=True, cutout_black=False):
    im = Image.open(path)
    im = im.convert("RGBA" if (fmt in ("PNG", "WEBP") or cutout_black) else "RGB")
    if crop:
        iw, ih = im.size
        im = im.crop((round(iw * crop[0]), round(ih * crop[1]), round(iw * crop[2]), round(ih * crop[3])))
    if h:
        if cover:
            sc = max(w / im.width, h / im.height)
            im = im.resize((round(im.width * sc), round(im.height * sc)), Image.LANCZOS)
            l, t = (im.width - w) // 2, 0
            im = im.crop((l, t, l + w, t + h))
        else:
            im.thumbnail((w, h), Image.LANCZOS)
    else:
        im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)

    if cutout_black:
        px = im.getdata()
        new_px = []
        for r, g, b, a in px:
            lum = max(r, g, b)
            if lum < 18:
                new_px.append((r, g, b, 0))
            elif lum < 45:
                alpha = int((lum - 18) / (45 - 18) * 255)
                new_px.append((r, g, b, alpha))
            else:
                new_px.append((r, g, b, a))
        im.putdata(new_px)

    buf = io.BytesIO()
    im.save(buf, fmt, quality=q, method=6) if fmt == "WEBP" else im.save(buf, fmt, quality=q, optimize=True)
    mime = {"JPEG": "jpeg", "PNG": "png", "WEBP": "webp"}[fmt]
    return f"data:image/{mime};base64,{base64.b64encode(buf.getvalue()).decode()}", im.size


def icon_path(name):
    src = open(os.path.join(TOOLS, "icons", f"{name}.svg"), encoding="utf-8").read()
    return re.search(r'<path[^>]*d="([^"]+)"', src).group(1)


def icon(name, x, y, size, fill):
    s = size / 24
    return f'<path transform="translate({x} {y}) scale({s})" d="{icon_path(name)}" fill="{fill}"/>'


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


def raw_icon(d, x, y, size, fill):
    return f'<path transform="translate({x} {y}) scale({size / 24})" d="{d}" fill="{fill}"/>'


def wrap(s, key, weight, size, maxw):
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if text_width(t, key, weight, size) > maxw and cur:
            lines.append(cur)
            cur = w
        else:
            cur = t
    if cur:
        lines.append(cur)
    return lines


# ---------------------------------------------------------------- hero (shared)


def hero():
    W, H = 1280, 560
    s = Svg(W, H)
    s.defs.append(
        f"""
<clipPath id="frame"><rect width="{W}" height="{H}" rx="28"/></clipPath>
<clipPath id="logoClip"><rect x="48" y="40" width="48" height="48" rx="14"/></clipPath>
<radialGradient id="gTopLeft" cx="0.18" cy="0.05" r="0.75"><stop offset="0" stop-color="#3f3f46" stop-opacity="0.55"/>
 <stop offset="0.5" stop-color="#18181b" stop-opacity="0.30"/><stop offset="1" stop-color="{INK}" stop-opacity="0"/></radialGradient>
<radialGradient id="gBottom" cx="0.62" cy="1.05" r="0.55"><stop offset="0" stop-color="#ffffff" stop-opacity="0.16"/>
 <stop offset="0.5" stop-color="#52525b" stop-opacity="0.10"/><stop offset="1" stop-color="{INK}" stop-opacity="0"/></radialGradient>
<radialGradient id="gHalo" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#ffffff" stop-opacity="0.22"/>
 <stop offset="0.55" stop-color="#71717a" stop-opacity="0.08"/><stop offset="1" stop-color="#000000" stop-opacity="0"/></radialGradient>
<linearGradient id="gName" x1="0" x2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="0.55" stop-color="#d4d4d8"/><stop offset="1" stop-color="#71717a"/></linearGradient>
<pattern id="grid" width="48" height="48" patternUnits="userSpaceOnUse"><path d="M48 0H0V48" fill="none" stroke="#ffffff" stroke-opacity="0.045"/></pattern>
<linearGradient id="fadeBottom" x1="0" y1="0" x2="0" y2="1"><stop offset="0.76" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<mask id="photoMask"><rect width="{W}" height="{H}" fill="url(#fadeBottom)"/></mask>"""
    )
    s.css.append(
        """
.up{opacity:0;animation:up .9s cubic-bezier(.2,.7,.2,1) forwards}
@keyframes up{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
.float{animation:float 6s ease-in-out infinite}
@keyframes float{0%,100%{transform:translateY(0)}50%{transform:translateY(-10px)}}
.pulse{animation:pulse 2s ease-out infinite;transform-origin:center;transform-box:fill-box}
@keyframes pulse{0%{opacity:.8;transform:scale(1)}100%{opacity:0;transform:scale(2.6)}}
"""
    )
    s.add('<g clip-path="url(#frame)">')
    s.add(f'<rect width="{W}" height="{H}" fill="{INK}"/><rect width="{W}" height="{H}" fill="url(#grid)"/>')
    s.add(f'<rect width="{W}" height="{H}" fill="url(#gTopLeft)"/><rect width="{W}" height="{H}" fill="url(#gBottom)"/>')

    # Batman cutout portrait with silver halo & bottom fade
    s.add(f'<circle cx="1030" cy="315" r="265" fill="url(#gHalo)"/>')
    uri, _ = img_uri(
        os.path.join(MEDIA, "batman.jpg"),
        420,
        475,
        crop=(0.05, 0.20, 0.95, 0.90),
        fmt="WEBP",
        q=88,
        cutout_black=True,
    )
    s.add(
        f'<g mask="url(#photoMask)">'
        f'<image href="{uri}" x="820" y="85" width="420" height="475" preserveAspectRatio="xMidYMin meet"/>'
        f'</g>'
    )

    # Floating chips around Batman
    chips = [
        ("Next.js", "nextdotjs", 765, 190, 0),
        ("Flutter", "flutter", 1125, 150, 1.5),
        ("Python", "python", 780, 405, 3),
        ("n8n", "n8n", 1125, 455, 4.5),
    ]
    for label, ic, x, y, d in chips:
        w = text_width(label, "geist", 600, 17) + 58
        s.add(
            f'<g class="float" style="animation-delay:-{d}s">'
            f'<rect x="{x}" y="{y}" width="{w}" height="44" rx="22" fill="#09090b" fill-opacity="0.82" stroke="#ffffff" stroke-opacity="0.22"/>'
            + icon(ic, x + 16, y + 12, 20, WHITE)
        )
        s.text(x + 44, y + 28, label, "G6", 17, WHITE)
        s.add("</g>")

    # Top bar
    logo_uri, _ = img_uri(os.path.join(MEDIA, "batman-logo.jpg"), 96, 96, fmt="WEBP", q=90)
    s.add(
        f'<g clip-path="url(#logoClip)">'
        f'<image href="{logo_uri}" x="48" y="40" width="48" height="48" preserveAspectRatio="xMidYMid slice"/>'
        f'</g>'
        f'<rect x="48" y="40" width="48" height="48" rx="14" fill="none" stroke="#ffffff" stroke-opacity="0.22"/>'
    )
    s.text(112, 61, "ABUDAHEM115", "M5", 15, WHITE, spacing=3)
    s.text(112, 82, "abudahem.me", "M5", 13, GRAY_LIGHT)
    s.add(
        f'<g><rect x="936" y="44" width="296" height="40" rx="20" fill="#18181b" fill-opacity="0.85" stroke="#ffffff" stroke-opacity="0.18"/>'
        f'<circle cx="960" cy="64" r="5" fill="{WHITE}"/><circle class="pulse" cx="960" cy="64" r="5" fill="{WHITE}"/></g>'
    )
    s.text(976, 69, "Available for opportunities", "G5", 15, WHITE)

    # Headline
    s.add('<g class="up" style="animation-delay:.1s">')
    s.text(56, 158, "FULL-STACK · AIOT · SECURITY", "M5", 15, GRAY_LIGHT, spacing=3)
    s.add('</g><g class="up" style="animation-delay:.25s">')
    s.text(52, 258, "Meet", "G8", 92, WHITE, spacing=-3)
    mx = 52 + text_width("Meet ", "geist", 800, 92, -3)
    s.text(mx, 258, "Abudahem", "G8", 92, "url(#gName)", spacing=-3)
    s.add("</g>")

    # Typewriter line
    prefix = "I design & build "
    s.text(56, 322, prefix, "G5", 32, SILVER)
    px = 56 + text_width(prefix, "geist", 500, 32)
    phrases = ["Full-Stack Web Apps", "Embedded AIoT Systems", "Static Security Tools", "Edge AI & Mobile Apps"]
    period, slot = 16, 4
    for i, ph in enumerate(phrases):
        widths = [text_width(ph[:k], "geist", 600, 32) for k in range(len(ph) + 1)]
        n = len(ph)
        t_type, t_hold, t_del = 1.6, 3.0, 3.6
        vals, keys = [], []
        for k in range(n + 1):
            vals.append(widths[k])
            keys.append(t_type * k / n)
        vals.append(widths[n])
        keys.append(t_hold)
        for k in range(n, -1, -1):
            vals.append(widths[k])
            keys.append(t_hold + (t_del - t_hold) * (n - k) / n)
        vals.append(0)
        keys.append(period)
        kt = ";".join(f"{k / period:.4f}" for k in keys)
        vv = ";".join(f"{v:.1f}" for v in vals)
        s.defs.append(
            f'<clipPath id="tw{i}"><rect x="{px}" y="290" height="44" width="0">'
            f'<animate attributeName="width" values="{vv}" keyTimes="{kt}" calcMode="discrete" dur="{period}s" begin="{i * slot}s" repeatCount="indefinite"/></rect></clipPath>'
        )
        s.add(f'<g clip-path="url(#tw{i})">')
        s.text(px, 322, ph, "G6", 32, WHITE)
        s.add("</g>")
        cx = ";".join(f"{px + v + 3:.1f}" for v in vals)
        s.add(
            f'<rect x="-20" y="296" width="3" height="34" fill="{WHITE}" opacity="0">'
            f'<animate attributeName="x" values="{cx}" keyTimes="{kt}" calcMode="discrete" dur="{period}s" begin="{i * slot}s" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;{t_del / period:.4f};{t_del / period + 0.001:.4f};1" calcMode="discrete" dur="{period}s" begin="{i * slot}s" repeatCount="indefinite"/></rect>'
        )

    # Intro
    for j, ln in enumerate(
        [
            "CS student & Full-Stack Intern shipping production web apps,",
            "Modbus/ESP32 hardware networks, and static security analyzers.",
        ]
    ):
        s.text(56, 374 + j * 30, ln, "G4", 20, GRAY_LIGHT)

    # Stats
    stats = [("20+", "REPOS"), ("200+", "SAAS USERS"), ("4", "CUSTOMERS"), ("4", "LANGUAGES")]
    for k, (n, lab) in enumerate(stats):
        x = 56 + k * 168
        s.add(f'<g class="up" style="animation-delay:{.5 + k * .12:.2f}s">')
        s.add(f'<rect x="{x}" y="446" width="152" height="80" rx="16" fill="#ffffff" fill-opacity="0.05" stroke="#ffffff" stroke-opacity="0.14"/>')
        s.text(x + 18, 488, n, "X7", 34, WHITE)
        s.text(x + 18, 512, lab, "M5", 11, GRAY_LIGHT, spacing=1.5)
        s.add("</g>")
    s.add("</g>")
    s.add(f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="28" fill="none" stroke="#ffffff" stroke-opacity="0.14"/>')
    return s


# ---------------------------------------------------------------- themed pieces


def section(t, num, label, title, note):
    W, H = 1280, 116
    s = Svg(W, H)
    s.defs.append(
        f'<linearGradient id="ln" x1="0" x2="1"><stop offset="0" stop-color="{t["accent"]}"/><stop offset="0.35" stop-color="{t["accent"]}" stop-opacity="0.25"/><stop offset="1" stop-color="{t["accent"]}" stop-opacity="0"/></linearGradient>'
    )
    s.text(4, 34, f"{num} / {label}", "M5", 15, t["muted"], spacing=3)
    s.text(0, 86, title, "G8", 44, t["text"], spacing=-1)
    s.text(W - 4, 86, note, "G4", 18, t["muted"], anchor="end")
    s.add(f'<rect x="0" y="108" width="{W}" height="2" fill="url(#ln)"/>')
    return s


def card_frame(s, t, w, h, r=24):
    s.defs.append(f'<clipPath id="cf"><rect width="{w}" height="{h}" rx="{r}"/></clipPath>')
    s.add(f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="{r}" fill="{t["card"]}" stroke="{t["line"]}"/>')


def chip_row(s, t, x, y, items, size=13):
    for it in items:
        w = text_width(it, "mono", 500, size) + 22
        s.add(f'<rect x="{x}" y="{y}" width="{w}" height="28" rx="14" fill="{t["chip"]}"/>')
        s.text(x + 11, y + 19, it, "M5", size, t["chiptext"])
        x += w + 8
    return x


def product_card(t, name, img, tagline, chips, url_label, accent):
    W, H = 412, 560
    s = Svg(W, H)
    card_frame(s, t, W, H)
    uri, _ = img_uri(img, 618, 464, fmt="WEBP", q=82)
    s.add(f'<g clip-path="url(#cf)"><image href="{uri}" x="0" y="0" width="{W}" height="309" preserveAspectRatio="xMidYMid slice"/></g>')
    s.add(f'<rect x="0" y="309" width="{W}" height="1" fill="{t["line"]}"/>')
    s.add(f'<rect x="28" y="336" width="8" height="30" rx="4" fill="{t["accent"]}"/>')
    s.text(48, 362, name, "X7", 32, t["text"], spacing=1)
    for j, ln in enumerate(wrap(tagline, "geist", 400, 17, W - 56)[:3]):
        s.text(28, 398 + j * 25, ln, "G4", 17, t["muted"])
    chip_row(s, t, 28, 470, chips)
    s.text(28, 532, url_label, "G6", 17, t["text"])
    s.add(f'<path d="M{W - 50} 520 l12 0 m0 0 l0 12 m0 -12 l-14 14" stroke="{t["text"]}" stroke-width="2.4" fill="none" stroke-linecap="round"/>')
    return s


def service_card(t, title, desc, icons_list, foot):
    W, H = 412, 236
    s = Svg(W, H)
    card_frame(s, t, W, H, 22)
    x = 26
    for ic in icons_list:
        s.add(f'<rect x="{x}" y="26" width="52" height="52" rx="14" fill="{t["tile"]}" stroke="{t["line"]}"/>')
        if ic == "shield":
            s.add(raw_icon(SHIELD_ICON, x + 14, 40, 24, t["text"]))
        elif ic == "cpu":
            s.add(raw_icon(CPU_ICON, x + 14, 40, 24, t["text"]))
        else:
            s.add(icon(ic, x + 14, 40, 24, t["text"]))
        x += 62
    s.text(26, 116, title, "G6", 22, t["text"])
    for j, ln in enumerate(wrap(desc, "geist", 400, 16, W - 52)[:2]):
        s.text(26, 146 + j * 23, ln, "G4", 16, t["muted"])
    s.add(f'<rect x="26" y="188" width="{W - 52}" height="1" fill="{t["line"]}"/>')
    s.text(26, 216, foot, "M5", 13, t["text"], spacing=1)
    s.add(f'<path d="M{W - 42} 202 l9 0 m0 0 l0 9 m0 -9 l-11 11" stroke="{t["text"]}" stroke-width="2" fill="none" stroke-linecap="round"/>')
    return s


def work_card(t, title, kind, img):
    W, H = 412, 336
    s = Svg(W, H)
    card_frame(s, t, W, H, 22)
    uri, _ = img_uri(img, 618, 400, fmt="WEBP", q=82)
    s.add(f'<g clip-path="url(#cf)"><image href="{uri}" x="0" y="0" width="{W}" height="266" preserveAspectRatio="xMidYMin slice"/></g>')
    s.add(f'<rect x="0" y="266" width="{W}" height="1" fill="{t["line"]}"/>')
    s.text(24, 306, title, "G6", 20, t["text"])
    s.text(W - 24, 306, kind, "M5", 12, t["muted"], anchor="end", spacing=1)
    return s


def pill(t, label, ic):
    w = int(text_width(label, "geist", 600, 16) + 66)
    s = Svg(w, 46)
    s.add(f'<rect x="0.5" y="0.5" width="{w - 1}" height="45" rx="23" fill="{t["card"]}" stroke="{t["line"]}"/>')
    if ic == "globe":
        s.add(raw_icon(GLOBE, 18, 13, 20, t["text"]))
    elif ic == "github":
        s.add(raw_icon(GITHUB_ICON, 18, 13, 20, t["text"]))
    elif ic == "doc":
        s.add(raw_icon(DOC_ICON, 18, 13, 20, t["text"]))
    elif ic == "mail":
        s.add(raw_icon(MAIL_ICON, 18, 13, 20, t["text"]))
    else:
        s.add(icon(ic, 18, 13, 20, t["text"]))
    s.text(46, 29, label, "G6", 16, t["text"])
    return s


def now_strip(t):
    W, H = 1280, 76
    s = Svg(W, H)
    s.css.append(
        '.pulse{animation:pulse 2s ease-out infinite;transform-origin:center;transform-box:fill-box}'
        '@keyframes pulse{0%{opacity:.8;transform:scale(1)}100%{opacity:0;transform:scale(2.6)}}'
    )
    s.add(f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="38" fill="{t["card"]}" stroke="{t["line"]}"/>')
    s.add(f'<rect x="14" y="14" width="96" height="48" rx="24" fill="{t["accent"]}"/>')
    s.text(62, 44, "NOW", "M5", 16, t["on_accent"], anchor="middle", spacing=3)
    s.add(f'<circle cx="140" cy="38" r="5" fill="{t["text"]}"/><circle class="pulse" cx="140" cy="38" r="5" fill="{t["text"]}"/>')
    msg = "Interning @ Gravitech Group · Building AEGis SAST CLI & ESP32 Modbus AIoT systems."
    s.text(160, 44, msg, "G5", 18, t["text"])
    return s


def stack(t):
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
    s = Svg(W, H)
    s.defs.append(
        f'<clipPath id="sc"><rect width="{W}" height="{H}" rx="24"/></clipPath>'
        f'<linearGradient id="edge" x1="0" x2="1"><stop offset="0" stop-color="{t["card"]}"/><stop offset="0.07" stop-color="{t["card"]}" stop-opacity="0"/>'
        f'<stop offset="0.93" stop-color="{t["card"]}" stop-opacity="0"/><stop offset="1" stop-color="{t["card"]}"/></linearGradient>'
    )
    s.css.append(f'.mq{{animation:mq 38s linear infinite}}@keyframes mq{{from{{transform:translateX(0)}}to{{transform:translateX(-{span}px)}}}}')
    s.add(f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="24" fill="{t["card"]}" stroke="{t["line"]}"/>')
    s.add('<g clip-path="url(#sc)"><g class="mq">')
    for rep in range(2):
        for k, (ic, lab) in enumerate(names):
            x = 30 + rep * span + k * step
            s.add(f'<rect x="{x}" y="26" width="64" height="64" rx="18" fill="{t["tile"]}" stroke="{t["line"]}"/>')
            s.add(icon(ic, x + 18, 44, 28, t["text"]))
            s.text(x + 32, 120, lab, "M5", 13, t["muted"], anchor="middle")
    s.add("</g></g>")
    s.add(f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="24" fill="url(#edge)"/>')
    return s


def cta():
    W, H = 1280, 300
    s = Svg(W, H)
    s.defs.append(
        f"""<clipPath id="cc"><rect width="{W}" height="{H}" rx="28"/></clipPath>
<radialGradient id="ca" cx="0.15" cy="0" r="0.8"><stop offset="0" stop-color="#3f3f46" stop-opacity="0.55"/><stop offset="1" stop-color="{INK}" stop-opacity="0"/></radialGradient>
<radialGradient id="cb" cx="0.85" cy="1.1" r="0.7"><stop offset="0" stop-color="#ffffff" stop-opacity="0.16"/><stop offset="1" stop-color="{INK}" stop-opacity="0"/></radialGradient>
<pattern id="cg" width="48" height="48" patternUnits="userSpaceOnUse"><path d="M48 0H0V48" fill="none" stroke="#fff" stroke-opacity="0.045"/></pattern>
<linearGradient id="cn" x1="0" x2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="0.55" stop-color="#d4d4d8"/><stop offset="1" stop-color="#71717a"/></linearGradient>"""
    )
    s.css.append('.sh{animation:sh 3.2s ease-in-out infinite}@keyframes sh{0%,100%{transform:translateX(0)}50%{transform:translateX(6px)}}')
    s.add(
        f'<g clip-path="url(#cc)"><rect width="{W}" height="{H}" fill="{INK}"/><rect width="{W}" height="{H}" fill="url(#cg)"/>'
        f'<rect width="{W}" height="{H}" fill="url(#ca)"/><rect width="{W}" height="{H}" fill="url(#cb)"/></g>'
    )
    s.text(64, 92, "HAVE A PROJECT OR ROLE IN MIND?", "M5", 16, GRAY_LIGHT, spacing=3)
    s.text(60, 168, "Let's build it", "G8", 72, WHITE, spacing=-2)
    s.text(60 + text_width("Let's build it ", "geist", 800, 72, -2), 168, "together.", "G8", 72, "url(#cn)", spacing=-2)
    s.text(64, 222, "Full-stack web apps, embedded AIoT systems, and security tooling.", "G4", 20, GRAY_LIGHT)
    bx, by = 960, 196
    s.add(f'<g class="sh"><rect x="{bx}" y="{by}" width="256" height="60" rx="30" fill="{WHITE}"/>')
    s.text(bx + 34, by + 38, "Get in touch", "G6", 21, INK)
    s.add(f'<path d="M{bx + 206} {by + 24} l12 0 m0 0 l0 12 m0 -12 l-14 14" stroke="{INK}" stroke-width="2.6" fill="none" stroke-linecap="round"/></g>')
    s.text(1216, 92, "abudahem.me", "M5", 15, GRAY_LIGHT, anchor="end")
    s.add(f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="28" fill="none" stroke="#fff" stroke-opacity="0.14"/>')
    return s


# ---------------------------------------------------------------- content

PRODUCTS = [
    ("aegis", "AEGis", os.path.join(MEDIA, "upload-1782381745058-SAFE_TRIP_AI.png"),
     "Static security analysis CLI detecting CWE vulnerabilities in AI-generated & human code.",
     ["Python", "Pyright", "SAST"], "View on GitHub", WHITE),
    ("dartaibah", "Dar Taibah", os.path.join(MEDIA, "upload-1782206936926-Screenshot_2026-06-23_162836.png"),
     "Production educational SaaS serving 200+ active users with RBAC, NextAuth & Coolify CI/CD.",
     ["Next.js", "Postgres", "Docker"], "Visit abudahem.me", SILVER),
    ("pond", "Smart Pond", os.path.join(MEDIA, "upload-1782206130174-diagram_fish_pond.png"),
     "ESP32-S RS485 master/slave network monitoring DO, pH, NH4 & turbidity with HMI.",
     ["ESP32-S", "Modbus", "C++"], "View Repository", GRAY_LIGHT),
]

SERVICES = [
    ("web", "Full-Stack Web Apps", "Production Next.js, Nuxt 4 & TypeScript platforms with PostgreSQL, RBAC and Docker.", ["nextdotjs", "typescript"]),
    ("iot", "Embedded & AIoT", "ESP32/C6/S3 firmware, RS485 Modbus RTU, LoRa sensor nodes and custom KiCad PCBs.", ["cpu", "n8n"]),
    ("sec", "Security & Edge AI", "Static analyzers, Z3 SMT verification, NIDS/CTI pipelines and real-time OpenCV vision.", ["shield", "python"]),
]

WORK = [
    ("rs485", "RS485-Sensor-Network", "MODBUS RTU", os.path.join(MEDIA, "upload-1782204182702-Screenshot_2026-06-23_154219.png")),
    ("face", "Employee-face-attendance", "EDGE AI VISION", os.path.join(MEDIA, "upload-1782199597431-Face_Recognition_Attendance_System.png")),
    ("flutter", "doctor_appointment_flutter", "MOBILE APP", os.path.join(MEDIA, "upload-1782210535161-Screenshot_2026-06-23_172713.png")),
]

PILLS = [
    ("site", "Website", "globe"),
    ("linkedin", "LinkedIn", "linkedin"),
    ("github", "GitHub", "github"),
    ("resume", "Resume", "doc"),
    ("contact", "Contact", "mail"),
]


def main():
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
        for slug, nm, img, tag, chips, url, acc in PRODUCTS:
            sizes[f"{name}/p-{slug}"] = save(product_card(t, nm, img, tag, chips, url, acc), name, f"p-{slug}.svg")
        for slug, title, desc, icons_list in SERVICES:
            sizes[f"{name}/sv-{slug}"] = save(service_card(t, title, desc, icons_list, "EXPLORE WORK"), name, f"sv-{slug}.svg")
        for slug, title, kind, img in WORK:
            sizes[f"{name}/w-{slug}"] = save(work_card(t, title, kind, img), name, f"w-{slug}.svg")
        for slug, label, ic in PILLS:
            sizes[f"{name}/l-{slug}"] = save(pill(t, label, ic), name, f"l-{slug}.svg")
        sizes[f"{name}/stack"] = save(stack(t), name, "stack.svg")
    total = sum(sizes.values())
    big = sorted(sizes.items(), key=lambda kv: -kv[1])[:6]
    print(f"{len(sizes)} files, {total / 1e6:.2f} MB total; largest: " + ", ".join(f"{k} {v // 1024}KB" for k, v in big))


if __name__ == "__main__":
    main()
