"""Build every graphic in Abudahem115's GitHub profile README.

Inspired by victor-studios/victor-studios:
- Shared hero.svg and cta.svg with bold gradient/editorial styling
- Dual dark/light theme assets in assets/dark/ and assets/light/
- Zero third-party dependencies (pure Python 3 stdlib)
Run: python tools/build.py
"""

from html import escape
from pathlib import Path
import textwrap

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"
DARK_DIR = OUT / "dark"
LIGHT_DIR = OUT / "light"

for d in (OUT, DARK_DIR, LIGHT_DIR):
    d.mkdir(parents=True, exist_ok=True)

# Brand accent palette
ACCENT = "#38BDF8"      # Sky cyan
ACCENT_2 = "#818CF8"    # Indigo violet
ACCENT_3 = "#34D399"    # Emerald
AMBER = "#F59E0B"       # Warm amber
PINK = "#F472B6"        # Rose

THEMES = {
    "dark": {
        "bg": "#0D1117",
        "card": "#13161F",
        "card2": "#181C28",
        "line": "#262B3D",
        "text": "#F8FAFC",
        "muted": "#94A3B8",
        "chip": "#1E2433",
        "chiptext": "#CBD5E1",
        "pill_bg": "#151924",
        "pill_border": "#2A3147",
    },
    "light": {
        "bg": "#FFFFFF",
        "card": "#F8FAFC",
        "card2": "#F1F5F9",
        "line": "#E2E8F0",
        "text": "#0F172A",
        "muted": "#475569",
        "chip": "#E2E8F0",
        "chiptext": "#1E293B",
        "pill_bg": "#F8FAFC",
        "pill_border": "#CBD5E1",
    },
}

SANS = "'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "'JetBrains Mono', 'Fira Code', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"


def write_svg(path: Path, content: str) -> None:
    path.write_text(content.strip() + "\n", encoding="utf-8")


def wrap_lines(text: str, width: int = 34, max_lines: int = 3) -> list[str]:
    lines = textwrap.wrap(text, width=width)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        lines[-1] = lines[-1].rstrip("., ") + "..."
    return lines


def build_hero() -> str:
    return f"""
<svg width="960" height="270" viewBox="0 0 960 270" fill="none" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="heroBg" x1="0" y1="0" x2="960" y2="270" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#090D16"/>
      <stop offset="50%" stop-color="#111827"/>
      <stop offset="100%" stop-color="#1A103D"/>
    </linearGradient>
    <radialGradient id="glow1" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate(810 55) rotate(135) scale(260)">
      <stop offset="0%" stop-color="#38BDF8" stop-opacity="0.28"/>
      <stop offset="100%" stop-color="#38BDF8" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glow2" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate(180 240) rotate(-35) scale(240)">
      <stop offset="0%" stop-color="#818CF8" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#818CF8" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="topBar" x1="0" y1="0" x2="960" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#38BDF8"/>
      <stop offset="50%" stop-color="#818CF8"/>
      <stop offset="100%" stop-color="#34D399"/>
    </linearGradient>
    <pattern id="dots" width="24" height="24" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="1" fill="#94A3B8" fill-opacity="0.14"/>
    </pattern>
  </defs>

  <rect x="0.5" y="0.5" width="959" height="269" rx="18" fill="url(#heroBg)" stroke="#262B3D"/>
  <rect x="0.5" y="0.5" width="959" height="269" rx="18" fill="url(#dots)"/>
  <rect x="0.5" y="0.5" width="959" height="269" rx="18" fill="url(#glow1)"/>
  <rect x="0.5" y="0.5" width="959" height="269" rx="18" fill="url(#glow2)"/>
  <rect x="32" y="0.5" width="896" height="3" rx="1.5" fill="url(#topBar)"/>

  <!-- Top eyebrow -->
  <rect x="36" y="28" width="250" height="26" rx="13" fill="#0F172A" stroke="#26314A"/>
  <circle cx="52" cy="41" r="4" fill="#34D399">
    <animate attributeName="opacity" values="1;0.35;1" dur="2.2s" repeatCount="indefinite"/>
  </circle>
  <text x="64" y="45" fill="#CBD5E1" font-family="{MONO}" font-size="11.5" font-weight="600">
    ABUDAHEM115 · BANGKOK, TH
  </text>

  <text x="924" y="45" text-anchor="end" fill="#64748B" font-family="{MONO}" font-size="11.5">
    CS @ YRU · INTERN @ GRAVITECH
  </text>

  <!-- Main Headline -->
  <text x="36" y="108" fill="#F8FAFC" font-family="{SANS}" font-size="40" font-weight="800" letter-spacing="-1">
    Abdulrahman Majae
  </text>
  <text x="36" y="144" fill="#CBD5E1" font-family="{SANS}" font-size="18.5" font-weight="500">
    I design and ship <tspan fill="#38BDF8" font-weight="700">Full-Stack Web Apps</tspan>, <tspan fill="#34D399" font-weight="700">Embedded AIoT</tspan> &amp; <tspan fill="#818CF8" font-weight="700">Static Security Systems</tspan>.
  </text>

  <!-- Stat Pills -->
  <g transform="translate(36, 178)">
    <rect x="0" y="0" width="166" height="56" rx="12" fill="#0F172A" fill-opacity="0.85" stroke="#26314A"/>
    <text x="16" y="24" fill="#38BDF8" font-family="{SANS}" font-size="19" font-weight="800">20+ Repos</text>
    <text x="16" y="43" fill="#94A3B8" font-family="{MONO}" font-size="11">OPEN SOURCE &amp; LABS</text>

    <rect x="180" y="0" width="182" height="56" rx="12" fill="#0F172A" fill-opacity="0.85" stroke="#26314A"/>
    <text x="196" y="24" fill="#34D399" font-family="{SANS}" font-size="19" font-weight="800">200+ Users</text>
    <text x="196" y="43" fill="#94A3B8" font-family="{MONO}" font-size="11">PRODUCTION SAAS</text>

    <rect x="376" y="0" width="196" height="56" rx="12" fill="#0F172A" fill-opacity="0.85" stroke="#26314A"/>
    <text x="392" y="24" fill="#818CF8" font-family="{SANS}" font-size="19" font-weight="800">NCSA CTF #2</text>
    <text x="392" y="43" fill="#94A3B8" font-family="{MONO}" font-size="11">SECURITY &amp; HACKATHONS</text>

    <rect x="586" y="0" width="170" height="56" rx="12" fill="#0F172A" fill-opacity="0.85" stroke="#26314A"/>
    <text x="602" y="24" fill="#F59E0B" font-family="{SANS}" font-size="19" font-weight="800">4 Languages</text>
    <text x="602" y="43" fill="#94A3B8" font-family="{MONO}" font-size="11">AR · TH · EN · MS</text>

    <rect x="770" y="0" width="118" height="56" rx="12" fill="#38BDF8" fill-opacity="0.14" stroke="#38BDF8" stroke-opacity="0.5"/>
    <text x="829" y="25" text-anchor="middle" fill="#38BDF8" font-family="{MONO}" font-size="13" font-weight="700">abudahem.me</text>
    <text x="829" y="43" text-anchor="middle" fill="#CBD5E1" font-family="{MONO}" font-size="10.5">PORTFOLIO →</text>
  </g>
</svg>
"""


def build_link_pill(label: str, color: str, t: dict) -> str:
    w = max(104, len(label) * 9 + 46)
    return f"""
<svg width="{w}" height="36" viewBox="0 0 {w} 36" fill="none" xmlns="http://www.w3.org/2000/svg">
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="34.5" rx="17.25" fill="{t['pill_bg']}" stroke="{t['pill_border']}" stroke-width="1.2"/>
  <circle cx="19" cy="18" r="4.5" fill="{color}"/>
  <text x="32" y="22.5" fill="{t['text']}" font-family="{MONO}" font-size="12.5" font-weight="600">{escape(label)}</text>
</svg>
"""


def build_now_bar(t: dict) -> str:
    return f"""
<svg width="960" height="56" viewBox="0 0 960 56" fill="none" xmlns="http://www.w3.org/2000/svg">
  <rect x="0.75" y="0.75" width="958.5" height="54.5" rx="14" fill="{t['card']}" stroke="{t['line']}" stroke-width="1.2"/>
  <rect x="16" y="14" width="64" height="28" rx="8" fill="{ACCENT_3}" fill-opacity="0.16" stroke="{ACCENT_3}" stroke-opacity="0.45"/>
  <circle cx="30" cy="28" r="3.5" fill="{ACCENT_3}">
    <animate attributeName="opacity" values="1;0.3;1" dur="2s" repeatCount="indefinite"/>
  </circle>
  <text x="41" y="32" fill="{ACCENT_3}" font-family="{MONO}" font-size="11.5" font-weight="700">NOW</text>
  <text x="96" y="32.5" fill="{t['text']}" font-family="{SANS}" font-size="14" font-weight="500">
    Interning @ <tspan font-weight="700" fill="{ACCENT}">Gravitech Group</tspan> · Building <tspan font-weight="700">AEGis</tspan> (SAST Security CLI) &amp; <tspan font-weight="700">ESP32/Modbus</tspan> AIoT systems.
  </text>
</svg>
"""


def build_section_header(num: str, title: str, subtitle: str, t: dict) -> str:
    return f"""
<svg width="960" height="44" viewBox="0 0 960 44" fill="none" xmlns="http://www.w3.org/2000/svg">
  <text x="2" y="27" fill="{ACCENT}" font-family="{MONO}" font-size="13" font-weight="700">{escape(num)}</text>
  <text x="34" y="27" fill="{t['text']}" font-family="{SANS}" font-size="18" font-weight="800" letter-spacing="-0.3">{escape(title)}</text>
  <text x="958" y="27" text-anchor="end" fill="{t['muted']}" font-family="{MONO}" font-size="12">{escape(subtitle)}</text>
  <line x1="0" y1="40" x2="960" y2="40" stroke="{t['line']}" stroke-width="1"/>
</svg>
"""


def build_card(badge: str, title: str, desc: str, chips: list[str], accent: str, t: dict) -> str:
    lines = wrap_lines(desc, width=35, max_lines=3)
    desc_svg = []
    y = 92
    for line in lines:
        desc_svg.append(
            f'<text x="22" y="{y}" fill="{t["muted"]}" font-family="{SANS}" font-size="13">{escape(line)}</text>'
        )
        y += 19

    chip_svg = []
    cx = 22
    for chip in chips[:3]:
        cw = len(chip) * 7.2 + 18
        chip_svg.append(
            f'<rect x="{cx}" y="158" width="{cw:.1f}" height="24" rx="6" fill="{t["chip"]}"/>'
            f'<text x="{cx + 9}" y="174" fill="{t["chiptext"]}" font-family="{MONO}" font-size="11">{escape(chip)}</text>'
        )
        cx += cw + 8

    return f"""
<svg width="308" height="202" viewBox="0 0 308 202" fill="none" xmlns="http://www.w3.org/2000/svg">
  <rect x="0.75" y="0.75" width="306.5" height="200.5" rx="14" fill="{t['card']}" stroke="{t['line']}" stroke-width="1.2"/>
  <rect x="22" y="18" width="{len(badge) * 7.4 + 20:.1f}" height="22" rx="6" fill="{accent}" fill-opacity="0.15"/>
  <text x="32" y="33" fill="{accent}" font-family="{MONO}" font-size="10.5" font-weight="700">{escape(badge)}</text>
  <text x="286" y="33" text-anchor="end" fill="{t['muted']}" font-family="{MONO}" font-size="13">↗</text>
  <text x="22" y="66" fill="{t['text']}" font-family="{SANS}" font-size="17" font-weight="700">{escape(title)}</text>
  {"".join(desc_svg)}
  {"".join(chip_svg)}
</svg>
"""


def build_stack(t: dict) -> str:
    groups = [
        ("FULL-STACK WEB & MOBILE", ACCENT, ["Next.js", "Nuxt 4", "TypeScript", "React", "Laravel", "Flutter", "PostgreSQL", "Tailwind"]),
        ("EMBEDDED & AIoT", ACCENT_3, ["ESP32 / S3 / C6", "RS485 Modbus RTU", "LoRa", "Raspberry Pi", "KiCad PCB", "C / C++", "HMI"]),
        ("SECURITY, AI & INFRA", ACCENT_2, ["Python", "Pyright", "SAST / AST", "Z3 SMT", "OpenCV", "Docker", "Coolify", "GitHub Actions"]),
    ]

    rows = []
    gy = 20
    for heading, color, items in groups:
        rows.append(
            f'<text x="24" y="{gy + 14}" fill="{color}" font-family="{MONO}" font-size="11.5" font-weight="700">{escape(heading)}</text>'
        )
        cx = 24
        cy = gy + 26
        for item in items:
            iw = len(item) * 7.8 + 26
            rows.append(
                f'<rect x="{cx}" y="{cy}" width="{iw:.1f}" height="30" rx="8" fill="{t["card2"]}" stroke="{t["line"]}"/>'
                f'<text x="{cx + 13}" y="{cy + 19.5}" fill="{t["text"]}" font-family="{MONO}" font-size="12">{escape(item)}</text>'
            )
            cx += iw + 10
        gy += 74

    return f"""
<svg width="960" height="244" viewBox="0 0 960 244" fill="none" xmlns="http://www.w3.org/2000/svg">
  <rect x="0.75" y="0.75" width="958.5" height="242.5" rx="14" fill="{t['card']}" stroke="{t['line']}" stroke-width="1.2"/>
  {"".join(rows)}
</svg>
"""


def build_cta() -> str:
    return f"""
<svg width="960" height="118" viewBox="0 0 960 118" fill="none" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="ctaBg" x1="0" y1="0" x2="960" y2="118" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#0F172A"/>
      <stop offset="50%" stop-color="#1E1B4B"/>
      <stop offset="100%" stop-color="#0F172A"/>
    </linearGradient>
  </defs>
  <rect x="0.5" y="0.5" width="959" height="117" rx="16" fill="url(#ctaBg)" stroke="#312E81"/>
  <text x="36" y="50" fill="#F8FAFC" font-family="{SANS}" font-size="23" font-weight="800">
    Have a system, product, or security problem to solve?
  </text>
  <text x="36" y="80" fill="#CBD5E1" font-family="{SANS}" font-size="14.5">
    Open to Software Engineering, Full-Stack &amp; Embedded AIoT roles — let's build something reliable.
  </text>
  <rect x="726" y="34" width="198" height="48" rx="24" fill="#38BDF8"/>
  <text x="825" y="63" text-anchor="middle" fill="#090D16" font-family="{MONO}" font-size="13.5" font-weight="700">
    abudahem.me →
  </text>
</svg>
"""


def main() -> None:
    write_svg(OUT / "hero.svg", build_hero())
    write_svg(OUT / "cta.svg", build_cta())

    links = [
        ("l-site.svg", "abudahem.me", ACCENT),
        ("l-linkedin.svg", "LinkedIn", "#0A66C2"),
        ("l-github.svg", "GitHub", ACCENT_3),
        ("l-resume.svg", "Resume / CV", ACCENT_2),
        ("l-email.svg", "Contact", AMBER),
    ]

    sections = [
        ("s01.svg", "01", "FLAGSHIP SYSTEMS", "Production · Security · AIoT"),
        ("s02.svg", "02", "WHAT I BUILD", "Full-Stack · Hardware · SAST"),
        ("s03.svg", "03", "SELECTED REPOSITORIES", "Open Source & Client Work"),
        ("s04.svg", "04", "TOOLS I SHIP WITH", "Core Stack"),
        ("s05.svg", "05", "BUILDING IN PUBLIC", "Contribution Graph"),
    ]

    flagship = [
        ("p-aegis.svg", "GRADUATION THESIS", "AEGis Security CLI", "Static security analysis engine detecting CWE vulnerabilities in AI-generated & human code.", ["Python", "Pyright", "SAST"], ACCENT_3),
        ("p-dartaibah.svg", "PRODUCTION SAAS", "Dar Taibah Platform", "Multi-tenant educational SaaS serving 200+ active users with RBAC, NextAuth & Coolify CI/CD.", ["Next.js", "PostgreSQL", "Docker"], ACCENT_2),
        ("p-pond.svg", "EMBEDDED AIoT", "RS485 Smart Fish Pond", "ESP32-S Modbus RTU master/slave network monitoring DO, pH, NH4 & turbidity with HMI.", ["ESP32-S", "Modbus RTU", "C++"], ACCENT),
    ]

    services = [
        ("sv-web.svg", "FULL-STACK WEB", "Web Apps & SaaS", "End-to-end TypeScript platforms with Next.js, Nuxt 4, PostgreSQL, RBAC & Docker deployment.", ["Next.js", "Nuxt 4", "TypeScript"], ACCENT),
        ("sv-iot.svg", "EMBEDDED & IoT", "Hardware & Telemetry", "ESP32/C6/S3 firmware, RS485 Modbus RTU, LoRa sensor nodes, custom KiCad PCBs & HMI.", ["ESP32", "RS485", "KiCad"], ACCENT_3),
        ("sv-sec.svg", "SECURITY & EDGE AI", "SAST & Vision Pipelines", "Static code analyzers, Z3 verification, NIDS/CTI tooling & real-time OpenCV edge inference.", ["Python", "Z3 SMT", "OpenCV"], PINK),
    ]

    selected = [
        ("w-rs485.svg", "MODBUS RTU", "RS485-Sensor-Network", "ESP32 Master + ESP8266 Slave RS485 network with Blynk IoT and 20x4 LCD telemetry.", ["C++", "ESP32", "Blynk"], ACCENT),
        ("w-face.svg", "COMPUTER VISION", "Employee-face-attendance", "Real-time facial recognition attendance pipeline with automated logging and verification.", ["Python", "OpenCV", "Edge AI"], AMBER),
        ("w-flutter.svg", "MOBILE APP", "doctor_appointment_flutter", "Cross-platform healthcare booking application with scheduling and patient workflows.", ["Dart", "Flutter", "Mobile"], ACCENT_2),
    ]

    for theme_name, t in THEMES.items():
        d = DARK_DIR if theme_name == "dark" else LIGHT_DIR
        write_svg(d / "now.svg", build_now_bar(t))
        write_svg(d / "stack.svg", build_stack(t))

        for fname, label, color in links:
            write_svg(d / fname, build_link_pill(label, color, t))

        for fname, num, title, sub in sections:
            write_svg(d / fname, build_section_header(num, title, sub, t))

        for fname, badge, title, desc, chips, color in flagship + services + selected:
            write_svg(d / fname, build_card(badge, title, desc, chips, color, t))

    print("Generated all victor-studios style SVGs in assets/")


if __name__ == "__main__":
    main()
