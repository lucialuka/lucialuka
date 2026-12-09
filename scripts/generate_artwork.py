#!/usr/bin/env python3
"""Generate Apple-fluid light and dark SVG banners for lucialuka's GitHub profile."""

from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"

THEMES = {
    "light": {
        "bg": "#FBFBFD",
        "card": "#FFFFFF",
        "subtle": "#F5F5F7",
        "ink": "#1D1D1F",
        "muted": "#6E6E73",
        "border": "#E5E5EA",
        "accent": "#0066CC",
        "accent_soft": "#EBF4FF",
        "emerald": "#178052",
        "emerald_soft": "#EAF6F0",
        "indigo": "#4B52B8",
    },
    "dark": {
        "bg": "#0D0E12",
        "card": "#15161B",
        "subtle": "#1D1E25",
        "ink": "#F5F5F7",
        "muted": "#98989D",
        "border": "#2A2B33",
        "accent": "#409CFF",
        "accent_soft": "#16263A",
        "emerald": "#34C77B",
        "emerald_soft": "#122B1E",
        "indigo": "#838AF0",
    },
}


def text(x, y, val, size=15, fill="#1D1D1F", weight=400, mono=False, extra=""):
    font = "'SFMono-Regular', ui-monospace, Menlo, Consolas, monospace" if mono else "-apple-system, BlinkMacSystemFont, 'SF Pro Display', 'Segoe UI', Helvetica, Arial, sans-serif"
    return f'<text x="{x}" y="{y}" fill="{fill}" font-family="{font}" font-size="{size}" font-weight="{weight}" {extra}>{escape(str(val))}</text>'


def wrap(name, title, desc, w, h, body):
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc">\n'
        f'<title id="title">{escape(title)}</title><desc id="desc">{escape(desc)}</desc>\n'
        f'{body}\n'
        f'</svg>\n'
    )
    (ASSETS / name).write_text(svg, encoding="utf-8")


def build_hero(mode, t):
    # A quiet editorial hero with an abstract, static glass-and-fluid illustration.
    b = f'<defs><linearGradient id="fluid" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{t["accent"]}"/><stop offset=".52" stop-color="{t["indigo"]}"/><stop offset="1" stop-color="{t["emerald"]}"/></linearGradient><radialGradient id="glow"><stop stop-color="{t["accent"]}" stop-opacity=".30"/><stop offset="1" stop-color="{t["accent"]}" stop-opacity="0"/></radialGradient><filter id="blur"><feGaussianBlur stdDeviation="25"/></filter></defs>\n'
    b += f'<rect x="1" y="1" width="1198" height="438" rx="24" fill="{t["bg"]}" stroke="{t["border"]}"/>\n'
    b += f'<ellipse cx="960" cy="225" rx="245" ry="188" fill="url(#glow)"/>\n'
    b += f'<circle cx="1005" cy="198" r="112" fill="{t["indigo"]}" opacity=".18" filter="url(#blur)"/>\n'
    b += f'<path d="M794 281C779 220 817 128 887 112c67-15 80 34 128 25 51-10 89-79 148-52 69 32 79 135 30 203-45 63-111 42-167 91-52 44-121 48-178 18-48-26-39-79-54-116Z" fill="url(#fluid)" opacity=".34"/>\n'
    b += f'<path d="M838 271c-2-45 27-89 65-105 45-19 67 8 104-2 45-12 75-57 112-34 39 24 42 87 13 128-26 38-70 41-107 71-44 35-98 46-142 24-30-15-44-47-45-82Z" fill="{t["card"]}" opacity=".50"/>\n'
    b += f'<path d="M856 193c47-52 95-25 145-42 50-17 91-58 133-36" fill="none" stroke="{t["card"]}" stroke-width="2" opacity=".82"/>\n'
    b += f'<path d="M826 282c48 38 88 27 130 9 49-22 89-14 143 18" fill="none" stroke="{t["card"]}" stroke-width="2" opacity=".62"/>\n'
    b += f'<circle cx="905" cy="151" r="6" fill="{t["card"]}" opacity=".85"/><circle cx="1107" cy="295" r="4" fill="{t["card"]}" opacity=".8"/>\n'

    b += text(54, 59, "QINGYANG (LUCAS) FANG", 12, t["accent"], 600, True, 'letter-spacing="1.5"')
    b += text(54, 137, "Hardware–Software", 50, t["ink"], 700, extra='letter-spacing="-2"')
    b += text(54, 193, "Co-Design", 50, t["accent"], 700, extra='letter-spacing="-2"')
    b += text(54, 241, "An electrical and computer engineering student building across", 17, t["ink"], 500)
    b += text(54, 267, "software, AI infrastructure, low-level systems and hardware.", 17, t["ink"], 500)
    b += text(54, 316, "Interested in MLOps, RTL, IC, ASIC/FPGA and power electronics.", 16, t["muted"])
    b += text(54, 344, "I’ve also worked on ML and cryptography research.", 16, t["muted"])
    b += f'<path d="M54 384H638" stroke="{t["border"]}"/>\n'
    b += text(54, 411, "SOFTWARE", 10, t["muted"], 600, True, 'letter-spacing="1.2"')
    b += text(242, 411, "AI SYSTEMS", 10, t["muted"], 600, True, 'letter-spacing="1.2"')
    b += text(430, 411, "HARDWARE", 10, t["muted"], 600, True, 'letter-spacing="1.2"')

    wrap(
        f"hero-{mode}.svg",
        "Lucas Fang — Hardware-Software Co-Design",
        "Hardware-software co-design student interested in MLOps, RTL, IC, ASIC/FPGA, power electronics, and ML and cryptography research.",
        1200,
        440,
        b,
    )


def build_interests(mode, t):
    b = f'<defs><linearGradient id="spectrum" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{t["accent"]}"/><stop offset="1" stop-color="{t["indigo"]}"/></linearGradient><linearGradient id="warm" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{t["emerald"]}"/><stop offset="1" stop-color="{t["accent"]}"/></linearGradient></defs>\n'
    b += f'<rect x="1" y="1" width="1198" height="348" rx="22" fill="{t["bg"]}" stroke="{t["border"]}"/>\n'
    b += text(40, 44, "AREAS I EXPLORE", 11, t["accent"], 600, True, 'letter-spacing="1.4"')
    b += text(40, 82, "Interests across engineering and research.", 27, t["ink"], 600, extra='letter-spacing="-.8"')
    b += text(1160, 79, "SOFTWARE  ·  SILICON  ·  ENERGY  ·  RESEARCH", 10, t["muted"], 500, True, 'text-anchor="end" letter-spacing=".7"')

    cards = [
        (40, "AI OPERATIONS", "MLOps", ("Reliable machine learning", "systems.")),
        (320, "DIGITAL DESIGN", "RTL · IC", ("RTL and integrated circuit", "design.")),
        (600, "COMPUTE", "ASIC / FPGA", ("Custom silicon and", "reconfigurable hardware.")),
        (880, "ENERGY + RESEARCH", "Power electronics", ("ML and cryptography", "research.")),
    ]
    for i, (x, eyebrow, title, desc) in enumerate(cards):
        accent = t["accent"] if i in (0, 2) else t["emerald"]
        tint = t["accent_soft"] if i in (0, 2) else t["emerald_soft"]
        b += f'<rect x="{x}" y="112" width="260" height="198" rx="18" fill="{t["card"]}" stroke="{t["border"]}"/>\n'
        b += f'<circle cx="{x+220}" cy="151" r="40" fill="{tint}"/>\n'
        if i == 0:
            b += f'<path d="M{x+196} 152c12-20 24 20 36 0s24 20 36 0" fill="none" stroke="url(#spectrum)" stroke-width="3" stroke-linecap="round"/>\n'
        elif i == 1:
            b += f'<path d="M{x+202} 138v26m12-38v38m12-30v24m12-17v17" stroke="{accent}" stroke-width="3" stroke-linecap="round"/><circle cx="{x+226}" cy="151" r="28" fill="none" stroke="{accent}" stroke-opacity=".26"/>\n'
        elif i == 2:
            b += f'<path d="M{x+199} 163v-23h17v23h18v-34h17v34h11" fill="none" stroke="url(#warm)" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>\n'
        else:
            b += f'<path d="M{x+195} 158c10-20 19-20 29 0s19 20 29 0" fill="none" stroke="{accent}" stroke-width="3" stroke-linecap="round"/><circle cx="{x+224}" cy="151" r="27" fill="none" stroke="{accent}" stroke-opacity=".24"/>\n'
        b += text(x + 18, 148, eyebrow, 10, accent, 600, True, 'letter-spacing=".7"')
        b += text(x + 18, 209, title, 23, t["ink"], 600, extra='letter-spacing="-.5"')
        b += text(x + 18, 242, desc[0], 12, t["muted"], 400)
        b += text(x + 18, 260, desc[1], 12, t["muted"], 400)
        b += f'<path d="M{x+18} 278H{x+242}" stroke="{t["border"]}"/>\n'
        b += f'<circle cx="{x+224}" cy="294" r="3" fill="{accent}" opacity=".7"/>\n'

    wrap(
        f"interests-{mode}.svg",
        "Lucas Fang — areas of exploration",
        "Apple-fluid overview of interests across MLOps, RTL and IC design, ASIC and FPGA, power electronics, machine learning research, and cryptography research.",
        1200,
        350,
        b,
    )


def build_openassembler(mode, t):
    b = f'<rect x="1" y="1" width="1198" height="338" rx="22" fill="{t["card"]}" stroke="{t["border"]}"/>\n'
    b += f'<rect x="40" y="32" width="176" height="26" rx="13" fill="{t["accent_soft"]}"/>\n'
    b += text(54, 49, "PRIMARY PROJECT · v0.4.0", 11, t["accent"], 600, True)
    b += text(1160, 49, "SM80 / A100 · APACHE 2.0", 11, t["muted"], 500, True, 'text-anchor="end"')

    b += text(40, 102, "OpenAssembler", 42, t["ink"], 700, extra='letter-spacing="-1.6"')
    b += text(40, 134, "Native NVIDIA SASS & cubin compiler for PyTorch models, @kernel Python, CUDA C++, and PTX.", 16, t["muted"])

    # 3 metric tiles
    tiles = [
        (40, "1.3–5.0×", "vs. TorchInductor", "19 of 20 passing A100 runs (Dec 2)", t["emerald"]),
        (420, "52 µs", "Forward Host Enqueue", "Down from 429 µs via CUDA graphs", t["accent"]),
        (800, "5,461", "Tests Passing", "Zero Triton / Inductor / cuBLAS fallback", t["ink"]),
    ]
    for tx, val, title, sub, col in tiles:
        b += f'<rect x="{tx}" y="168" width="360" height="132" rx="16" fill="{t["subtle"]}" stroke="{t["border"]}"/>\n'
        b += text(tx + 22, 222, val, 36, col, 700, extra='letter-spacing="-1.2"')
        b += text(tx + 22, 254, title, 14, t["ink"], 600)
        b += text(tx + 22, 277, sub, 12, t["muted"])

    wrap(
        f"openassembler-{mode}.svg",
        "OpenAssembler v0.4.0 — Native SM80 SASS Compiler",
        "Summary metrics for OpenAssembler v0.4.0 on A100: 1.3-5.0x vs Inductor in 19/20 passing cases, 52 us forward enqueue, 5,461 passing tests.",
        1200,
        340,
        b,
    )


if __name__ == "__main__":
    ASSETS.mkdir(exist_ok=True)
    for mode, palette in THEMES.items():
        build_hero(mode, palette)
        build_openassembler(mode, palette)
        build_interests(mode, palette)
    print("Generated hero, OpenAssembler, and interests light/dark SVGs")
