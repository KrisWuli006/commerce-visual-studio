# commerce-visual-studio

电商商品视觉设计技能：为商品主图、场景图、详情页和社媒推广图编写视觉简报与生图提示词。依据商品资料和渠道要求设计整套画面，明确要求出图时才生成图片。只做选品或竞品研究时使用 amazon-market-insights。

## 安装

把本目录复制到宿主的技能目录（例如 `~/.codex/skills/commerce-visual-studio`）并在项目索引中登记。目录自带 SKILL.md、references/ 与 scripts/，无需安装服务或联网。

## 文件

- `SKILL.md`：入口规则（交付模式、分镜、检查）
- `references/channels.md`：渠道、比例、底色、主体面积与留白预设
- `references/example.json`：虚构输入样例
- `scripts/storyboard.py`：离线生成逐张简报与提示词

## 离线工具

```sh
python3 scripts/storyboard.py references/example.json
```

输入字段：`product`、`style`、`channel`（商品详情页/通用电商/亚马逊/社媒）、`mode`（默认 `brief`；`generate` 只准备出图请求，`rendered` 恒为 `false`）、`verified_facts`、`shots`（`kind`/`ratio`/`claim`，可带 `background`）。

校验与边界：

- 渠道与画面类型必须匹配，比例须在对应画面允许范围内。
- 详情图必须带一个 `claim`；`claim` 去首尾空白后与 `verified_facts` 精确匹配。
- 亚马逊主图必须纯白背景 `#FFFFFF`，且不添加卖点文字；其他画面允许 `#RRGGBB` 背景色。
- 商品名与风格里的承诺不会被拦截，只以 `unverified_free_text` 与 `review_required`（`product`、`style`）标记，出图前须人工复核。
- `research_hypotheses` 仅供人工构思，不进入提示词。

## 测试

```sh
python3 -B test_storyboard.py
```

## 许可

MIT，见 LICENSE。上游来源与固定版本见 [SOURCES.md](SOURCES.md) 与 references/sources.md。
