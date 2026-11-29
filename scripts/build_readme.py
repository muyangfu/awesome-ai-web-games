#!/usr/bin/env python3
"""Generate README.md and README.zh-CN.md from data/games.json."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GAMES = json.loads((ROOT / "data" / "games.json").read_text(encoding="utf-8"))

CATS = [
    ("arcade", "Arcade & Casual", "街机休闲"),
    ("racing", "Racing & Flight", "竞速飞行"),
    ("action", "Action & FPS", "动作射击"),
    ("adventure", "Adventure & RPG", "开放世界 / RPG"),
    ("puzzle", "Puzzle & Strategy", "策略塔防"),
]

SITE_REVIEWED = "2026-11-29"

def fmt_likes(n):
    if not n:
        return "-"
    return f"{n/1000:.1f}k" if n >= 1000 else str(n)

def esc_md(s):
    return (s or "").replace("|", "\\|").replace("\n", " ").strip()

def build_en():
    creators = len({g["author"] for g in GAMES if g.get("author")})
    latest = max((g.get("added", "") for g in GAMES), default="")
    lines = [
        "# WebgameFans — Awesome AI Web Games",
        "",
        f"Curated directory of **{len(GAMES)} playable Claude Fable 5.2 browser games** by **{creators} creators** — instant play, no signup, no download: https://webgame.fans/ (Updated {SITE_REVIEWED}, catalog data {latest}).",
        "",
        "[English](README.md) | [简体中文](README.zh-CN.md)",
        "",
        f"[![Playable Games](https://img.shields.io/badge/Playable%20Games-{len(GAMES)}-624de8?style=flat-square)](https://webgame.fans/)",
        f"[![Creators](https://img.shields.io/badge/Creators-{creators}-ff8a5c?style=flat-square)](https://webgame.fans/)",
        "[![Web Directory](https://img.shields.io/badge/Web%20Version-webgame.fans-0d0d10?style=flat-square)](https://webgame.fans/)",
        "",
        "> **Browse live GIF previews, instant search, genre filters, Random Game picker, and local Favorites on [WebgameFans](https://webgame.fans/).** Every entry links directly to the creator's own live build.",
        "",
        "## Why This List?",
        "- **Playable-only**: No video-only teasers — every link opens a live game in your browser.",
        "- **Model-agnostic**: Tracks standout playable games across all next-gen AI coding models.",
        "- **Creator credit**: Every game links straight to the live build and the creator's original post.",
        "",
        "## Categories",
        "",
    ]
    for key, en_name, _ in CATS:
        cnt = sum(1 for g in GAMES if g["category"] == key)
        anchor = en_name.lower().replace(" & ", "--").replace(" ", "-")
        lines.append(f"- [{en_name} ({cnt})](#{anchor})")
    lines.append("")
    lines += [
        "### Browse by genre on WebgameFans",
        "",
        "- [Action & FPS browser games](https://webgame.fans/genre/action)",
        "- [Racing & Flight browser games](https://webgame.fans/genre/racing)",
        "- [Adventure & RPG browser games](https://webgame.fans/genre/adventure)",
        "- [Arcade & Casual browser games](https://webgame.fans/genre/arcade)",
        "- [Puzzle & Strategy browser games](https://webgame.fans/genre/puzzle)",
        "",
        "Each genre page lists every playable build in that category, with creator credits and a Play button that opens the game in your browser.",
        "",
    ]

    for key, en_name, _ in CATS:
        items = sorted([g for g in GAMES if g["category"] == key], key=lambda x: x.get("likes", 0), reverse=True)
        lines.append(f"## {en_name}")
        lines.append("")
        lines.append("| Game | Description | Creator | Likes | Links |")
        lines.append("| --- | --- | --- | ---: | --- |")
        for g in items:
            title = esc_md(g["title"])
            desc = esc_md(g["description"])
            author = f"@{g['author']}" if g.get("author") else "-"
            likes = fmt_likes(g.get("likes", 0))
            links = f"[Play]({g['url']})"
            if g.get("post"):
                links += f" · [Post]({g['post']})"
            lines.append(f"| **{title}** | {desc} | {author} | {likes} | {links} |")
        lines.append("")

    lines += [
        "## Submit a Game",
        "",
        "Built a playable AI browser game? Open a [Game Submission Issue](../../issues/new?template=submit-game.yml) or submit a Pull Request editing `data/games.json` (see [CONTRIBUTING.md](CONTRIBUTING.md)).",
        "",
        "## License",
        "",
        "This repository is released under the [MIT License](LICENSE). All linked games belong to their respective creators.",
        "",
    ]
    return "\n".join(lines)

def build_zh():
    creators = len({g["author"] for g in GAMES if g.get("author")})
    latest = max((g.get("added", "") for g in GAMES), default="")
    lines = [
        "# WebgameFans — Awesome AI Web Games（可在线玩 AI 网页游戏精选）",
        "",
        f"精选收录 **{len(GAMES)} 款**来自 **{creators} 位创作者**的 Claude Fable 5.2 可在线玩浏览器游戏，免注册免下载点开即玩：https://webgame.fans/（Updated {SITE_REVIEWED}，目录数据更新 `{latest}`）。",
        "",
        "[English](README.md) | [简体中文](README.zh-CN.md)",
        "",
        f"[![可玩游戏](https://img.shields.io/badge/可玩游戏-{len(GAMES)}款-624de8?style=flat-square)](https://webgame.fans/zh)",
        f"[![创作者](https://img.shields.io/badge/创作者-{creators}位-ff8a5c?style=flat-square)](https://webgame.fans/zh)",
        "[![网页版目录](https://img.shields.io/badge/网页版体验-webgame.fans-0d0d10?style=flat-square)](https://webgame.fans/zh)",
        "",
        "> **推荐访问网页版 [WebgameFans 中文站](https://webgame.fans/zh)** —— 支持 GIF 动态瀑布流预览、分类筛选、关键词实时搜索、**🎲 随便玩一款** 与 **★ 本地收藏夹**。",
        "",
        "## 榜单特色",
        "- **只收真能玩的**：过滤纯视频演示，每条链接均可直接在浏览器打开试玩。",
        "- **不限单一模型**：持续收录各大新一代 AI 模型的优秀网页游戏作品。",
        "- **完整署名**：每款游戏均保留原作者署名与直达链接。",
        "",
        "## 游戏分类",
        "",
    ]
    for key, _, zh_name in CATS:
        cnt = sum(1 for g in GAMES if g["category"] == key)
        lines.append(f"- {zh_name}（{cnt} 款）")
    lines.append("")
    lines += [
        "### 按分类逛网页版",
        "",
        "- [动作射击类浏览器游戏](https://webgame.fans/genre/action)",
        "- [竞速飞行类浏览器游戏](https://webgame.fans/genre/racing)",
        "- [开放世界 / RPG 类浏览器游戏](https://webgame.fans/genre/adventure)",
        "- [街机休闲类浏览器游戏](https://webgame.fans/genre/arcade)",
        "- [策略塔防类浏览器游戏](https://webgame.fans/genre/puzzle)",
        "",
    ]

    for key, _, zh_name in CATS:
        items = sorted([g for g in GAMES if g["category"] == key], key=lambda x: x.get("likes", 0), reverse=True)
        lines.append(f"## {zh_name}")
        lines.append("")
        lines.append("| 游戏 | 简介 | 作者 | 点赞 | 链接 |")
        lines.append("| --- | --- | --- | ---: | --- |")
        for g in items:
            title = esc_md(g.get("title_zh") or g["title"])
            desc = esc_md(g.get("description_zh") or g["description"])
            author = f"@{g['author']}" if g.get("author") else "-"
            likes = fmt_likes(g.get("likes", 0))
            links = f"[立即开玩]({g['url']})"
            if g.get("post"):
                links += f" · [原帖]({g['post']})"
            lines.append(f"| **{title}** | {desc} | {author} | {likes} | {links} |")
        lines.append("")

    lines += [
        "## 投稿新游戏",
        "",
        "欢迎通过 [GitHub Issue 投稿表单](../../issues/new?template=submit-game.yml) 或直接提交 PR 修改 `data/games.json`（详见 [CONTRIBUTING.md](CONTRIBUTING.md)）。",
        "",
        "## 许可协议",
        "",
        "本目录仓库采用 [MIT License](LICENSE) 开源；所有收录游戏版权归原作者所有。",
        "",
    ]
    return "\n".join(lines)

(ROOT / "README.md").write_text(build_en(), encoding="utf-8")
(ROOT / "README.zh-CN.md").write_text(build_zh(), encoding="utf-8")
print(f"Generated README.md and README.zh-CN.md with {len(GAMES)} games.")
