# Emby 图标库（自建）

自用的 Emby 图标库：播放器 / 媒体服务器、网盘、NAS 与影视分类，全部 512×512 透明 PNG。

<!-- STATS:START -->
图标数：**93**
<!-- STATS:END -->

## 订阅地址

| 版本 | 地址 | 说明 |
| --- | --- | --- |
| 原始（GitHub raw） | `https://raw.githubusercontent.com/zyk06020cc/emby-icons/main/icons.json` | 国内有时打不开 |
| 直连（jsDelivr） | `https://cdn.jsdelivr.net/gh/zyk06020cc/emby-icons@main/icons-direct.json` | 国内更稳，图标同样走 jsDelivr |

两个清单内容一样，只是图标 URL 前缀不同。

## 怎么用

- **ProxyHub_Emby 面板**：设置 → 图标库 → 添加，名称随便填，地址粘上面任意一条；选节点图标时切到这个库搜索。
- **播放器**（SenPlayer / Hills / Yamby / Fileball / 小幻影视）：图标库订阅入口填上面的地址。
- 清单格式：`{"name", "description", "icons":[{"name","url"}]}`，名字就是搜索关键词。

## 图标一览

- 服务器 / 播放器：Emby、Jellyfin、Plex、Infuse、Kodi、Apple TV、Android、Apple、Linux、Docker、NVIDIA、Cloudflare、Google、Netflix、YouTube、Spotify、Telegram、Discord、哔哩哔哩、小米、Sony、qBittorrent、Transmission、Nextcloud、OpenMediaVault、TrueNAS、Unraid、Portainer、Home Assistant、百度网盘、Dropbox、iCloud、Tidal、Stremio、MusicBrainz、Radarr、Sonarr、AList、群晖
- 网盘 / 播放器 / 设备：115、夸克、阿里云盘、迅雷、天翼云盘、移动云盘、UC网盘、PikPak、123云盘、小雅、OneDrive、SenPlayer、Hills、Yamby、Fileball、小幻影视、VidHub、nPlayer、VLC、极空间、飞牛、NAS、媒体库、家庭影院、服务器
- 分类：电影、电视剧、动漫、综艺、纪录片、音乐、少儿、体育、4K、8K、蓝光、原盘、粤语、国语、日剧、韩剧、美剧、华语、直播、演唱会、MV、有声书、课程、游戏、摄影、合集、待看、正在看、已看完

## 维护

- 加图标：把 512×512 透明 PNG 放进 `icons/`，在 `scripts/icon_names.json` 里加一行 `"文件名不含后缀": "显示名"`，push 后 Actions 自动重建清单和 README 里的数量。
- 重新生成图标：`FONT_PATH=fonts/NotoSansCJKsc-Bold.otf python3 scripts/build_icons.py`（需要 Pillow、cairosvg 和 Noto Sans CJK Bold 字体，字体不入库）。
- 生成清单：`python3 scripts/gen_manifest.py`。

## 许可与来源

- 品牌图形来自 [Simple Icons](https://simpleicons.org)（CC0），重绘为白色叠在自绘渐变底上。
- 其余文字图标为本仓库脚本生成。
- 字体 Noto Sans CJK（SIL OFL），仅构建时使用，不随仓库分发。
