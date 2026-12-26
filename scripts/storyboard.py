"""Offline storyboard. Generate mode prepares a request, never renders."""
import json
import re
import sys
from pathlib import Path

SCENES = {
    "主图": "完整展示售卖物，不添加配件",
    "场景图": "展示真实使用动作和尺度，主体不被遮挡",
    "详情图": "用实物局部说明一个已核实属性",
    "社媒图": "用场景突出用途，为后期标题和裁切留空间",
}
DEFAULTS = {
    "主图": (("1:1",), "#F5F5F5", 75, 20),
    "场景图": (("1:1", "4:5", "16:9", "9:16"), "#F3F0EA", 50, 35),
    "详情图": (("1:1", "4:5", "3:4", "16:9"), "#F5F5F5", 40, 45),
    "社媒图": (("1:1", "4:5", "9:16", "16:9"), "#F3F0EA", 40, 45),
}
CHANNELS = {
    "商品详情页": ("主图", "场景图", "详情图"),
    "通用电商": tuple(SCENES),
    "亚马逊": ("主图", "场景图", "详情图"),
    "社媒": ("社媒图", "场景图"),
}


def text(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("缺少非空文本")
    return value.strip()


def plan(data):
    product = text(data["product"])
    style = text(data["style"])
    channel = text(data["channel"])
    mode = data.get("mode", "brief")
    if mode not in ("brief", "generate"):
        raise ValueError("mode 仅支持 brief 或 generate")
    if channel not in CHANNELS:
        raise ValueError("未知渠道，可选：" + "/".join(CHANNELS))
    facts = data.get("verified_facts", [])
    shots = data["shots"]
    if not isinstance(facts, list) or not isinstance(shots, list) or not shots:
        raise ValueError("verified_facts 和 shots 必须是数组，至少一张图")
    facts = {text(f) for f in facts}
    output = []
    for i, shot in enumerate(shots, 1):
        kind = text(shot["kind"])
        if kind not in SCENES:
            raise ValueError(f"未知画面类型：{kind}（可选：{'/'.join(SCENES)}）")
        if kind not in CHANNELS[channel]:
            raise ValueError(f"{channel} 不支持{kind}")
        ratio = text(shot["ratio"])
        allowed, color, subject, space = DEFAULTS[kind]
        if ratio not in allowed:
            raise ValueError(f"{kind} 比例不支持：{ratio}，可选：{'/'.join(allowed)}")
        raw = shot.get("claim", "")
        if not isinstance(raw, str):
            raise ValueError("claim 必须是字符串")
        claim = raw.strip()
        if kind == "详情图" and not claim:
            raise ValueError("详情图必须指定一个已核实卖点")
        if claim and claim not in facts:
            raise ValueError(f"卖点未在 verified_facts 中核实：{claim}")
        main = channel == "亚马逊" and kind == "主图"
        if main:
            color, subject, space = "#FFFFFF", 85, 10
            if claim:
                raise ValueError("亚马逊主图不添加卖点文字")
        background = text(shot.get("background", color)).upper()
        if not re.fullmatch("#[0-9A-F]{6}", background):
            raise ValueError("背景色须为 #RRGGBB")
        if main and background != "#FFFFFF":
            raise ValueError("亚马逊主图必须使用纯白背景 #FFFFFF")
        safe = "上下各留10%安全区" if ratio == "9:16" else "四边各留5%安全区"
        if main:
            safe = "完整呈现轮廓，禁止文字、水印、边框及装饰"
        prompt = (f"{channel}｜{kind}｜{ratio}。商品：{product}。风格：{style}。"
                  f"{SCENES[kind]}。底色 {background}，主体约占画面面积{subject}%，"
                  f"留白至少{space}%，{safe}。")
        if claim:
            prompt += f"画面重点：{claim}。"
        prompt += "保持商品外观、颜色、数量和标识一致，不添加文字、虚构配件或未经确认的功能。"
        output.append({"index": i, "kind": kind, "prompt": prompt, "caption": claim,
                       "background": background, "subject_pct": subject, "min_space_pct": space})
    return {"mode": mode, "rendered": False, "unverified_free_text": True,
            "review_required": ["product", "style"], "shots": output}


if __name__ == "__main__":
    try:
        print(json.dumps(plan(json.loads(Path(sys.argv[1]).read_text("utf-8"))),
                         ensure_ascii=False, indent=2))
    except (ValueError, KeyError, IndexError, TypeError, AttributeError, OSError) as error:
        sys.exit(f"输入错误: {error}")
