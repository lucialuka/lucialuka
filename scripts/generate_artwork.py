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
        f'<style>\n'
        f'  .flow {{ stroke-dasharray: 8 160; animation: dash 5s linear infinite; }}\n'
        f'  @keyframes dash {{ to {{ stroke-dashoffset: -168; }} }}\n'
        f'  @media (prefers-reduced-motion: reduce) {{ .flow {{ animation: none !important; }} }}\n'
        f'</style>\n'
        f'{body}\n'
        f'</svg>\n'
    )
    (ASSETS / name).write_text(svg, encoding="utf-8")


def build_hero(mode, t):
    b = f'<rect x="1" y="1" width="1198" height="398" rx="22" fill="{t["bg"]}" stroke="{t["border"]}"/>\n'
    # Subtle glass accent gradient card on right
    b += f'<rect x="708" y="34" width="452" height="330" rx="18" fill="{t["card"]}" stroke="{t["border"]}"/>\n'
    # Left editorial copy
    b += text(48, 62, "LUCAS QINGYANG FANG", 12, t["accent"], 600, True, 'letter-spacing="1.4"')
    b += text(48, 134, "Hardware–Software", 54, t["ink"], 700, extra='letter-spacing="-2.2"')
    b += text(48, 194, "Co-Design.", 54, t["accent"], 700, extra='letter-spacing="-2.2"')
    b += text(48, 246, "From PyTorch & CUDA to native NVIDIA SM80 SASS.", 19, t["ink"], 500)
    b += text(48, 276, "Decentralized ML theory · OpenAssembler · Reproducible systems.", 15, t["muted"])

    # Bottom minimal pills
    pills = [
        (48, 196, "Hardware Engineering"),
        (256, 174, "Embedded Systems"),
        (442, 110, "MLOps"),
    ]
    for px, pw, label in pills:
        b += f'<rect x="{px}" y="314" width="{pw}" height="34" rx="17" fill="{t["subtle"]}" stroke="{t["border"]}"/>\n'
        b += text(px + pw / 2, 336, label, 13, t["ink"], 500, extra='text-anchor="middle"')

    # Right stack visualization (3 clean layers)
    b += text(736, 68, "SYSTEM STACK · SM80", 11, t["muted"], 600, True, 'letter-spacing="1.2"')
    b += f'<path d="M934 148V286" stroke="{t["border"]}" stroke-width="2" stroke-dasharray="4 4"/>\n'
    b += f'<path d="M934 148V286" stroke="{t["accent"]}" stroke-width="2.5" class="flow" fill="none"/>\n'

    layers = [
        (88, "01 · FRONTEND", "PyTorch FX · @kernel · CUDA .cu", t["accent"], t["accent_soft"]),
        (178, "02 · COMPILER", "Register Alloc · Scoreboards · SM80 ISA", t["indigo"], t["subtle"]),
        (268, "03 · SILICON", "A100 HMMA · CUDA Graphs · Verified SASS", t["emerald"], t["emerald_soft"]),
    ]
    for ly, tag, desc, stroke, tagbg in layers:
        b += f'<rect x="736" y="{ly}" width="396" height="68" rx="14" fill="{t["bg"]}" stroke="{stroke}" stroke-width="1.3"/>\n'
        b += f'<rect x="752" y="{ly + 13}" width="118" height="20" rx="10" fill="{tagbg}"/>\n'
        b += text(762, ly + 27, tag, 10, stroke, 600, True)
        b += text(752, ly + 52, desc, 14, t["ink"], 600)

    wrap(
        f"hero-{mode}.svg",
        "Lucas Fang — Hardware-Software Co-Design",
        "Clean stacked diagram showing PyTorch/CUDA frontends, OpenAssembler SM80 compiler, and NVIDIA A100 silicon.",
        1200,
        400,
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
    print("Generated hero-light.svg, hero-dark.svg, openassembler-light.svg, openassembler-dark.svg")
