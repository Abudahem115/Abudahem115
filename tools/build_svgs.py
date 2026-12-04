"""Generate custom dark-HUD / bento-style SVG assets for Abudahem115's GitHub profile."""

from pathlib import Path
import html

OUT_DIR = Path(__file__).resolve().parent.parent / "assets"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def write_svg(name: str, content: str) -> None:
    path = OUT_DIR / name
    path.write_text(content.strip() + "\n", encoding="utf-8")
    print(f"Generated {path}")


def build_hero_banner() -> str:
    return """
<svg width="900" height="240" viewBox="0 0 900 240" fill="none" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="bgGrad" x1="0" y1="0" x2="900" y2="240" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#090D16"/>
      <stop offset="55%" stop-color="#0D1321"/>
      <stop offset="100%" stop-color="#0A192F"/>
    </linearGradient>
    <linearGradient id="accentGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#38BDF8"/>
      <stop offset="50%" stop-color="#818CF8"/>
      <stop offset="100%" stop-color="#34D399"/>
    </linearGradient>
    <pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse">
      <path d="M 32 0 L 0 0 0 32" fill="none" stroke="#1E293B" stroke-width="0.6" stroke-opacity="0.45"/>
    </pattern>
  </defs>

  <!-- Base Card -->
  <rect x="1" y="1" width="898" height="238" rx="14" fill="url(#bgGrad)" stroke="#1E293B" stroke-width="1.5"/>
  <rect x="1" y="1" width="898" height="238" rx="14" fill="url(#grid)"/>

  <!-- Top Accent Line -->
  <rect x="24" y="1" width="852" height="2.5" rx="1.25" fill="url(#accentGrad)"/>

  <!-- Terminal Header Dots -->
  <circle cx="30" cy="26" r="5" fill="#EF4444" fill-opacity="0.85"/>
  <circle cx="48" cy="26" r="5" fill="#F59E0B" fill-opacity="0.85"/>
  <circle cx="66" cy="26" r="5" fill="#10B981" fill-opacity="0.85"/>
  <text x="86" y="30" fill="#64748B" font-family="'JetBrains Mono', 'Fira Code', Consolas, monospace" font-size="12">
    abudahem@bangkok:~/systems — zsh
  </text>

  <!-- Live Status Pill -->
  <rect x="708" y="16" width="168" height="22" rx="11" fill="#0F172A" stroke="#1E293B" stroke-width="1"/>
  <circle cx="723" cy="27" r="4" fill="#34D399">
    <animate attributeName="opacity" values="1;0.35;1" dur="2.2s" repeatCount="indefinite"/>
  </circle>
  <text x="734" y="31" fill="#94A3B8" font-family="'JetBrains Mono', Consolas, monospace" font-size="11">
    ONLINE · OPEN TO WORK
  </text>

  <!-- Main Name & Title -->
  <text x="32" y="92" fill="#F8FAFC" font-family="'Inter', 'Segoe UI', system-ui, sans-serif" font-size="36" font-weight="800" letter-spacing="-0.5">
    Abdulrahman Majae
  </text>
  <text x="394" y="92" fill="#38BDF8" font-family="'JetBrains Mono', Consolas, monospace" font-size="18" font-weight="600">
    @Abudahem115
  </text>

  <text x="32" y="124" fill="#CBD5E1" font-family="'Inter', 'Segoe UI', system-ui, sans-serif" font-size="15.5" font-weight="500">
    Full-Stack Engineer · Embedded AIoT Architect · Static Security Systems
  </text>

  <!-- Subtle Prompt Line -->
  <text x="32" y="156" fill="#64748B" font-family="'JetBrains Mono', Consolas, monospace" font-size="12.5">
    <tspan fill="#34D399">$</tspan>
    <tspan fill="#94A3B8"> focus --pillars </tspan>
    <tspan fill="#38BDF8">"Next.js / Nuxt 4"</tspan>
    <tspan fill="#64748B"> · </tspan>
    <tspan fill="#818CF8">"ESP32 + Modbus RTU"</tspan>
    <tspan fill="#64748B"> · </tspan>
    <tspan fill="#34D399">"SAST / Z3 / CTI"</tspan>
  </text>

  <!-- Bottom Meta Pills -->
  <g transform="translate(32, 182)">
    <rect x="0" y="0" width="175" height="30" rx="7" fill="#111827" stroke="#1E293B"/>
    <text x="14" y="19" fill="#E2E8F0" font-family="'JetBrains Mono', Consolas, monospace" font-size="11.5">
      Intern @ Gravitech Group
    </text>

    <rect x="187" y="0" width="165" height="30" rx="7" fill="#111827" stroke="#1E293B"/>
    <text x="201" y="19" fill="#E2E8F0" font-family="'JetBrains Mono', Consolas, monospace" font-size="11.5">
      CS @ YRU (GPA 3.47)
    </text>

    <rect x="364" y="0" width="150" height="30" rx="7" fill="#111827" stroke="#1E293B"/>
    <text x="378" y="19" fill="#E2E8F0" font-family="'JetBrains Mono', Consolas, monospace" font-size="11.5">
      Bangkok, Thailand
    </text>

    <rect x="526" y="0" width="178" height="30" rx="7" fill="#111827" stroke="#1E293B"/>
    <text x="540" y="19" fill="#38BDF8" font-family="'JetBrains Mono', Consolas, monospace" font-size="11.5">
      4 Langs: AR · TH · EN · MS
    </text>

    <rect x="716" y="0" width="120" height="30" rx="7" fill="#0F172A" stroke="#38BDF8" stroke-opacity="0.45"/>
    <text x="733" y="19" fill="#38BDF8" font-family="'JetBrains Mono', Consolas, monospace" font-size="11.5" font-weight="600">
      abudahem.me
    </text>
  </g>
</svg>
"""


def build_system_hud() -> str:
    rows = [
        ("CURRENT_ROLE", "Software Engineering & Full-Stack Intern @ Gravitech Group", "#38BDF8"),
        ("GRAD_THESIS", "AEGis — Static Security Analysis CLI (Python / Pyright / SAST)", "#34D399"),
        ("PRODUCTION", "Dar Taibah Multi-Tenant SaaS (Next.js + Postgres, 200+ users)", "#818CF8"),
        ("HARDWARE_LAB", "ESP32-S3 / C6 · RS485 Modbus RTU · LoRa · Custom KiCad PCBs", "#F59E0B"),
        ("COMPETITIVE", "1st Runner-Up NCSA CTF 2026 · Top 20 NTU Hackathon · Super AI S5", "#F472B6"),
    ]

    row_svg = []
    y = 74
    for key, val, color in rows:
        row_svg.append(f"""
  <text x="28" y="{y}" fill="{color}" font-family="'JetBrains Mono', Consolas, monospace" font-size="12" font-weight="700">{html.escape(key)}</text>
  <text x="158" y="{y}" fill="#64748B" font-family="'JetBrains Mono', Consolas, monospace" font-size="12">::</text>
  <text x="184" y="{y}" fill="#E2E8F0" font-family="'Inter', 'Segoe UI', sans-serif" font-size="13">{html.escape(val)}</text>""")
        y += 30

    return f"""
<svg width="900" height="230" viewBox="0 0 900 230" fill="none" xmlns="http://www.w3.org/2000/svg">
  <rect x="1" y="1" width="898" height="228" rx="12" fill="#0B111E" stroke="#1E293B" stroke-width="1.5"/>
  <rect x="1" y="1" width="898" height="36" rx="12" fill="#0F172A"/>
  <line x1="1" y1="37" x2="899" y2="37" stroke="#1E293B" stroke-width="1"/>
  <text x="24" y="24" fill="#94A3B8" font-family="'JetBrains Mono', Consolas, monospace" font-size="12" font-weight="600">
    SYSTEM_TELEMETRY // WHOAMI.JSON
  </text>
  <text x="772" y="24" fill="#34D399" font-family="'JetBrains Mono', Consolas, monospace" font-size="11.5">
    [VERIFIED_BUILD]
  </text>
  {"".join(row_svg)}
</svg>
"""


def build_projects_bento() -> str:
    projects = [
        (
            "AEGis Security CLI",
            "STATIC ANALYSIS · PYTHON",
            "SAST engine detecting CWE vulnerabilities in AI-generated & human code with patch evaluation.",
            "Python · Pyright · AST",
            "#34D399",
        ),
        (
            "RS485 Multi-Sensor Pond",
            "EMBEDDED AIoT · MODBUS",
            "ESP32-S Master/Slave RS485 Modbus RTU network monitoring DO, pH, NH4 & turbidity + HMI.",
            "C++ · ESP32 · Modbus RTU",
            "#38BDF8",
        ),
        (
            "Dar Taibah SaaS",
            "FULL-STACK · MULTI-TENANT",
            "Production educational SaaS serving 200+ active users with RBAC, NextAuth & Coolify CI/CD.",
            "Next.js · PostgreSQL · Docker",
            "#818CF8",
        ),
        (
            "Employee Face Attendance",
            "EDGE AI · COMPUTER VISION",
            "Real-time facial recognition attendance pipeline with edge inference and automated logging.",
            "Python · OpenCV · Edge AI",
            "#F59E0B",
        ),
    ]

    cards = []
    positions = [(0, 0), (456, 0), (0, 144), (456, 144)]
    for (title, tag, desc, stack, color), (dx, dy) in zip(projects, positions):
        # Wrap desc cleanly into two lines if needed
        words = desc.split()
        line1, line2 = [], []
        for w in words:
            if len(" ".join(line1 + [w])) <= 54:
                line1.append(w)
            else:
                line2.append(w)

        cards.append(f"""
  <g transform="translate({dx}, {dy})">
    <rect x="1" y="1" width="442" height="130" rx="12" fill="#0B111E" stroke="#1E293B" stroke-width="1.5"/>
    <rect x="1" y="18" width="3" height="28" rx="1.5" fill="{color}"/>
    <text x="20" y="30" fill="#F8FAFC" font-family="'Inter', 'Segoe UI', sans-serif" font-size="16" font-weight="700">{html.escape(title)}</text>
    <text x="20" y="48" fill="{color}" font-family="'JetBrains Mono', Consolas, monospace" font-size="10.5" font-weight="600">{html.escape(tag)}</text>
    <text x="20" y="72" fill="#94A3B8" font-family="'Inter', 'Segoe UI', sans-serif" font-size="12.5">{html.escape(" ".join(line1))}</text>
    <text x="20" y="90" fill="#94A3B8" font-family="'Inter', 'Segoe UI', sans-serif" font-size="12.5">{html.escape(" ".join(line2))}</text>
    <text x="20" y="114" fill="#64748B" font-family="'JetBrains Mono', Consolas, monospace" font-size="11">{html.escape(stack)}</text>
  </g>""")

    return f"""
<svg width="900" height="276" viewBox="0 0 900 276" fill="none" xmlns="http://www.w3.org/2000/svg">
  {"".join(cards)}
</svg>
"""


def build_tech_matrix() -> str:
    pillars = [
        ("WEB & MOBILE", "Next.js · Nuxt 4 · TypeScript · Laravel · Flutter · Tailwind", "#38BDF8"),
        ("EMBEDDED & IoT", "ESP32 / S3 / C6 · RS485 Modbus RTU · LoRa · Raspberry Pi · KiCad", "#34D399"),
        ("SECURITY & AI", "SAST / AST · Z3 SMT · NIDS · CTI · Python · OpenCV · PyTorch", "#F472B6"),
        ("INFRA & DATA", "PostgreSQL · Docker · Coolify · Traefik · GitHub Actions · n8n", "#818CF8"),
    ]

    blocks = []
    y = 48
    for label, items, color in pillars:
        blocks.append(f"""
  <rect x="20" y="{y}" width="860" height="36" rx="8" fill="#0F172A" stroke="#1E293B" stroke-width="1"/>
  <rect x="20" y="{y}" width="4" height="36" rx="2" fill="{color}"/>
  <text x="36" y="{y + 22}" fill="{color}" font-family="'JetBrains Mono', Consolas, monospace" font-size="11.5" font-weight="700">{html.escape(label)}</text>
  <text x="180" y="{y + 22}" fill="#E2E8F0" font-family="'JetBrains Mono', Consolas, monospace" font-size="12">{html.escape(items)}</text>""")
        y += 46

    return f"""
<svg width="900" height="240" viewBox="0 0 900 240" fill="none" xmlns="http://www.w3.org/2000/svg">
  <rect x="1" y="1" width="898" height="238" rx="12" fill="#0B111E" stroke="#1E293B" stroke-width="1.5"/>
  <text x="22" y="28" fill="#94A3B8" font-family="'JetBrains Mono', Consolas, monospace" font-size="12" font-weight="600">
    ENGINEERING_MATRIX // CORE STACK
  </text>
  {"".join(blocks)}
</svg>
"""


def main() -> None:
    write_svg("hero.svg", build_hero_banner())
    write_svg("telemetry.svg", build_system_hud())
    write_svg("projects.svg", build_projects_bento())
    write_svg("stack.svg", build_tech_matrix())


if __name__ == "__main__":
    main()
