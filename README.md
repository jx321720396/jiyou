# 集邮 / Stamp Album

以集邮为主题的 2D 游戏（暂定名），使用 **Godot 4.7.2 + Aseprite 1.3.18** 制作。

仓库：<https://github.com/tianjiang027-source/jiyou>

## 目录结构

```text
集邮/
├── project.godot            # Godot 4.7.2 工程入口（根目录即工程根）
├── project.yaml             # 工作室框架配置（引擎 / 命名 / 命令）
├── icon.svg
├── AGENTS.md / CLAUDE.md    # 协作说明与约定
├── src/                     # Godot 源码
│   ├── main/                # 启动场景 main.tscn + main.gd
│   ├── autoload/            # 全局单例
│   ├── scenes/              # 可复用场景
│   ├── scripts/             # 游戏系统脚本（stamp_battle.gd 等）
│   ├── ui/                  # 界面
│   └── resources/           # 自定义 Resource / .tres
├── assets/                  # Godot 资源根
│   ├── art/
│   │   ├── aseprite/        # Aseprite 源文件（.gdignore，不导入 Godot）
│   │   │   ├── stamp-templates/stamps128-v3/   # 当前 128 px 模板
│   │   │   ├── stamp-templates/series/         # ⚠️ 已废弃 AI 模板（不要参考）
│   │   │   ├── archive/stamps64-v1|v2/         # 64 px 历史模板
│   │   │   └── archive/exports/                # 各批美术源文件打包 zip
│   │   ├── sprites/         # 导出贴图（运行时）
│   │   ├── atlases/  backgrounds/  ui/
│   ├── audio/               # music / sfx / ui
│   ├── fonts/  shaders/  vfx/  data/
├── design/                  # 策划：gdd / assets / narrative / levels / balance
│   ├── gdd/features/series_v2/  # 当前系列策划（前三套平衡、全卡速查、牌组）
│   └── gdd/features/series/     # v1 系列策划原稿（归档对照）
├── docs/                    # 技术文档：architecture / adr / art-pipeline / engine-reference
├── production/              # 排期与里程碑：sprints / milestones / releases
├── prototypes/              # 隔离原型
├── references/              # 参考与归档（archives/ 存放历史 zip）
├── tests/                   # unit / integration
├── tools/                   # content-pipeline / aseprite / ci
└── addons/                  # Godot 插件
```

## 策划文档

- 当前生效的系列策划（v2）：`design/gdd/features/series_v2/` — [索引](design/gdd/features/series_v2/README.md) · [全卡速查](design/gdd/features/series_v2/ALL_CARDS.md) · [前三套平衡](design/gdd/features/series_v2/BALANCE_TOP3.md) · [邮资经济](design/gdd/features/series_v2/ECONOMY.md)
- 九套系列主题设定：`design/gdd/features/album/series-themes.md`
- v1 系列策划原稿（归档对照）：`design/gdd/features/series/`

## 快速开始

```powershell
# 1. 导入资源（首次打开或新增素材后）
& 'E:/浏览器下载/Godot_v4.7.2-stable_win64.exe/Godot_v4.7.2-stable_win64_console.exe' --headless --path . --import

# 2. 运行（编辑器或命令行）
& 'E:/浏览器下载/Godot_v4.7.2-stable_win64.exe/Godot_v4.7.2-stable_win64.exe' --path .

# 3. 打开 Aseprite 编辑邮票模板
& 'E:/steam/steamapps/common/Aseprite/aseprite.exe' 'assets/art/aseprite/stamp-templates/stamps128-v3/1x1_128x128.aseprite'
```

## 美术工作流

- 源文件（`.aseprite`）放 `assets/art/aseprite/`，导出 PNG 放 `assets/art/sprites/` 或 `assets/art/ui/`
- 模板：128 px 一格，8 种票幅（1x1 … 3x2），图层约定见 `assets/art/aseprite/stamp-templates/stamps128-v3/说明.txt`
- 导出脚本 `tools/aseprite/StampExport.lua` 已同步安装到 Aseprite 用户脚本目录（`文件 → 脚本 → StampExport`）
- 完整说明见 `docs/art-pipeline/aseprite-to-godot.md`
- 九套系列主题与策划：`design/gdd/features/album/series-themes.md`、`design/gdd/features/series_v2/`（[策划索引与模板](design/gdd/features/series_v2/README.md)）
- 美术由作者自绘；`assets/art/aseprite/stamp-templates/series/` 是已废弃的 AI 美术模板，不要参考

## 项目约定

- 编码 / 目录 / 命名约定见 `AGENTS.md`
- 引擎、版本与命令配置见 `project.yaml`
- 已安装的相关技能（全局）：Claude-Code-Game-Studios、universal-modder、awesome-gamedev-agent-skills、sprite-gen、novel-to-game
