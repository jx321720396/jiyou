# tools/aseprite

`StampExport.lua` 是邮票模板的 Aseprite 导出脚本：按当前可见层导出当前帧 PNG，自动隐藏辅助层，并用第一帧 `Cutout` 裁出透明孔。

## 安装（已自动完成）

已复制到 Aseprite 用户脚本目录：

```
%APPDATA%/Aseprite/scripts/StampExport.lua
```

在 Aseprite 中：`文件 → 脚本 → 打开脚本文件夹` 可确认，刷新脚本列表后用 `文件 → 脚本 → StampExport` 运行。脚本内容与 `assets/art/aseprite/stamp-templates/stamps128-v3/StampExport.lua` 保持一致。
