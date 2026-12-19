# AGENTS.md — 集邮（Stamp Album）

For any game-development task, load the `router` skill first and follow the skill it points to.

## 项目概览

- 游戏：**集邮 / Stamp Album**（暂定名），集邮题材的 2D 游戏
- 引擎：**Godot 4.7.2**（GDScript，GL Compatibility 渲染器）
- 美术：**Aseprite 1.3.18**（像素画；模板以 128 px 为一格）
- 仓库根目录 = Godot 工程根目录（`project.godot` 在根目录），资源一律用 `res://` 引用

## 目录约定

| 路径 | 用途 |
|------|------|
| `src/` | 全部游戏代码：`main/` 入口、`scenes/` 可复用场景、`scripts/` 系统脚本、`autoload/` 自动加载单例、`ui/` 界面、`resources/` 自定义 Resource 与 `.tres` |
| `assets/` | Godot 资源根：`art/` 贴图与美术、`audio/` 音频、`fonts/` 字体、`shaders/`、`vfx/`、`data/` 数据表 |
| `assets/art/aseprite/` | **Aseprite 源文件**（`.aseprite` + 模板 + 历史归档；打包 zip 在 `archive/exports/`）。目录内有 `.gdignore`，Godot 不会导入 |
| `assets/art/sprites/` | 从 Aseprite 导出的 PNG（运行时贴图）；界面贴图放 `assets/art/ui/` |
| `design/` | 策划文档：`gdd/` 概念与系统设计、`assets/` 资产清单、`narrative/`、`levels/`、`balance/` |
| `docs/` | 技术文档：`architecture/`、`adr/`、`art-pipeline/`、`engine-reference/godot/`（Godot 4.7 API 参考） |
| `production/` | 制作管理：`sprints/`、`milestones/`、`releases/` |
| `prototypes/` | 隔离的快速原型，不进 `src/` |
| `references/` | 参考图、素材归档（`archives/`） |
| `tests/` | `unit/`、`integration/`（Godot 测试，后续可接 GUT / gdUnit4） |
| `tools/` | `content-pipeline/` 模板生成脚本、`aseprite/` 导出脚本（Lua）、`ci/` |
| `addons/` | 第三方 Godot 插件 |

## 常用命令

- Godot 控制台：`E:/浏览器下载/Godot_v4.7.2-stable_win64.exe/Godot_v4.7.2-stable_win64_console.exe`
- 导入资源：`<Godot> --headless --path . --import`
- 冒烟运行：`<Godot> --headless --path . --quit-after 5`
- Aseprite：`E:/steam/steamapps/common/Aseprite/aseprite.exe`
- 重新生成 128px 模板：`python tools/content-pipeline/stamps128.py`

## 编码约定

- GDScript 4：类名 `PascalCase`，变量/函数 `snake_case`，常量 `SCREAMING_SNAKE`，信号用过去式（`stamp_added`）
- 文件与场景 `snake_case`（如 `stamp_card.tscn`）
- 缩进：GDScript / 场景文件用 Tab，文档与 YAML 用 2 空格
- 美术资源 `snake_case`，按前缀分组：`stamp_*`、`ui_*`、`bg_*`、`sfx_*`
- 不改 `.godot/` 与自动生成的 `.import`；不手改 `.aseprite` 二进制，改源文件后用 Aseprite 导出

## 工作流提示

- 美术管线见 `docs/art-pipeline/aseprite-to-godot.md`
- 九套系列的主题、具体效果、数值、联动机制、每局规则与关卡设计见 `design/gdd/features/series_v2/`（当前生效稿：索引 `README.md`、模板 `_template.md`、全卡速查 `ALL_CARDS.md`、经济 `ECONOMY.md`、前三套平衡 `BALANCE_TOP3.md`、牌组 `decks/`）；`design/gdd/features/series/` 是 v1 原稿归档；登记表在 `design/assets/series.json`；主题设定见 `design/gdd/features/album/series-themes.md`
- 美术由作者自绘；`assets/art/aseprite/stamp-templates/series/` 是已废弃的 AI 美术模板，不要参考
- 引擎版本与参考文档见 `docs/engine-reference/godot/`（引擎 4.7.2，模型知识可能滞后）
- 项目配置（引擎、命名、命令）见 `project.yaml`
- 需要策划/设计文稿时先建骨架，未知内容标 `[待填]`
