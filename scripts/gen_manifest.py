#!/usr/bin/env python3
"""Rebuild icons.json / icons-direct.json / README stats from icons/*.png.

Run locally or in CI after adding or removing PNGs under icons/.
"""
import json
import os
import pathlib
import urllib.parse

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
ICONS = ROOT / "icons"
NAMES = json.loads((HERE / "icon_names.json").read_text(encoding="utf-8"))

RAW_BASE = "https://raw.githubusercontent.com/zyk06020cc/emby-icons/main/icons/"
JSD_BASE = "https://cdn.jsdelivr.net/gh/zyk06020cc/emby-icons@main/icons/"

TITLE = "自建 Emby 图标库"
DESC = "自用图标库：透明圆角图标，PNG 512×512 / 动态 GIF 320×320"


def entries(base):
    out = []
    for p in sorted(
        (q for q in ICONS.iterdir() if q.suffix.lower() in (".png", ".gif")),
        key=lambda x: x.stem.lower(),
    ):
        out.append({"name": NAMES.get(p.stem, p.stem), "url": base + urllib.parse.quote(p.name)})
    return out


def main():
    icons = entries(RAW_BASE)
    if not icons:
        raise SystemExit("no icons found under icons/")
    manifest = {"name": TITLE, "description": DESC, "icons": icons}
    (ROOT / "icons.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    direct = {"name": TITLE, "description": DESC, "icons": entries(JSD_BASE)}
    (ROOT / "icons-direct.json").write_text(json.dumps(direct, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    readme = ROOT / "README.md"
    text = readme.read_text(encoding="utf-8") if readme.exists() else ""
    start, end = "<!-- STATS:START -->", "<!-- STATS:END -->"
    if start in text and end in text:
        block = f"{start}\n图标数：**{len(icons)}**\n{end}"
        text = text.split(start)[0] + block + text.split(end)[1]
        readme.write_text(text, encoding="utf-8")
    print(f"manifest: {len(icons)} icons, {os.path.getsize(ROOT / 'icons.json')} bytes")


if __name__ == "__main__":
    main()
