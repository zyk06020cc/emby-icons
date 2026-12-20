#!/usr/bin/env python3
"""Build the Emby icon library PNGs (512x512, transparent rounded square).

Usage:
    python3 scripts/build_icons.py            # build into ./icons
    python3 scripts/build_icons.py --out dir  # build into dir

Needs: Pillow, cairosvg, and the Noto Sans CJK Bold font at FONT_PATH
(set FONT_PATH env or drop it at fonts/NotoSansCJKsc-Bold.otf).

Brand glyphs come from Simple Icons (CC0, https://simpleicons.org) as white SVGs.
Everything else is a gradient tile with a short label.
"""
import argparse
import io
import os
import sys
import urllib.request

import cairosvg
from PIL import Image, ImageDraw, ImageFont

SIZE = 512
RADIUS = 112
GLYPH = 300

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FONT_PATH = os.environ.get("FONT_PATH") or os.path.join(ROOT, "fonts", "NotoSansCJKsc-Bold.otf")
UA = {"User-Agent": "curl/8"}

# ---------------------------------------------------------------- icon table
# (slug, display name, kind, c1, c2, glyph/text)
#   kind "brand": glyph is a simpleicons slug
#   kind "text" : glyph is the label drawn on the tile
ICONS = [
    # --- media servers / players
    ("Emby", "Emby", "brand", "#52B54B", "#1E6B28", "emby"),
    ("Jellyfin", "Jellyfin", "brand", "#00A4DC", "#005F8A", "jellyfin"),
    ("Plex", "Plex", "brand", "#C08A00", "#6E4C00", "plex"),
    ("Infuse", "Infuse", "brand", "#FF7A00", "#B34E00", "infuse"),
    ("Kodi", "Kodi", "brand", "#17B2E7", "#0A6F91", "kodi"),
    ("AppleTV", "Apple TV", "brand", "#3A3A3A", "#101010", "appletv"),
    ("Android", "Android", "brand", "#3DDC84", "#1B7F4A", "android"),
    ("Apple", "Apple", "brand", "#8E8E93", "#3A3A3C", "apple"),
    ("Linux", "Linux", "brand", "#B88900", "#5E4600", "linux"),
    ("Docker", "Docker", "brand", "#2496ED", "#0E4F8A", "docker"),
    ("Nvidia", "NVIDIA", "brand", "#76B900", "#3F6500", "nvidia"),
    ("Cloudflare", "Cloudflare", "brand", "#F38020", "#A34E00", "cloudflare"),
    ("Google", "Google", "brand", "#4285F4", "#1A4FA8", "google"),
    ("Netflix", "Netflix", "brand", "#E50914", "#8E0007", "netflix"),
    ("YouTube", "YouTube", "brand", "#FF0000", "#9E0000", "youtube"),
    ("Spotify", "Spotify", "brand", "#1DB954", "#0D7030", "spotify"),
    ("Telegram", "Telegram", "brand", "#26A5E4", "#0E6590", "telegram"),
    ("Discord", "Discord", "brand", "#5865F2", "#2E38A8", "discord"),
    ("Bilibili", "哔哩哔哩", "brand", "#00A1D6", "#00658A", "bilibili"),
    ("Xiaomi", "小米", "brand", "#D95200", "#8A3600", "xiaomi"),
    ("Sony", "Sony", "brand", "#3A3A3A", "#111111", "sony"),
    ("qBittorrent", "qBittorrent", "brand", "#2F67BA", "#173A70", "qbittorrent"),
    ("Transmission", "Transmission", "brand", "#B08510", "#5E4400", "transmission"),
    ("Nextcloud", "Nextcloud", "brand", "#0082C9", "#004E7A", "nextcloud"),
    ("OpenMediaVault", "OpenMediaVault", "brand", "#5D9CEC", "#2A5FA8", "openmediavault"),
    ("TrueNAS", "TrueNAS", "brand", "#0095D5", "#005A82", "truenas"),
    ("Unraid", "Unraid", "brand", "#C07E1E", "#6B4300", "unraid"),
    ("Portainer", "Portainer", "brand", "#13BEF9", "#07749B", "portainer"),
    ("HomeAssistant", "Home Assistant", "brand", "#41BDF5", "#0A7CA8", "homeassistant"),
    ("Baidu", "百度网盘", "brand", "#2932E1", "#131A8C", "baidu"),
    ("Dropbox", "Dropbox", "brand", "#0061FF", "#003B9E", "dropbox"),
    ("iCloud", "iCloud", "brand", "#3693F3", "#0F5FB0", "icloud"),
    ("Tidal", "Tidal", "brand", "#2A2A2A", "#0A0A0A", "tidal"),
    ("Stremio", "Stremio", "brand", "#4A90E2", "#1E5AA8", "stremio"),
    ("MusicBrainz", "MusicBrainz", "brand", "#BA478F", "#6E1F52", "musicbrainz"),
    ("Radarr", "Radarr", "brand", "#C99400", "#7A5800", "radarr"),
    ("Sonarr", "Sonarr", "brand", "#35C5F4", "#0B7FA8", "sonarr"),
    ("Alist", "AList", "brand", "#4A90D9", "#1F5C9E", "alist"),
    ("Synology", "群晖", "brand", "#B5B5B6", "#5E5E5E", "synology"),

    # --- Chinese drives / players / categories (text tiles)
    ("115", "115", "text", "#1565C0", "#0A3B75", "115"),
    ("Quark", "夸克", "text", "#2F6BFF", "#12349E", "夸克"),
    ("AliyunDrive", "阿里云盘", "text", "#3B5BFD", "#1A2FA0", "阿里云盘"),
    ("Xunlei", "迅雷", "text", "#1E88E5", "#0B4C8C", "迅雷"),
    ("TianyiCloud", "天翼云盘", "text", "#0D47A1", "#06295E", "天翼云盘"),
    ("MobileCloud", "移动云盘", "text", "#1E88E5", "#0C4E8A", "移动云盘"),
    ("UC", "UC网盘", "text", "#FF6A00", "#A84200", "UC网盘"),
    ("PikPak", "PikPak", "text", "#00A0E9", "#00618E", "PikPak"),
    ("123Pan", "123云盘", "text", "#00A651", "#00612F", "123云盘"),
    ("Xiaoya", "小雅", "text", "#7E57C2", "#4527A0", "小雅"),
    ("OneDrive", "OneDrive", "text", "#0078D4", "#004A85", "OneDrive"),
    ("SenPlayer", "SenPlayer", "text", "#0F172A", "#020617", "SenPlayer"),
    ("Hills", "Hills", "text", "#1F2937", "#0B1220", "Hills"),
    ("Yamby", "Yamby", "text", "#0B7285", "#05424E", "Yamby"),
    ("Fileball", "Fileball", "text", "#1E88E5", "#0B4C8C", "Fileball"),
    ("Xiaohuan", "小幻影视", "text", "#6D28D9", "#3B0F8A", "小幻影视"),
    ("VidHub", "VidHub", "text", "#111827", "#000000", "VidHub"),
    ("nPlayer", "nPlayer", "text", "#2D2D2D", "#0A0A0A", "nPlayer"),
    ("VLC", "VLC", "text", "#C96A00", "#7A3D00", "VLC"),
    ("Jizhipan", "极空间", "text", "#1A73E8", "#0A3F8A", "极空间"),
    ("Feiniu", "飞牛", "text", "#0EA5E9", "#075E85", "飞牛"),
    ("NAS", "NAS", "text", "#334155", "#0F172A", "NAS"),
    ("MediaLibrary", "媒体库", "text", "#1F2937", "#0B1220", "媒体库"),
    ("HomeTheater", "家庭影院", "text", "#4C1D95", "#24094F", "家庭影院"),
    ("Server", "服务器", "text", "#0F766E", "#06403C", "服务器"),

    # --- library categories
    ("Movies", "电影", "text", "#E53935", "#8E0000", "电影"),
    ("TV", "电视剧", "text", "#8E24AA", "#4A0072", "电视剧"),
    ("Anime", "动漫", "text", "#FF7043", "#B3360F", "动漫"),
    ("Variety", "综艺", "text", "#D9A800", "#7A5F00", "综艺"),
    ("Documentary", "纪录片", "text", "#43A047", "#1B5E20", "纪录片"),
    ("Music", "音乐", "text", "#EC407A", "#8E1646", "音乐"),
    ("Kids", "少儿", "text", "#29B6F6", "#0A6E9E", "少儿"),
    ("Sports", "体育", "text", "#FB8C00", "#A35200", "体育"),
    ("4K", "4K", "text", "#212121", "#000000", "4K"),
    ("8K", "8K", "text", "#37474F", "#0E1518", "8K"),
    ("BluRay", "蓝光", "text", "#1565C0", "#0A2E6B", "蓝光"),
    ("Remux", "原盘", "text", "#455A64", "#162026", "原盘"),
    ("Cantonese", "粤语", "text", "#00897B", "#00403A", "粤语"),
    ("Mandarin", "国语", "text", "#D32F2F", "#7A0000", "国语"),
    ("JDrama", "日剧", "text", "#AD1457", "#52001F", "日剧"),
    ("KDrama", "韩剧", "text", "#6A1B9A", "#2A0048", "韩剧"),
    ("UDrama", "美剧", "text", "#1976D2", "#0A3575", "美剧"),
    ("Chinese", "华语", "text", "#C2185B", "#65002B", "华语"),
    ("Live", "直播", "text", "#D81B60", "#75002F", "直播"),
    ("Concert", "演唱会", "text", "#7B1FA2", "#32005C", "演唱会"),
    ("MV", "MV", "text", "#F4511E", "#942700", "MV"),
    ("Audiobook", "有声书", "text", "#5D4037", "#24160F", "有声书"),
    ("Course", "课程", "text", "#0097A7", "#004E56", "课程"),
    ("Games", "游戏", "text", "#7CB342", "#3B6616", "游戏"),
    ("Photography", "摄影", "text", "#00838F", "#004047", "摄影"),
    ("Collection", "合集", "text", "#546E7A", "#1E2C33", "合集"),
    ("Watchlist", "待看", "text", "#78909C", "#2E3C43", "待看"),
    ("Watching", "正在看", "text", "#26A69A", "#005F56", "正在看"),
    ("Watched", "已看完", "text", "#66BB6A", "#2A6E2E", "已看完"),
]


def _hex(c):
    c = c.lstrip("#")
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))


def _tile(c1, c2):
    """Vertical gradient with a soft top highlight, clipped to a rounded square."""
    top, bot = _hex(c1), _hex(c2)
    img = Image.new("RGB", (SIZE, SIZE))
    d = ImageDraw.Draw(img)
    for y in range(SIZE):
        t = y / (SIZE - 1)
        d.line([(0, y), (SIZE, y)], fill=tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3)))
    # top highlight
    hl = Image.new("L", (SIZE, SIZE), 0)
    hd = ImageDraw.Draw(hl)
    for y in range(SIZE // 2):
        hd.line([(0, y), (SIZE, y)], fill=int(46 * (1 - y / (SIZE // 2)) ** 2))
    img = Image.composite(Image.new("RGB", (SIZE, SIZE), (255, 255, 255)), img, hl)
    # rounded mask
    mask = Image.new("L", (SIZE, SIZE), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, SIZE - 1, SIZE - 1], radius=RADIUS, fill=255)
    out = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
    out.paste(img, (0, 0), mask)
    return out


def _brand(slug):
    url = f"https://cdn.simpleicons.org/{slug}/ffffff"
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r:
        svg = r.read()
    png = cairosvg.svg2png(bytestring=svg, output_width=GLYPH, output_height=GLYPH)
    g = Image.open(io.BytesIO(png)).convert("RGBA")
    # keep only the white glyph
    alpha = g.split()[3]
    white = Image.new("RGBA", g.size, (255, 255, 255, 255))
    white.putalpha(alpha)
    return white


def _text(label, color="#ffffff"):
    img = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
    n = len(label)
    if n <= 2:
        size = 210 if label.isascii() else 200
    elif n == 3:
        size = 168 if label.isascii() else 150
    elif n == 4:
        size = 118
    elif n == 5:
        size = 96
    else:
        size = 84
    limit = int(SIZE * 0.68)
    while True:
        font = ImageFont.truetype(FONT_PATH, size)
        tmp = ImageDraw.Draw(img)
        bb = tmp.textbbox((0, 0), label, font=font)
        if bb[2] - bb[0] <= limit or size <= 40:
            break
        size -= 4
    d = ImageDraw.Draw(img)
    bbox = d.textbbox((0, 0), label, font=font)
    w, h = bbox[2] - bbox[0], bbox[3] - bbox[1]
    x = (SIZE - w) // 2 - bbox[0]
    y = (SIZE - h) // 2 - bbox[1]
    d.text((x + 4, y + 6), label, font=font, fill=(0, 0, 0, 70))
    d.text((x, y), label, font=font, fill=color)
    return img


def build(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    ok = fail = 0
    for slug, _name, kind, c1, c2, glyph in ICONS:
        tile = _tile(c1, c2)
        try:
            g = _brand(glyph) if kind == "brand" else _text(glyph)
        except Exception as e:  # a missing brand glyph still gets a text tile
            print(f"  ! {slug}: {e} -> text fallback", file=sys.stderr)
            g = _text(glyph if glyph else slug[:6])
            fail += 1
        else:
            ok += 1
        x = (SIZE - g.width) // 2
        y = (SIZE - g.height) // 2
        tile.alpha_composite(g, (x, y))
        tile.save(os.path.join(out_dir, f"{slug}.png"), optimize=True)
    print(f"built {len(ICONS)} icons ({ok} glyphs, {fail} fallbacks) -> {out_dir}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=os.path.join(ROOT, "icons"))
    build(ap.parse_args().out)
