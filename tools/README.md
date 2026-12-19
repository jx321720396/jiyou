# tools/

| 目录 | 内容 |
|------|------|
| `content-pipeline/` | 邮票模板程序化生成脚本（`stamps128.py` 为当前版本；另两个生成 64 px 历史归档） |
| `aseprite/` | Aseprite Lua 导出脚本 `StampExport.lua`（同时已安装到 Aseprite 脚本目录） |
| `ci/` | 持续集成脚本（待补充） |

脚本输出路径：
- `stamps128.py` → `assets/art/aseprite/stamp-templates/stamps128-v3/`
- `fullbleed.py` → `assets/art/aseprite/archive/stamps64-v2/`
- `stamps.py` → `assets/art/aseprite/archive/stamps64-v1/`
