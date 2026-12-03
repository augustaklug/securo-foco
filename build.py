"""Writes securo-plugin.json from a few numbers per theme.

Every color is computed in OKLCH (lightness, chroma, hue), so the five themes
share the same lightness steps and only differ in hue and in how much color
the accent and the neutrals carry. Run `python build.py` after changing
THEMES or the steps in `build`; tests/test_manifest.py fails if the manifest
on disk is not what this file writes.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

ROOT = Path(__file__).parent

# key, name (pt-BR, en), hue, how much of the hue the neutrals carry, accent chroma (light, dark)
THEMES = [
    ("ardosia", "Foco Ardósia", "Focus Slate", 255, 1.0, 0.105, 0.085),
    ("salvia", "Foco Sálvia", "Focus Sage", 160, 1.0, 0.080, 0.075),
    ("areia", "Foco Areia", "Focus Sand", 75, 1.2, 0.075, 0.075),
    ("ameixa", "Foco Ameixa", "Focus Plum", 335, 1.0, 0.095, 0.075),
    ("grafite", "Foco Grafite", "Focus Graphite", 255, 0.35, 0.012, 0.010),
]
#: The twelve chart hues, as steps from the theme's own: every hue once, neighbours far apart.
CHART_HUES = [(i * 150) % 360 for i in range(12)]
RADIUS = 0.5


def oklch(lightness: float, chroma: float, hue: float) -> str:
    """An OKLCH color as #RRGGBB, clipped to sRGB."""
    a = chroma * math.cos(math.radians(hue))
    b = chroma * math.sin(math.radians(hue))
    l = (lightness + 0.3963377774 * a + 0.2158037573 * b) ** 3
    m = (lightness - 0.1055613458 * a - 0.0638541728 * b) ** 3
    s = (lightness - 0.0894841775 * a - 1.2914855480 * b) ** 3
    linear = (
        4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s,
        -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s,
        -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s,
    )
    channels = []
    for value in linear:
        value = min(1.0, max(0.0, value))
        value = 12.92 * value if value <= 0.0031308 else 1.055 * value ** (1 / 2.4) - 0.055
        channels.append(round(value * 255))
    return "#%02X%02X%02X" % tuple(channels)


def build(hue: float, neutral: float, accent_light: float, accent_dark: float) -> tuple[dict, dict]:
    light = {
        "background": oklch(0.972, 0.005 * neutral, hue),
        "foreground": oklch(0.29, 0.02 * neutral, hue),
        "card": oklch(0.993, 0.003 * neutral, hue),
        "primary": oklch(0.46, accent_light, hue),
        "primary-foreground": "#FFFFFF",
        "muted": oklch(0.948, 0.007 * neutral, hue),
        "muted-foreground": oklch(0.47, 0.02 * neutral, hue),
        "border": oklch(0.885, 0.009 * neutral, hue),
    }
    dark = {
        "background": oklch(0.20, 0.010 * neutral, hue),
        "foreground": oklch(0.90, 0.010 * neutral, hue),
        "card": oklch(0.235, 0.011 * neutral, hue),
        "primary": oklch(0.77, accent_dark, hue),
        "primary-foreground": oklch(0.20, 0.03 * neutral, hue),
        "muted": oklch(0.275, 0.012 * neutral, hue),
        "muted-foreground": oklch(0.72, 0.015 * neutral, hue),
        "border": oklch(0.33, 0.012 * neutral, hue),
    }
    for colors, lightness, chroma in ((light, 0.58, 0.085), (dark, 0.74, 0.080)):
        # The first series is the accent itself; a theme without one (Grafite) gets a grey.
        colors["chart-1"] = colors["primary"] if accent_light > 0.05 else oklch(lightness, 0.02, hue)
        for i in range(1, 12):
            colors[f"chart-{i + 1}"] = oklch(lightness, chroma, (hue + CHART_HUES[i]) % 360)
    light["chart-muted"] = oklch(0.72, 0.008, hue)
    dark["chart-muted"] = oklch(0.50, 0.010, hue)
    # Money in and out differ in lightness as well as hue, for people who confuse red and green.
    light["chart-income"], light["chart-expense"] = oklch(0.60, 0.095, 158), oklch(0.48, 0.115, 28)
    dark["chart-income"], dark["chart-expense"] = oklch(0.78, 0.095, 158), oklch(0.66, 0.115, 28)
    return light, dark


def manifest() -> dict:
    themes = []
    for key, pt, en, hue, neutral, accent_light, accent_dark in THEMES:
        light, dark = build(hue, neutral, accent_light, accent_dark)
        themes.append({"key": key, "name": {"en": en, "pt-BR": pt}, "light": light, "dark": dark, "radius": RADIUS})
    return {
        "id": "augustaklug/securo-foco",
        "name": "Foco",
        "description": {
            "en": "Calm themes with one accent, soft contrast and quiet charts, in light and dark.",
            "pt-BR": "Temas calmos, com um só acento, contraste suave e gráficos discretos, em claro e escuro.",
        },
        "version": "0.1.0",
        "repository": "https://github.com/augustaklug/securo-foco",
        "license": "AGPL-3.0-only",
        "min_securo_version": "0.24.0",
        "contributes": {"themes": themes},
    }


def rendered() -> str:
    return json.dumps(manifest(), indent=2, ensure_ascii=False) + "\n"


if __name__ == "__main__":
    (ROOT / "securo-plugin.json").write_text(rendered(), encoding="utf-8", newline="\n")
    print(f"securo-plugin.json: {len(manifest()['contributes']['themes'])} themes")
