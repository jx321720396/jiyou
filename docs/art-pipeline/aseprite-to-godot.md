# Aseprite → Godot 美术管线

## 工具

| 工具 | 路径 | 版本 |
|------|------|------|
| Aseprite | `E:/steam/steamapps/common/Aseprite/aseprite.exe` | 1.3.18.7 |
| Godot | `E:/浏览器下载/Godot_v4.7.2-stable_win64.exe/Godot_v4.7.2-stable_win64_console.exe` | 4.7.2 |

## 目录

- **源文件（不导入 Godot）**：`assets/art/aseprite/`
  - `stamp-templates/stamps128-v3/` — 通用 128 px/格 满版模板（8 种票幅：1x1 … 3x2）
  - `stamp-templates/series/` — ⚠️ 已废弃的 AI 美术模板（作者自绘美术，不要参考；仅存档，见该目录 README）
  - `archive/stamps64-v1/`、`archive/stamps64-v2/` — 64 px 历史版本，仅作参考
  - 该目录含 `.gdignore`，Godot 不会扫描或导入这里的 `.aseprite` / `_mask.png` / `_sample.png`
- **导出后供游戏使用的贴图**：`assets/art/sprites/`（通用）、`assets/art/ui/`（界面）、`assets/art/atlases/`（图集）、`assets/art/backgrounds/`
- **导出脚本**：`tools/aseprite/StampExport.lua`（已同步复制到 Aseprite 脚本目录 `%APPDATA%/Aseprite/scripts/StampExport.lua`）

## 模板约定（stamps128-v3）

- 画布：128 px × 128 px 为一格，左上角对齐，按票幅放大（1x1、2x1、1x2、3x1、1x3、2x2、3x2、2x3）
- 图层约定（保持原名与位置）：
  - `Art` — 画面主体，画满全幅
  - `Example` — 示例图，导出前隐藏
  - `FX` — 叠加发光等特效
  - `Cutout` — 蓝灰色模拟棋盘露出的区域，用于生成透明孔 / 齿孔外轮廓
  - `Corner guides` — 只标记四角，战斗中可隐藏
- `*_mask.png`：与原画同尺寸的灰度蒙版（白保留、黑透明）
- `*_sample.png`：版式示例，供验证用，不直接进游戏

详细说明见 `assets/art/aseprite/stamp-templates/stamps128-v3/说明.txt`。

## 按系列选择模板

- 通用模板 `stamps128-v3/` 仍可作画布参考；`stamp-templates/series/` 是已废弃的 AI 美术模板效果，**不要参考**（作者自绘美术）。

## 从 Aseprite 导出

1. 用 Aseprite 打开模板，另存一份正式邮票源文件（建议放同目录，命名 `stamp_<主题>_<票幅>.aseprite`）。
2. 画好后：**文件 → 脚本 → StampExport**（首次使用先在脚本列表刷新）。
   - 脚本临时隐藏 `Cutout` / `Corner guides`，按当前帧导出，并依据第一帧 `Cutout` 挖出透明孔；
   - 输出文件为源文件旁的 `<文件名>_cut_<帧号>.png`。
3. 或者走蒙版路线：隐藏 `Cutout` 和 `Corner guides`，导出矩形原画，再用同尺寸 `_mask.png` 的灰度乘原画 alpha（白保留、黑透明）。连票先拼原画，再对整体用一次外轮廓蒙版。
4. 把最终 PNG 放到 `assets/art/sprites/`（或 `assets/art/ui/`），再让 Godot 导入。

## Godot 侧约定

- 项目默认纹理过滤已设为 **Nearest**（`rendering/textures/canvas_textures/default_texture_filter=0`），像素画面不糊
- 贴图使用 Lossless 压缩、关闭 Mipmaps；不要在 `assets/art/aseprite/` 里直接引用资源
- 命名：`snake_case`，带类别前缀 —— `stamp_*`、`ui_*`、`bg_*`、`fx_*`
- 新增 / 修改贴图后，在 Godot 里执行一次导入（`--headless --path . --import` 或打开编辑器）

## 用脚本重新生成模板

三个模板生成脚本在 `tools/content-pipeline/`，输出路径已指向新目录：

```powershell
python tools/content-pipeline/stamps128.py     # 128px 模板 → assets/art/aseprite/stamp-templates/stamps128-v3/
python tools/content-pipeline/fullbleed.py     # 64px v2 归档 → assets/art/aseprite/archive/stamps64-v2/
python tools/content-pipeline/stamps.py        # 64px v1 归档 → assets/art/aseprite/archive/stamps64-v1/
# python tools/content-pipeline/series_templates.py   # 已废弃：AI 美术模板生成器，仅存档，请勿再运行
```
