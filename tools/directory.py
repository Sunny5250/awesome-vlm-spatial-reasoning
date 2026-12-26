"""GitHub reading paths, shared resource labels, and portable bibliography."""

import html
import re
from collections import Counter, defaultdict
from urllib.parse import urlsplit

# Keys persist across languages and headline changes so links remain stable.
GROUPS = [
    (
        "Evaluation",
        "评测与诊断",
        [
            ("reviews", "Surveys", "综述"),
            ("diagnostics", "Shortcuts and reliability", "捷径与可靠性"),
            ("ability", "General spatial benchmarks", "综合空间能力评测"),
        ],
    ),
    (
        "Spatial representation",
        "空间表征",
        [
            ("grounding", "Grounding and relations", "指代定位与空间关系"),
            ("geometry", "Metric and 3D geometry", "尺度估计与三维几何"),
            ("views", "Pose and viewpoint changes", "位姿与视角变换"),
            ("maps", "Cognitive maps and world models", "认知地图与世界模型"),
            ("diagrams", "Diagrams, maps and puzzles", "图表、地图与谜题"),
        ],
    ),
    (
        "Video and embodied tasks",
        "视频与具身任务",
        [
            ("video", "Motion and temporal reasoning", "运动与时空推理"),
            ("memory", "Streaming and spatial memory", "流式视频与空间记忆"),
            ("navigation", "Navigation and driving", "导航与驾驶"),
            ("robotics", "Manipulation and interaction", "机器人操作与交互"),
        ],
    ),
    (
        "Learning and inference",
        "学习与推理",
        [
            ("learning", "Training data and supervision", "训练数据与监督"),
            ("reward", "Reinforcement learning", "强化学习与奖励"),
            ("distillation", "Distillation", "知识蒸馏"),
            ("tools", "Prompting, search and tools", "提示、搜索与工具"),
            ("compression", "Token and frame efficiency", "视觉标记与帧压缩"),
        ],
    ),
]
FAMILIES = {key: (en, cn) for _, _, items in GROUPS for key, en, cn in items}
# The selection is editorial. Order is set by the catalogue date.
METHODS = {
    "Uspace": "流式联合重建与空间推理",
    "GPD": "按问题选择几何监督信号",
    "Spatial-OPSD": "无标签的同策略自蒸馏",
    "MVRD": "蒸馏跨视角图像块对应关系",
    "Stream3D-VLM": "增量几何建模与体素压缩",
    "Spatial-TTT": "测试时更新快速权重",
    "Think3D": "交互式探索重建点云",
    "G²VLM": "几何专家与语义专家协同建模",
    "VLM²": "工作记忆与情景记忆",
    "Cambrian-S": "空间指令微调与预测记忆",
    "Spatial-SSRL": "自监督空间奖励",
    "MindCube": "先构建认知地图再推理",
    "Spatial-MLLM": "语义与几何双编码器",
    "SpatialReasoner": "显式预测三维中间向量",
    "SpaceR": "地图想象与可验证奖励",
    "SPAR": "从三维场景标注提取图像监督",
    "RoboSpatial": "区分机器人任务中的参照系",
    "LLaVA-3D": "为图像块注入三维位置编码",
}
BENCHMARKS = {
    "ProSpace-Bench": "When is there enough evidence to answer?",
    "SpatialScout": "Where are the targets after active exploration?",
    "OccludeBench": "What do shadows and reflections reveal?",
    "Dyn-3D": "What moved, the object or the camera?",
    "OVO-S-Bench": "Can a model remember a place outside its current view?",
    "ReVSI": "Do the sampled frames contain the evidence?",
    "MMSI-Video-Bench": "How does a scene change across videos?",
    "VSI-SUPER": "Can a stream support long-range recall and counting?",
    "MindCube": "Can sparse views support an imagined move?",
    "RefSpatial-Bench": "Which point satisfies several spatial constraints?",
    "MMSI-Bench": "Can different views be put into one scene?",
    "VSI-Bench": "What are the distances and routes in a walkthrough?",
    "Q-Spatial Bench": "Can reference objects give a real-world scale?",
}
ROLES = {"Benchmark": "B", "Method": "M", "Benchmark + Method": "B+M", "Analysis": "A", "Survey": "S"}


def md(s):
    return (
        html.escape(s, quote=False)
        .replace("|", r"\|")
        .replace("[", r"\[")
        .replace("]", r"\]")
        .replace("*", r"\*")
    )


def link(label, href):
    return "[" + md(label) + "](" + href.replace("(", "%28").replace(")", "%29") + ")" if href else ""


def table(head, body):
    return "\n".join(
        ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
        + ["| " + " | ".join(row) + " |" for row in body]
    )


def venue_name(key):
    key = (
        key.replace("NEURIPS", "NeurIPS")
        .replace("ACMMM", "ACM MM")
        .replace("CORL", "CoRL")
        .replace("COGSCI", "CogSci")
    )
    return re.sub(r"(Findings|SRW|AnalogyANGLE|Demo|20\d\d)", r" \1", key)


def venue(r, fallback=False):
    if not r["venue_index"]:
        return "arXiv" if fallback and r["arxiv_v1"] else ""
    name = venue_name(r["venue_index"]) + ("†" if r["venue_basis"] == "author" else "")
    return link(name, r["venue_url"]) if r["venue_url"] != r["paper"] else md(name)


def resources(r, full=False, zh=False):
    """Deduplicate author links. Reserve 'Code' for inspected repositories."""
    labels = (
        {"code": "代码", "data": "数据", "project": "项目", "other": "其他版本"}
        if zh
        else {"code": "Code", "data": "Data", "project": "Project", "other": "Other version"}
    )
    out = []
    seen = {r["paper"].casefold(), r["venue_url"].casefold()}

    def add(label, u):
        if u and u.casefold().rstrip("/") not in seen:
            seen.add(u.casefold().rstrip("/"))
            out.append((label, u))

    if r["repository"]:
        name = r["repo_kind"]
        add(
            labels[name]
            if name == "code"
            else ("GitHub" if name == "project" else labels["data"] + " · GitHub"),
            r["repository"],
        )
    for k in ["data", "project", "method_project"]:
        add(labels["data" if k == "data" else "project"], r[k])
    for u in r["author_links"].split(" | "):
        host = urlsplit(u).hostname or ""
        if host == "github.com":
            label = "GitHub"
        elif host == "huggingface.co":
            label = "Hugging Face"
        elif host == "arxiv.org":
            label = labels["other"]
        elif host.endswith("github.io") or host.endswith("gitlab.io"):
            label = labels["project"]
        else:
            label = host.removeprefix("www.")
        if host == "huggingface.co" and u.startswith("https://huggingface.co/datasets/"):
            label = labels["data"]
        if (
            full
            or not out
            or (label in (labels["project"], labels["data"]) and not any(n == label for n, _ in out))
        ):
            add(label, u)
    return out


def refs(r, full=False, zh=False):
    return " · ".join(link(name, url) for name, url in resources(r, full, zh))


def item(r, zh=False, show_venue=True):
    extra = (
        r["keywords"]
        if not r["keywords"].startswith("Also indexed") and r["keywords"] != "VLM² VLM2"
        else ""
    )
    aliases = [
        v
        for v in dict.fromkeys([r["benchmark"], r["method"], extra])
        if v and v.casefold() not in r["title"].casefold()
    ]
    name = link(r["title"], r["paper"])
    if aliases:
        names = "**" + md(" / ".join(aliases)) + "**"
        name = (
            name + " · " + names
            if ":" in r["title"] and not (r["benchmark"] or r["method"])
            else names + " · " + name
        )
    parts = [name, venue(r) if show_venue else "", refs(r, zh=zh)]
    return "- `" + r["date"][:7] + " " + ROLES[r["role"]] + "` " + " · ".join(filter(None, parts))


def stars(r):
    repo = r["repository"]
    if r["repo_kind"] != "code":
        raise ValueError("Featured code has no confirmed implementation " + r["id"])
    slug = repo.split("github.com/")[1].strip("/")
    return f"[![{slug}](https://img.shields.io/github/stars/{slug}?style=social)]({repo})"


def heading(anchor, label, level=2):
    return f'<a id="{anchor}"></a>\n\n' + ("#" * level) + " " + label


def render_venues(rows, write):
    buckets = defaultdict(list)
    for r in rows:
        if r["venue_index"]:
            buckets[r["venue_index"]].append(r)
    keys = sorted(buckets, key=lambda k: (-(int(k[-4:]) if k[-4:].isdigit() else 0), venue_name(k)))

    def slug(key):
        return "v-" + key.lower().replace(" ", "-")

    def nav(zh=False, root=False):
        prefix = "docs/venues.md" if root else ""
        years = defaultdict(list)
        for key in keys:
            label = venue_name(key)
            year = key[-4:] if key[-4:].isdigit() else ("期刊" if zh else "Journal")
            years[year].append(
                link(
                    label.removesuffix(" " + year) + " (" + str(len(buckets[key])) + ")",
                    prefix + "#" + slug(key),
                )
            )
        return "\n".join("- **" + year + "**　" + " · ".join(links) for year, links in years.items())

    n = sum(len(v) for v in buckets.values())
    a = sum(r["venue_basis"] == "author" for r in rows)
    intro = [
        heading("venues", "Papers by venue", 1),
        "[Home](../README.md) · [中文](../README.zh-CN.md) · [All dates](all.md) · [Code](code.md)",
        f"{n} matched records. {n - a} link to proceedings, a publisher or an event programme. † marks {a} venue assignments based on author reports. Dates refer to first indexed versions. The event year can differ.",
        "B = benchmark, M = method, A = analysis, S = survey. Select an event below, then the paper title or the publication link.",
        nav(),
    ]
    for key in keys:
        intro.extend(
            [
                heading(slug(key), venue_name(key)),
                "\n".join(item(r) for r in buckets[key]),
                "[↑ Venues](#venues)",
            ]
        )
    write("docs/venues.md", "\n\n".join(intro))

    def highlights(zh):
        out = [nav(zh, True)]
        for k in [
            "NEURIPS2026",
            "EMNLP2026",
            "ECCV2026",
            "ICML2026",
            "CVPR2026",
            "ICLR2026",
            "NEURIPS2025",
            "ICCV2025",
            "CVPR2025",
        ]:
            if k not in buckets:
                continue
            papers = buckets[k]
            pool = [p for p in papers if p["scope"] == "core" and p["repo_kind"] == "code"]
            picks = sorted(
                (pool if len(pool) >= 3 else [p for p in papers if p["scope"] == "core"]),
                key=lambda p: not (p["method"] or p["benchmark"]),
            )[:3]
            picks.sort(key=lambda p: p["date"], reverse=True)
            see = "全部 " + str(len(papers)) + " 篇" if zh else "All " + str(len(papers))
            out.extend(
                [
                    "### " + venue_name(k) + "　" + link(see, "docs/venues.md#" + slug(k)),
                    "\n".join(item(p, zh, False) for p in picks),
                ]
            )
        return "\n\n".join(out)

    return highlights


def render_code(rows, write):
    checked = [r for r in rows if r["repository"]]
    code = [r for r in checked if r["repo_kind"] == "code"]
    out = [
        "# Code and data repositories",
        "[Home](../README.md) · [中文](../README.zh-CN.md) · [Venues](venues.md) · [All papers](all.md)",
        f"{len(code)} paper records link to an inspected implementation or evaluation script. Multiple papers can share a repository. We checked the contents at collection time. We did not execute the code or validate reported results.",
        " · ".join(
            link(label + " (" + str(sum(r["family"] == k for r in code)) + ")", "#code-" + k)
            for k, (label, _) in FAMILIES.items()
            if any(r["family"] == k for r in code)
        )
        + " · [Other releases](#other)",
    ]
    for key, (label, cn) in FAMILIES.items():
        subset = [r for r in code if r["family"] == key]
        if subset:
            out.extend(
                [
                    heading("code-" + key, label + " · " + cn),
                    table(
                        ["Date", "Paper", "Venue", "Repository"],
                        (
                            [
                                r["date"],
                                link(r["title"], r["paper"]),
                                venue(r, True),
                                link(r["repository"].split("github.com/")[1], r["repository"]),
                            ]
                            for r in subset
                        ),
                    ),
                ]
            )
    out.extend(
        [
            heading("other", "Data and project pages"),
            "These entries had data or project information at inspection time. They do not count toward the code total.",
            table(
                ["Date", "Paper", "Type", "Repository"],
                (
                    [
                        r["date"],
                        link(r["title"], r["paper"]),
                        r["repo_kind"],
                        link(r["repository"].split("github.com/")[1], r["repository"]),
                    ]
                    for r in checked
                    if r["repo_kind"] != "code"
                ),
            ),
        ]
    )
    write("docs/code.md", "\n\n".join(out))


def topic_sections(rows, zh):
    sections = []
    nav = []
    sizes = Counter(r["family"] for r in rows)
    for en, cn, items in GROUPS:
        title = cn if zh else en
        nav.append(
            [
                f"**{title}**",
                " · ".join(link((c if zh else e) + f" ({sizes[k]})", "#topic-" + k) for k, e, c in items),
            ]
        )
        sections.append("### " + title)
        for k, e, c in items:
            family = [r for r in rows if r["family"] == k]
            sections.append(heading("topic-" + k, (c if zh else e) + f" · {len(family)}", 4))
            for scope in ["core", "related"]:
                subset = [p for p in family if p["scope"] == scope]
                if not subset:
                    continue
                bullets = "\n".join(item(p, zh) for p in subset)
                if scope == "related":
                    label = f"另有 {len(subset)} 篇相关工作" if zh else f"{len(subset)} related papers"
                    bullets = f"<details>\n<summary>{label}</summary>\n\n" + bullets + "\n\n</details>"
                sections.append(bullets)
            sections.append("[↑ " + ("分类目录" if zh else "Topic index") + "](#topics)")
    return table(["方向", "论文分类"] if zh else ["Area", "Explore by topic"], nav), "\n\n".join(sections)


def features(rows, zh):
    methods = [r for r in rows if r["method"] in METHODS]
    benchmarks = [r for r in rows if r["benchmark"] in BENCHMARKS]
    if len(methods) != len(METHODS) or len(benchmarks) != len(BENCHMARKS):
        raise ValueError("Missing or duplicated featured paper")
    mh = (
        ["方法 ↗ 论文", "首发", "发表", "核心做法", "资源", "Stars"]
        if zh
        else ["Method ↗ paper", "First seen", "Venue", "Key idea", "Links", "Stars"]
    )
    bh = (
        ["基准 ↗ 论文", "首发", "发表", "考什么", "资源", "Stars"]
        if zh
        else ["Benchmark ↗ paper", "First seen", "Venue", "Question", "Links", "Stars"]
    )
    method_table = table(
        mh,
        (
            [
                link(r["method"], r["paper"]),
                r["date"][:7],
                venue(r, True),
                md(METHODS[r["method"]] if zh else r["mechanism"]),
                refs(r, zh=zh),
                stars(r),
            ]
            for r in methods
        ),
    )
    benchmark_table = table(
        bh,
        (
            [
                link(r["benchmark"], r["paper"]),
                r["date"][:7],
                venue(r, True),
                md(r["task_zh"] if zh else BENCHMARKS[r["benchmark"]]),
                refs(r, zh=zh),
                stars(r),
            ]
            for r in benchmarks
        ),
    )
    heads = (
        ["基准 ↗ 论文", "输入", "规模 ↗ 来源", "评测目标", "资源"]
        if zh
        else ["Benchmark ↗ paper", "Inputs", "Scale ↗ source", "What it tests", "Resources"]
    )
    datasets = []
    for year in sorted({r["date"][:4] for r in rows if r["benchmark"]}, reverse=True):
        subset = [r for r in rows if r["benchmark"] and r["date"].startswith(year)]
        datasets.extend(
            [
                "### " + year + " · " + str(len(subset)),
                table(
                    heads,
                    (
                        [
                            link(r["benchmark"], r["paper"]),
                            md(r["inputs_zh"] if zh else r["inputs"]),
                            link(r["size_zh"] if zh else r["size"], r["size_source"]),
                            md(r["task_zh"] if zh else r["evaluation"]),
                            refs(r, zh=zh) or "—",
                        ]
                        for r in subset
                    ),
                ),
            ]
        )
    return method_table, benchmark_table, "\n\n".join(datasets)


def bibliography(rows):
    """Cite the indexed version. Do not silently treat arXiv dates as proceedings years."""

    def tex(v):
        return re.sub(r"[{}&%#_$]", lambda m: "\\" + m[0], v.replace("\\", r"\textbackslash "))

    entries = []
    for r in rows:
        fields = {
            "title": "{" + tex(r["title"]) + "}",
            "author": " and ".join(tex(a) for a in r["authors"].split(" | ")),
            "year": (r["arxiv_v1"] or r["date"])[:4],
        }
        if r["arxiv_v1"]:
            kind = "misc"
            fields.update(eprint=r["id"], archivePrefix="arXiv")
        elif r["source_queries"] == "Crossref":
            kind = "article"
            fields["journal"] = tex(venue_name(r["venue_index"]))
            if "/article/10." in r["paper"]:
                fields["doi"] = r["paper"].split("/article/")[-1]
        else:
            kind = "inproceedings"
            fields["booktitle"] = tex(venue_name(r["venue_index"]))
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


def render(root, rows, counts, write):
    write("data/papers.bib", bibliography(rows))
    venue_highlights = render_venues(rows, write)
    render_code(rows, write)
    for zh, name in enumerate(["README.md", "README.zh-CN.md"]):
        nav, topics = topic_sections(rows, zh)
        methods, benchmarks, sets = features(rows, zh)
        blocks = {
            "TOC": nav,
            "TOPICS": topics,
            "METHODS": methods,
            "BENCHMARKS": benchmarks,
            "SETS": sets,
            "VENUES": venue_highlights(zh),
            "LATEST": "\n".join(
                item(r, zh)
                for r in rows
                if r["id"] in {"2612.41456", "2612.40503", "2612.39846", "2612.38762", "2612.29751"}
            ),
        }
        template = (root / "tools" / ("template." + name)).read_text(encoding="utf8")
        for key, val in dict(**{k: f"{v:,}" for k, v in counts.items()}, **blocks).items():
            template = template.replace("@@" + key + "@@", val)
        if "@@" in template:
            raise ValueError("Unknown template field in " + name)
        write(name, template)
