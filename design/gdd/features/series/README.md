# 07　系列策划索引 · 填写规范

> **归档说明**：本目录是 v1 系列策划原稿，保留用于对照；当前生效的策划案见 [v2 修订副本](../series_v2/README.md)。

这里放**策划层面**的系列设计：每套系列、每张邮票的具体效果、数值、联动机制、每局游戏规则与关卡设计。统一格式见 [系列策划模板](_template.md)；题材与配色见 [系列主题设计](../album/series-themes.md)；机器可读登记表见 `design/assets/series.json`。

> 美术由作者本人绘制。`assets/art/aseprite/stamp-templates/series/` 下 AI 生成的美术模板已作废，**不要参考**。

## 九套系列策划案

| 编号 | 系列 | 文档 | 状态 | 张数 | 一句话玩法 |
|---|---|---|---|---|---|
| I | 星空 Stellar | [stellar.md](stellar.md) | designed（12 张有草案） | 12 | 后期高费大票：占格、日轨、引力、连票 |
| II | 基础卡牌 Basic | [basic.md](basic.md) | implemented | 3 | 相邻 / 直线 / 阻挡的基础规则 |
| III | 国际象棋 Chess | [chess.md](chess.md) | implemented（王待定） | 6 | 棋形攻击范围、调位与兵升变 |
| IV | 宝石 Gems | [gems.md](gems.md) | designed | 12 | 切面防守 + 受光折射 |
| V | 风景名胜 Landmarks | [landmarks.md](landmarks.md) | designed | 12 | 景点、登临与邮路 |
| VI | 神话传说 Myths | [myths.md](myths.md) | designed | 12 | 传说高费、降临/神力、跨套连票 |
| VII | 二十四节气 Solar Terms | [solar_terms.md](solar_terms.md) | designed | 24 | 时令四季轮转 |
| VIII | 十二生肖 Zodiac | [zodiac.md](zodiac.md) | designed | 12 | 值令轮值与三合/六合组合 |
| IX | 十二星座 Constellations | [constellations.md](constellations.md) | designed | 12 | 星位连线与星群 |

**状态口径**：`implemented` = 已进入 `src/scripts/stamp_battle.gd` 的原型；`designed` = 纸面设计完成、尚未接入代码；`idea` = 方向储备。

## 通用基准（写新牌前先看）

### 对局基准（全部来自 [战斗规则](../battle/design.md)）

- 棋盘 4 列 × 8 行（A–D，1–8），双方各 4×4；本体隐藏，生命各 20。
- 邮资：第 1–4 回合 30 / 40 / 50 / 60，此后每回合 60，不结转（星空章另按「后期费用」每回合 +10 至 100）。
- 抽牌：首回合 4 张，之后每回合 2 张；未出手牌保留，牌库不洗回。
- 每回合全队 1 次调位；兵另有独立推进 / 换位；守备回复 1，不超过上限。
- 玩家 4×4 半场：兵只能部署在第 1、2 行，其余第 1–4 行。

### 数值锚点（已实装 8 张）

| 牌 | 邮资 | 攻/血 | 范围 | 定位 |
|---|---|---|---|---|
| 兵 | 10 | 1/2 | 正前方 1 格 | 最便宜；换位、推进、升变 |
| 剑 | 20 | 4/5 | 相邻 | 基础近战基准 |
| 盾 | 20 | 1/9 | 相邻 | 高生命占格，无减伤 |
| 弓 | 30 | 2/3 | 直线 1–3 | 可越友军、不可穿敌军 |
| 相 | 30 | 3/4 | 斜线 1–4 | 斜线控场 |
| 车 | 40 | 3/6 | 横竖 1–4 | 直线重装 |
| 马 | 30 | 4/4 | 相邻 / 日字 +2 | 日字被拦截则只打第一目标 |
| 后 | 60 | 4/6 | 横竖斜 1–4 | 全能棋形 |

**白板近似**：`邮资 ≈ 2 ×（攻 + 血）` 只是下限手感；带关键词的牌按效果强度扣 1–2 点身材或 +10 邮资。多格大票按「每多占 1 格，总身材 +30%~40%，但只有一份行动」定价。

### 写法约定

- **编号**：`<罗马数字>-<两位序号>`（如 `IV-03`、`VII-24`）。
- **票幅**：`1×1` 写 `1×1`，宽×高；攻击范围写「相邻 / 直线 1–N / 斜线 1–N / 日字 / 特殊」。
- **效果文本**：一句触发条件 + 一句结果；一回合一次写「每回合首次」，整局一次写「每局首次」。
- **不确定**：未定数值或规则写 `[待填]`；纸面提案写 `[ASSUMPTION]`。

## 关联文件

- 系列主题：`design/gdd/features/album/series-themes.md`
- 战斗规则：`design/gdd/features/battle/design.md` ｜ 关卡与进度：`design/gdd/features/campaign/design.md`
- 收藏与天体：`design/gdd/features/album/design.md` ｜ 表现：`design/gdd/features/presentation/design.md`
- 系列登记表：`design/assets/series.json` ｜ 已实装卡表：`design/assets/{stellar,basic,chess}.json`
