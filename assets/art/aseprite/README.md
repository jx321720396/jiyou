# Aseprite 源文件目录

- `stamp-templates/stamps128-v3/` — 当前使用的邮票满版模板（128 px/格，8 种票幅）
- `archive/stamps64-v1/`、`archive/stamps64-v2/` — 64 px 历史模板归档

本目录含 `.gdignore`，Godot 不会导入这里的源文件与预览图。
导出的成品 PNG 请放到 `assets/art/sprites/` 或 `assets/art/ui/`。
完整流程见 `docs/art-pipeline/aseprite-to-godot.md`。
