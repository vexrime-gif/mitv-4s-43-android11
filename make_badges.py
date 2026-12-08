#!/usr/bin/env python3
"""Generate local for-the-badge style SVG badges for the README (no external services)."""
import os
import unicodedata

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "badges")
os.makedirs(OUT, exist_ok=True)

FONT = 11.0
PAD = 10.0


def char_w(ch: str) -> float:
    if ch == " ":
        return 3.6
    if unicodedata.east_asian_width(ch) in ("W", "F"):
        return 11.0
    if ch.isupper() or ch.isdigit():
        return 7.4
    if ch in ".,:/+()|'":
        return 4.2
    return 6.2


def text_w(s: str) -> float:
    return sum(char_w(c) for c in s)


def esc(s: str) -> str:
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
             .replace('"', "&quot;"))


def badge(path: str, label: str, value: str, color: str,
          label_bg: str = "#1D1D1F", value_fg: str = "#FFFFFF") -> None:
    lw = round(text_w(label) + PAD * 2)
    vw = round(text_w(value) + PAD * 2)
    w = lw + vw
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="28" role="img" aria-label="{esc(label)}: {esc(value)}">
  <title>{esc(label)}: {esc(value)}</title>
  <rect width="{w}" height="28" rx="3" fill="{label_bg}"/>
  <rect x="{lw}" width="{vw}" height="28" rx="3" fill="{color}"/>
  <rect x="{lw}" width="6" height="28" fill="{color}"/>
  <g fill="#FFFFFF" font-family="Verdana,DejaVu Sans,Geneva,sans-serif" font-size="{FONT:g}" font-weight="bold" text-anchor="middle">
    <text x="{lw / 2:.1f}" y="19">{esc(label)}</text>
    <text x="{lw + vw / 2:.1f}" y="19">{esc(value)}</text>
  </g>
</svg>
'''
    with open(os.path.join(OUT, path), "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"{path}: {w}x28")


# shared
badge("github-v155.svg", "GitHub", "v1.5.5", "#0066CC")
badge("android-11.svg", "Android", "11 (API 30)", "#15803D")
badge("magisk-31.svg", "Magisk", "31.1", "#0F766E")
badge("ninohome-421.svg", "NinoHome", "4.2.1", "#6D28D9")

langs = {
    "ru": ("Ядро", "СКАЧАТЬ"),
    "en": ("Kernel", "DOWNLOAD"),
    "zh": ("内核", "下载"),
    "fi": ("Ydin", "LATAA"),
}
for code, (kernel, dl) in langs.items():
    badge(f"kernel-{code}.svg", kernel, "4.9.243+", "#4338CA")
    badge(f"btn-wipedata-{code}.svg", dl, "v1.5.5 WIPEDATA", "#0066CC")
    badge(f"btn-keepdata-{code}.svg", dl, "v1.5.5 KEEPDATA", "#4338CA")
