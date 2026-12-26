# Ecommerce Product Image Skill · 电商主图与详情页

维护者：[kris](https://github.com/KrisWuli006) · [技能说明](SKILL.md) · [配套技能：亚马逊选品与竞品分析](https://github.com/KrisWuli006/amazon-product-research-skill)

**用一份商品资料规划整套图。** 给 Codex 商品参考图、销售渠道和已核实的卖点，得到主图、场景图、详情页分镜与逐张 AI 生图提示词。离线脚本输出简报；实际出图需要可用的图像工具。

Ecommerce product image planning for Amazon listings and product detail pages: shot lists, AI image prompts and nine sample images.

**先跑一个例子：** [查看输入](references/example.json) · [查看脚本](scripts/storyboard.py) · [运行测试](#测试)。在仓库根目录运行，离线可用，无需 API Key。

[![License](https://img.shields.io/github/license/KrisWuli006/ecommerce-product-image-skill?logo=github)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)](scripts/storyboard.py)
[![Agent Skill](https://img.shields.io/badge/Agent-Skill-4359E6)](SKILL.md)

## 案例 · 奶白色随行杯

**九张图讲清一只杯子。** 从白底造型到开盖、清洗和出门。点击任一张图查看原图。以下是原创 AI 视觉案例，配套脚本单独输出分镜与提示词。

### 外形与材质

| 01 · 白底主图 | 02 · 木纹特写 | 03 · 生活场景 |
| :---: | :---: | :---: |
| [![奶白色随行杯白底图](cup-01.png)](cup-01.png) | [![杯盖木纹细节](cup-02.png)](cup-02.png) | [![窗边书桌上的随行杯](cup-03.png)](cup-03.png) |

### 打开杯盖，看看结构

| 04 · 旋开杯盖 | 05 · 分开清洗 | 07 · 结构标注 |
| :---: | :---: | :---: |
| [![旋开杯盖展示杯口](cup-04.png)](cup-04.png) | [![杯身和杯盖分开展示](cup-05.png)](cup-05.png) | [![杯盖和杯身的引线标注](cup-07.png)](cup-07.png) |

### 从清洗到出门

| 08 · 清洗准备 | 06 · 帆布包 | 09 · 街头手持 |
| :---: | :---: | :---: |
| [![杯刷与毛巾旁的拆开杯子](cup-08.png)](cup-08.png) | [![随行杯与帆布包](cup-06.png)](cup-06.png) | [![晨光下手持杯子](cup-09.png)](cup-09.png) |

### 逐图复现

用 01 作为外观参考，固定奶白色直筒杯身、圆角底部和浅木纹盖圈。每次只生成一张，结合下表中的镜头指令。清洗图用 05 作为拆盖参考。

| 图 | 画面目的 | 可复用的镜头指令 |
| --- | --- | --- |
| 01 | 确定外形 | 白底正视，单杯居中，完整露出杯底，保留柔和投影。 |
| 02 | 看清盖圈 | 微距拍杯盖侧面，焦点落在木纹与奶白色的交界。 |
| 03 | 放进日常场景 | 窗边书桌，自然侧光，桌面物件虚化，杯子保持清晰。 |
| 04 | 说明开盖动作 | 手指握住盖圈，展示旋开瞬间，露出杯口。 |
| 05 | 说明可拆卸 | 轻俯视，杯身在左，杯盖在右。标题写「杯盖可拆卸」。 |
| 06 | 交代携带场景 | 在帆布包旁放置杯子，深色背景衬出浅色轮廓。 |
| 07 | 标出部件 | 盖子悬于杯口上方，两条引线分别指向杯盖和杯身。 |
| 08 | 说明清洗准备 | 参考 05，杯身和杯盖分放在毛巾上，右侧放杯刷。标题写「清洗时，先拆开」。 |
| 09 | 展示手持比例 | 晨光街道，单手握住杯身，虚化背景，左上留出标题位置。 |

**两次返工。** 05 的初稿多出金属内胆。08 的初稿又把木纹画到了杯身。重做时明确指定奶白色内壁、木纹只在杯盖，并用 05 约束 08 的构图。杯刷、毛巾和帆布包都是场景道具。上架前要按实物核对螺纹、材质和尺寸。

### 用评论决定拍什么

[研究样例](https://github.com/KrisWuli006/amazon-product-research-skill/blob/main/report.md) 中，20 条虚构评论里有 8 条提到难清洗。样例已确认「杯盖可拆卸」，因此选择 04、05、07、08 展示拆开后的结构。把「难清洗」直接填进 `claim` 会报错。

[分镜输入](cup-storyboard.json) · [脚本输出](cup-brief.json) · [研究摘要](https://github.com/KrisWuli006/amazon-product-research-skill/blob/main/summary.json)

```sh
python3 scripts/storyboard.py cup-storyboard.json
```

这份简报演示主图、详情图和场景图。脚本要求主图为 1:1，图库白底图使用竖版构图。图中文字是独立创作的案例文案，脚本默认提示词要求画面无文字。

## 离线示例 · 一只随行杯，怎么安排两张图？

样例只确认了一个卖点：**杯盖可拆卸**。第一张用 1:1 主图展示完整外形，第二张用 4:5 详情图突出杯盖与杯身的连接处。

```sh
python3 scripts/storyboard.py references/example.json
```

<details>
<summary><strong>展开查看样例输出</strong></summary>

```json
{
  "mode": "brief",
  "rendered": false,
  "unverified_free_text": true,
  "review_required": [
    "product",
    "style"
  ],
  "shots": [
    {
      "index": 1,
      "kind": "主图",
      "prompt": "商品详情页｜主图｜1:1。商品：白色随行杯。风格：浅灰背景，左侧柔光，深灰无衬线字。完整展示售卖物，不添加配件。底色 #F5F5F5，主体约占画面面积75%，留白至少20%，四边各留5%安全区。保持商品外观、颜色、数量和标识一致，不添加文字、虚构配件或未经确认的功能。",
      "caption": "",
      "background": "#F5F5F5",
      "subject_pct": 75,
      "min_space_pct": 20
    },
    {
      "index": 2,
      "kind": "详情图",
      "prompt": "商品详情页｜详情图｜4:5。商品：白色随行杯。风格：浅灰背景，左侧柔光，深灰无衬线字。用实物局部说明一个已核实属性。底色 #F5F5F5，主体约占画面面积40%，留白至少45%，四边各留5%安全区。画面重点：杯盖可拆卸。保持商品外观、颜色、数量和标识一致，不添加文字、虚构配件或未经确认的功能。",
      "caption": "杯盖可拆卸",
      "background": "#F5F5F5",
      "subject_pct": 40,
      "min_space_pct": 45
    }
  ]
}
```

</details>

[查看两张图的构图草案](preview.png)。脚本输出简报与提示词，不渲染图片。出图前仍需检查商品名和风格描述里的承诺。

## 两个技能怎么配合

先用研究技能整理评论，再核实哪些属性属于自己的商品。只有已核实的属性才可作为详情图卖点。 [查看亚马逊选品与竞品分析](https://github.com/KrisWuli006/amazon-product-research-skill)

## 安装

在 Codex 中使用，可将整个仓库克隆到同名技能目录。已安装旧版的用户请先备份旧目录，并将项目中固定的技能名更新为 `ecommerce-product-image-skill`，避免同时启用两个版本。

```sh
git clone https://github.com/KrisWuli006/ecommerce-product-image-skill.git "$HOME/.codex/skills/ecommerce-product-image-skill"
```

离线示例使用 Python 3.9+，无需 API Key。保持 `SKILL.md`、`references/` 与 `scripts/` 的相对位置不变。

## 设计规则与样例

- [SKILL.md](SKILL.md)：入口规则（交付模式、分镜、检查）
- [references/channels.md](references/channels.md)：渠道、比例、底色、主体面积与留白预设
- [references/example.json](references/example.json)：虚构输入样例
- [scripts/storyboard.py](scripts/storyboard.py)：离线生成逐张简报与提示词

## 输入和输出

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
python3 -B test_handoff.py
```

## 许可

本项目采用 [MIT License](LICENSE)。
