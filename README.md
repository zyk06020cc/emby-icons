# Emby 图标库（自建）

自用 Emby 图标库，只保留两张图标：`cy01`、`cy02`，512×512 透明圆角 PNG。

<!-- STATS:START -->
图标数：**27**
<!-- STATS:END -->

## 订阅地址

| 版本 | 地址 | 说明 |
| --- | --- | --- |
| 原始（GitHub raw） | `https://raw.githubusercontent.com/zyk06020cc/emby-icons/main/icons.json` | 国内有时打不开 |
| 直连（jsDelivr） | `https://cdn.jsdelivr.net/gh/zyk06020cc/emby-icons@main/icons-direct.json` | 国内更稳，图标同样走 jsDelivr |

两个清单内容一样，只是图标 URL 前缀不同。

## 怎么用

- **ProxyHub_Emby 面板**：设置 → 图标库 → 添加，名称随便填，地址粘上面任意一条；选节点图标时切到这个库搜索 `cy`。
- **播放器**（SenPlayer / Hills / Yamby / Fileball / 小幻影视）：图标库订阅入口填上面的地址。
- 清单格式：`{"name", "description", "icons":[{"name","url"}]}`，名字就是搜索关键词。

## 图标

| 名称 | 文件 | 说明 |
| --- | --- | --- |
| cy01 | `icons/cy01.png` | 波普网点风，紫发猫耳 + 橙发猫耳，影院座椅 |
| cy02 | `icons/cy02.png` | 同一构图的暖米色版 |

## 维护

- 加图标：把 512×512 透明 PNG 放进 `icons/`，在 `scripts/icon_names.json` 里加一行 `"文件名不含后缀": "显示名"`，push 后 Actions 自动重建清单和 README 里的数量。
- 生成清单：`python3 scripts/gen_manifest.py`。
