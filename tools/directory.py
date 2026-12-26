"""Shared rendering helpers for the reading lists and bibliography."""

import html
import re


# Order within a benchmark or method section.
FAMILIES = {
    "ability": ("General Spatial Reasoning", "综合空间推理"),
    "grounding": ("Spatial Relations & Grounding", "空间关系与指代定位"),
    "geometry": ("Metric Reasoning & 3D Geometry", "尺度估计与三维几何"),
    "views": ("Perspective Taking & Multi-View Reasoning", "视角转换与多视图推理"),
    "maps": ("Cognitive Maps & Scene Layouts", "认知地图与场景布局"),
    "memory": ("Spatial Memory & Streaming Video", "空间记忆与流式视频"),
    "video": ("Motion & Spatiotemporal Reasoning", "运动与时空推理"),
    "navigation": ("Navigation & Driving", "导航与驾驶"),
    "robotics": ("Manipulation & Physical Interaction", "物体操作与物理交互"),
    "diagrams": ("Diagrams, Puzzles & Mental Rotation", "图形、谜题与心理旋转"),
    "cartography": ("Maps & Geospatial Reasoning", "地图与地理空间推理"),
    "diagnostics": ("Bias & Robustness", "偏差与鲁棒性"),
    "tools": ("Prompting, Programs & Tool Use", "提示、程序与工具调用"),
    "learning": ("Training Data & Supervision", "训练数据与监督学习"),
    "reward": (
        "Reinforcement Learning & Preference Optimization",
        "强化学习与偏好优化",
    ),
    "distillation": ("Knowledge Distillation", "知识蒸馏"),
    "compression": ("Frame Selection & Token Compression", "选帧与视觉标记压缩"),
    "reviews": ("Surveys", "综述"),
}

SHORT = {
    "ability": ("General", "综合"),
    "grounding": ("Relations", "关系"),
    "geometry": ("3D Geometry", "三维几何"),
    "views": ("Multi-View", "多视图"),
    "maps": ("Layouts", "场景布局"),
    "memory": ("Memory", "空间记忆"),
    "video": ("Motion", "运动"),
    "navigation": ("Navigation", "导航"),
    "robotics": ("Manipulation", "操作"),
    "diagrams": ("Diagrams", "图形"),
    "cartography": ("Geospatial", "地理空间"),
    "diagnostics": ("Robustness", "鲁棒性"),
    "tools": ("Tools", "工具"),
    "learning": ("Supervision", "监督学习"),
    "reward": ("RL", "强化学习"),
    "distillation": ("Distillation", "蒸馏"),
    "compression": ("Compression", "压缩"),
}


def md(s):
    return (
        html.escape(s, quote=False)
        .replace("|", r"\|")
        .replace("[", r"\[")
        .replace("]", r"\]")
        .replace("*", r"\*")
    )


def link(label, href):
    return (
        "[" + md(label) + "](" + href.replace("(", "%28").replace(")", "%29") + ")"
        if href
        else ""
    )


def table(head, body):
    return "\n".join(
        ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
        + ["| " + " | ".join(row) + " |" for row in body]
    )


def bibliography(rows):
    """Cite the indexed version. Do not silently treat arXiv dates as proceedings years."""

    def tex(v):
        return re.sub(
            r"[{}&%#_$]", lambda m: "\\" + m[0], v.replace("\\", r"\textbackslash ")
        )

    entries = []
    for r in rows:
        fields = {
            "title": "{" + tex(r["title"]) + "}",
            "author": " and ".join(tex(a) for a in r["authors"].split(" | ")),
            "year": r["date"][:4],
        }
        if r["paper"].startswith("https://arxiv.org/abs/"):
            kind = "misc"
            fields.update(eprint=r["id"], archivePrefix="arXiv")
        elif "/article/10." in r["paper"]:
            kind = "article"
            fields["journal"] = tex(r["venue"])
            fields["doi"] = r["paper"].split("/article/")[-1]
        else:
            kind = "inproceedings"
            fields["booktitle"] = tex(r["venue"])
        fields["url"] = r["paper"]
        key = "vlm" + re.sub("[^A-Za-z0-9-]", "", r["id"])
        entries.append(
            "@"
            + kind
            + "{"
            + key
            + ",\n"
            + ",\n".join("  " + k + " = {" + v + "}" for k, v in fields.items())
            + "\n}"
        )
    return "\n\n".join(entries)
