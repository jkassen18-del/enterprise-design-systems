#!/usr/bin/env python3
"""Generate <Brand>/tokens.css from <Brand>/tokens.json and check text contrast.

Usage:
  python3 scripts/build-tokens.py          write tokens.css for every tokens.json
  python3 scripts/build-tokens.py --check  fail if a file is stale or contrast is too low
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEXT_PAIRS = [
    ("text-default", "bg-default"),
    ("text-default", "bg-subtle"),
    ("text-muted", "bg-default"),
    ("text-link", "bg-default"),
    ("text-danger", "bg-default"),
    ("text-on-accent", "accent"),
    ("text-on-accent", "accent-hover"),
    ("text-on-secondary", "secondary"),
    ("text-on-danger", "danger"),
    ("header-text", "header-bg"),
]
UI_PAIRS = [("border-strong", "bg-default"), ("border-focus", "bg-default")]


def resolve(tokens, value):
    match = re.fullmatch(r"\{(.+)\}", str(value))
    if not match:
        return value
    node = tokens
    for key in match.group(1).split("."):
        node = node[key]
    return resolve(tokens, node["$value"])


def flatten(tokens, group, prefix):
    lines = {}
    for name, node in group.items():
        if name.startswith("$"):
            continue
        if "$value" in node:
            lines[f"{prefix}-{name}"] = resolve(tokens, node["$value"])
        else:
            lines.update(flatten(tokens, node, f"{prefix}-{name}"))
    return lines


def block(selector, values, indent=""):
    body = "".join(f"{indent}  --{k}: {v};\n" for k, v in values.items())
    return f"{indent}{selector} {{\n{body}{indent}}}\n"


def render(tokens):
    scale = {}
    for group in ("space", "radius", "size", "font", "duration"):
        scale.update(flatten(tokens, tokens[group], group))
    light = flatten(tokens, tokens["theme"]["light"], "color")
    dark = flatten(tokens, tokens["theme"]["dark"], "color")
    return (
        "/* Generated from tokens.json by scripts/build-tokens.py. Do not edit. */\n\n"
        + block(":root", {**scale, **light})
        + "\n:root { color-scheme: light; }\n\n"
        + "@media (prefers-color-scheme: dark) {\n"
        + "  :root:not([data-theme]) { color-scheme: dark; }\n"
        + block(':root:not([data-theme="light"])', dark, "  ")
        + "}\n\n"
        + ":root[data-theme='light'] { color-scheme: light; }\n\n"
        + block(':root[data-theme="dark"]', dark)
        + "\n:root[data-theme='dark'] { color-scheme: dark; }\n"
    ), {"light": light, "dark": dark}


def luminance(colour):
    channels = [int(colour[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    linear = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]


def contrast(a, b):
    high, low = sorted((luminance(a), luminance(b)), reverse=True)
    return (high + 0.05) / (low + 0.05)


def main():
    check = "--check" in sys.argv
    errors = []
    sources = sorted(ROOT.glob("*/tokens.json"))
    for source in sources:
        css, themes = render(json.loads(source.read_text(encoding="utf-8")))
        target = source.with_name("tokens.css")
        brand = source.parent.name
        if not check:
            target.write_text(css, encoding="utf-8")
        elif not target.is_file() or target.read_text(encoding="utf-8") != css:
            errors.append(f"{brand}: tokens.css is stale")
        for mode, values in themes.items():
            for pairs, minimum in ((TEXT_PAIRS, 4.5), (UI_PAIRS, 3.0)):
                for fg, bg in pairs:
                    ratio = contrast(values[f"color-{fg}"], values[f"color-{bg}"])
                    if ratio < minimum:
                        errors.append(f"{brand} {mode}: {fg} on {bg} is {ratio:.2f}:1, needs {minimum}:1")
    for error in errors:
        print(error)
    print(f"{len(sources)} token files, {len(errors)} problems")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
