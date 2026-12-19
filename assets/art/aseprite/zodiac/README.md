# 集邮 · III 十二辰晷

## 打开方式

完整解压后，在浏览器打开 `prototypes/zodiac_sundial.html`。点击邮票或晷盘可单独点亮相应时辰，点击「激活外圈」可一次集齐十二张。此时 III-EX 晷针票解锁，点击晷心或「嵌入晷针」即可看到典藏大票。用「隐藏角标」切换纯画面。合璧后可切换光效。原型不写入游戏存档。

- `assets/art/aseprite/zodiac/` 存放 14 份独立分层源文件、1 倍和 2 倍预览以及生成用原始素材。
- `assets/art/sprites/zodiac/` 存放 PNG 成品。每张生肖票包含默认带四角版、纯图版 `_art`、灰白带角标版 `_gray` 和灰白纯图版 `_gray_art`。
- `design/assets/zodiac.json` 记录编号、暂定数值和贴图引用。费用 100、攻击 6、生命 8 用于模板占位。
- III-EX 对应 `stamp_zodiac_gnomon`，只印编号。整盘对应 `stamp_zodiac_sundial`，有 1280 px 彩色、灰白和 _awakened 激活光效版，以及 512 px 彩色版。

## 美术与图层

石沿由旧版约 80 px 收至约 40 px，晷心为细刻线。单票 Stone 从整盘十二个对应位置截取 128×128 原尺寸灰石，保持统一的纹理尺度。子鼠在上，按逆时针每 30° 排列。单票保持正立，晷盘的各生肖沿逆时针切向前进。石针立在圆座上，斜向左上的日影为固定光照插画，不读取系统时间。

- 生肖票的 Stone、Engraving、Art、FX 依次控制背景、刻度、动物和边缘高光。ID、Cost、Attack、HP 分别控制四角。隐藏四角可以导出纯画面。
- 在彩色版上方显示 Inactive 可切换至灰白画面。要看灰白角标，请隐藏四个彩色角标并显示 Inactive labels。灰白图层是预制快照，改画后需要同步更新。
- 合成大票独立保留各生肖层、Engraving 刻度地支层以及 Gnomon 晷心层。显示 Inactive 查看灰白整盘。隐藏 Inactive 并显示 Dusk、Aura、Zodiac light、Sun fire 四层可查看完整激活效果。
- 保留 Cutout、Corner guides 名称。Aseprite 内可用 `tools/aseprite/StampExport.lua` 按当前可见层和 Cutout 导出透明齿孔。

## 再生成与检查

在项目根目录、Windows PowerShell 中运行。需要 Python 3、Pillow、NumPy、Node.js、楷体 simkai.ttf。其他字体路径可由 ZODIAC_FONT 指向中文楷体文件。生成器会覆盖同名输出，手工改画的源文件请事先另存。

```powershell
npm install --ignore-scripts --no-audit --no-fund --prefix "$env:TEMP/stamp-zodiac-render" @napi-rs/canvas@0.1.80
$env:NODE_PATH="$env:TEMP/stamp-zodiac-render/node_modules"
python tools/content-pipeline/zodiac.py
python tests/integration/verify_zodiac.py
```

脚本读取 V3 单票模板与 source 目录中的 dial.png、rim.png 和 glyphs.png。Canvas 负责图层布局和 PNG，Python 复用项目的 Aseprite 写入器输出单帧 RGBA 源文件。验证脚本回读压缩图层和 PNG，检查角标、尺寸、齿孔、灰白状态及扇区。未在 Aseprite 原生应用中试开，未接入 Godot 战斗或存档。
