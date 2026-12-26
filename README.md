# commerce-visual-studio · 电商商品视觉设计

维护者：[kris](https://github.com/KrisWuli006) · [技能说明](SKILL.md) · [上游与改动](SOURCES.md) · [配套技能：亚马逊选品与竞品洞察](https://github.com/KrisWuli006/amazon-market-insights)

**从商品资料和渠道要求出发，为主图、场景图、详情页和社媒图写分镜与提示词。**

**先跑一个例子：** [查看输入](references/example.json) · [查看脚本](scripts/storyboard.py) · [运行测试](#测试)。在仓库根目录运行，离线可用，无需 API Key。

[![License](https://img.shields.io/github/license/KrisWuli006/commerce-visual-studio?logo=github)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)](scripts/storyboard.py)
[![Agent Skill](https://img.shields.io/badge/Agent-Skill-4359E6)](SKILL.md)

## 案例 · 奶白色随行杯

同一只杯子，六个画面。用白底图定下外形，放大杯盖的木纹，再把它放到窗边的书桌上。详情页围绕「杯盖可拆卸」展开，最后用出门场景收尾。

### 主图（Hero Images）

| 01 · 白底主图 | 02 · 木纹特写 | 03 · 生活场景 |
| :---: | :---: | :---: |
| [![奶白色随行杯白底图](cup-01.png)](cup-01.png) | [![杯盖木纹细节](cup-02.png)](cup-02.png) | [![窗边书桌上的随行杯](cup-03.png)](cup-03.png) |

### 详情页（PDP）

| 04 · 旋开杯盖 | 05 · 分开清洗 | 06 · 出门场景 |
| :---: | :---: | :---: |
| [![旋开杯盖展示杯口](cup-04.png)](cup-04.png) | [![杯身和杯盖分开展示](cup-05.png)](cup-05.png) | [![随行杯与帆布包](cup-06.png)](cup-06.png) |

点击图片查看大图。六张图为本项目原创 AI 视觉案例，不是实拍或离线脚本直接生成的图片。白底图用于展示造型，不是亚马逊上架规格示例。

<details>
<summary><strong>查看这组图的设计思路</strong></summary>

- **固定商品**：奶白色直筒杯身、浅木纹盖圈、圆角杯底。以第一张图作为其余画面的参考。
- **改变镜头**：从正面全景切到微距，再切换到窗边自然光。细节图用手部动作说明开盖方式。
- **控制文案**：只围绕可拆卸杯盖展开，不增加保温、防漏等未核实承诺。最后一张用深色背景和帆布包交代使用场景。

</details>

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

先用研究技能整理评论，再核实哪些属性属于自己的商品。只有已核实的属性才可作为详情图卖点。 [查看亚马逊选品与竞品洞察](https://github.com/KrisWuli006/amazon-market-insights)

## 安装

把本目录复制到宿主的技能目录（例如 `~/.codex/skills/commerce-visual-studio`）并在项目索引中登记。目录自带 SKILL.md、references/ 与 scripts/，无需安装服务或联网。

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
```

## 许可

本项目采用 [MIT License](LICENSE)。参考 [liangdabiao/ecom-details-image](https://github.com/liangdabiao/ecom-details-image) 的工作流，具体版本与实现差异见 [SOURCES.md](SOURCES.md)。
