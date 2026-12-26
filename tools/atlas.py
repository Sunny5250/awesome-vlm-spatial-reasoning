"""Two data-driven, self-contained GitHub figures and their linked reading key."""

from html import escape

# (question, translation, examples) in each branch. Keys refer to data/papers.csv.
TREE = [
    (
        "Perception",
        "空间感知",
        [
            (
                "Reference objects",
                "参照物与尺度",
                [("Q-Spatial", "2409.09788"), ("SpatialReasoner", "2504.20024")],
            ),
            (
                "3D features",
                "三维特征",
                [("Spatial-MLLM", "2505.23747"), ("G²VLM", "2511.21688")],
            ),
            (
                "Spatial grounding",
                "空间指代与定位",
                [("RoboSpatial", "2411.16537"), ("RoboRefer", "2506.04308")],
            ),
        ],
    ),
    (
        "Representation",
        "空间表征",
        [
            (
                "View alignment",
                "视角对齐",
                [("3DRS", "2506.01946"), ("VLM-3R", "2505.20279")],
            ),
            (
                "Cognitive maps",
                "认知地图",
                [("MindCube", "2506.21458"), ("LASAR", "2605.16899")],
            ),
            (
                "Persistent memory",
                "长期记忆",
                [("VLM²", "2511.20644"), ("Spatial-TTT", "2603.12255")],
            ),
        ],
    ),
    (
        "Learning",
        "学习与监督",
        [
            (
                "Spatial supervision",
                "空间监督",
                [("SAT", "2412.07755"), ("SPAR", "2503.22976")],
            ),
            (
                "Verifiable rewards",
                "可验证奖励",
                [("SpaceR", "2504.01805"), ("Spatial-SSRL", "2510.27606")],
            ),
            (
                "Distillation",
                "知识蒸馏",
                [("MVRD", "2608.10864"), ("Spatial-OPSD", "2609.37055")],
            ),
        ],
    ),
    (
        "Inference",
        "推理与执行",
        [
            (
                "Active exploration",
                "主动探索",
                [("Think3D", "2601.13029"), ("S-Agent 2.0", "2610.28354")],
            ),
            (
                "Streaming geometry",
                "流式几何",
                [("Stream3D-VLM", "2606.06891"), ("Uspace", "2612.41456")],
            ),
            (
                "Token compression",
                "视觉标记压缩",
                [("SMVP", "2612.06846"), ("PlanePruner", "2612.40503")],
            ),
        ],
    ),
]

# Each event is a specific paper. The date shown comes from its catalogue record.
TRACKS = [
    (
        "Evaluation",
        "评测基准",
        [
            ("BeyondSight", "2612.38762"),
            ("ReVSI", "2604.24300"),
            ("MMSI-Video-Bench", "2512.10863"),
            ("MMSI-Bench", "2505.23764"),
            ("VSI-Bench", "2412.14171"),
        ],
    ),
    (
        "Methods",
        "方法演进",
        [
            ("Uspace", "2612.41456"),
            ("Spatial-TTT", "2603.12255"),
            ("Cambrian-S", "2511.04670"),
            ("MindCube", "2506.21458"),
            ("RoboSpatial", "2411.16537"),
        ],
    ),
    (
        "Diagnostics",
        "诊断与反例",
        [
            ("CameraShortcut", "2612.29751"),
            ("FlipSet", "2602.15892"),
            ("VSC-Repeat", "2511.16655"),
            ("Disjoint-3DQA", "2505.24257"),
            ("COMFORT", "2410.17385"),
        ],
    ),
]
PERIODS = [
    ("Active evidence", "主动取证"),
    ("Online reasoning", "在线推理"),
    ("Long-term recall", "长时回忆"),
    ("Across views", "跨视角推断"),
    ("Spatial relations", "空间关系"),
]
PALETTE = ["#006f68", "#2e55a2", "#834499", "#af4b21"]
INK = "#122d42"


class Figure:
    def __init__(self, title, height):
        self.lines = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="{height}" viewBox="0 0 1040 {height}" role="img">',
            "<title>" + escape(title) + "</title>",
            '<rect width="100%" height="100%" rx="12" fill="#f7f9fc"/>',
            '<g font-family="Arial,Helvetica,DejaVu Sans,Noto Sans CJK SC,sans-serif">',
        ]

    def text(self, x, y, msg, size=18, color=INK, weight=400):
        self.lines.append(
            f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}">{escape(msg)}</text>'
        )

    def line(self, d, color="#cdd9e5", width=2):
        self.lines.append(
            f'<path d="{d}" stroke="{color}" fill="none" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>'
        )

    def dot(self, x, y, col, radius=5):
        self.lines.append(f'<circle cx="{x}" cy="{y}" r="{radius}" fill="{col}"/>')

    def svg(self):
        return "\n".join(self.lines + ["</g>", "</svg>"])


def tree(lang):
    img = Figure(("Spatial reasoning methods", "空间推理方法")[lang], 562)
    labels = [
        ("METHOD FAMILY", "方法类别"),
        ("MECHANISM", "核心机制"),
        ("SELECTED PAPERS", "代表工作"),
    ]
    for x, label in zip((62, 320, 600), labels):
        img.text(x, 34, label[lang], 16, "#52677a", 700)
    img.line("M26 51 H1013")
    img.line("M32 118 V487", "#9fb2c5", 3)
    for i, (name, zh, branches) in enumerate(TREE):
        y = 118 + 123 * i
        col = PALETTE[i]
        img.dot(32, y, col, 8)
        img.text(58, y + 7, (name, zh)[lang], 22, col, 700)
        img.line(f"M252 {y} H280 M280 {y - 37} v74", col)
        for j, (en, cn, refs) in enumerate(branches):
            yy = y + (j - 1) * 37
            img.line(f"M280 {yy} h21", col)
            img.dot(302, yy, col, 3)
            img.text(320, yy + 7, (en, cn)[lang], 19, INK, 600)
            img.line(f"M550 {yy} H580", "#bbcbda", 2)
            img.text(600, yy + 7, "   /   ".join(n for n, _ in refs), 19, INK)
        if i < 3:
            img.line(f"M58 {y + 61} H1013", "#dbe4ee", 1)
    return img.svg()


def timeline(lang, by_id):
    img = Figure(("Spatial reasoning milestones", "空间推理里程碑")[lang], 485)
    for x, txt in zip([30, 244, 513, 770], [("Research focus", "阶段主题")] + TRACKS):
        img.text(x, 36, txt[lang], 19, INK, 700)
    img.line("M27 53 H1010")
    for i, focus in enumerate(PERIODS):
        y = 92 + 84 * i
        year = 2026 - i // 2
        half = 2 - i % 2
        img.text(
            30,
            y - 3,
            str(year)
            + (
                " H" + str(half)
                if not lang
                else (" 下半年" if half == 2 else " 上半年")
            ),
            18,
            INK,
            700,
        )
        img.text(30, y + 24, focus[lang], 17, "#475f74")
        for j, (_, __, refs) in enumerate(TRACKS):
            label, key = refs[i]
            month = by_id[key]["date"][:7]
            if not (int(month[:4]) == year and (int(month[5:]) > 6) == (half == 2)):
                raise ValueError("Check timeline date " + key)
            x = [244, 513, 770][j]
            col = PALETTE[j]
            if i < 4:
                img.line(f"M{x} {y} v84", col, 1.5)
            img.dot(x, y, col, 6)
            img.text(x + 17, y - 2, label, 19, col, 700)
            img.text(x + 17, y + 23, month, 16, "#465f74")
        if i < 4:
            img.line(f"M30 {y + 44} H213", "#dbe4ee", 1)
    return img.svg()


def render(rows, write):
    papers = {p["id"]: p for p in rows}
    for lang, suffix in enumerate(["", ".zh-CN"]):
        write(f"assets/paper-tree{suffix}.svg", tree(lang))
        write(f"assets/timeline{suffix}.svg", timeline(lang, papers))

    def item(pair):
        n, i = pair
        return f"[{n}]({papers[i]['paper']})"

    text = [
        "# Spatial reasoning atlas",
        "[Home](../README.md) · [中文](../README.zh-CN.md) · [Full chronology](all.md)",
        "## Paper tree · [中文](../assets/paper-tree.zh-CN.svg)",
        "![Branches of spatial reasoning research](../assets/paper-tree.svg)",
    ]
    for name, zh, branches in TREE:
        text.append("### " + name + " · " + zh)
        text.append(
            "\n".join(
                "- **" + en + " / " + cn + "**　" + " · ".join(map(item, refs))
                for en, cn, refs in branches
            )
        )
    text.extend(
        [
            "## Timeline · [中文](../assets/timeline.zh-CN.svg)",
            "![Timeline of papers](../assets/timeline.svg)",
            "| Period | Evaluation | Methods | Diagnostics |\n|---|---|---|---|\n"
            + "\n".join(
                "| "
                + str(2026 - i // 2)
                + " H"
                + str(2 - i % 2)
                + " | "
                + " | ".join(item(track[2][i]) for track in TRACKS)
                + " |"
                for i in range(len(PERIODS))
            ),
        ]
    )
    write("docs/atlas.md", "\n\n".join(text))
