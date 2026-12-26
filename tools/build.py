"""Generate the bilingual lists, reading guides, bibliography and offline search."""

import argparse
import csv
import json
import re
from itertools import groupby
from pathlib import Path
from urllib.parse import urlsplit

import atlas
import verify
from directory import FAMILIES, bibliography, link, md, table

ROOT = Path(__file__).resolve().parents[1]
START, END = "2024-06-26", "2026-12-26"
HOME = "[Home](../README.md) · [中文](../README.zh-CN.md) · [导读](all.md) · [Search](../index.html)"
ROLES = {
    "Benchmark": ["B"],
    "Method": ["M"],
    "Benchmark + Method": ["B", "M"],
    "Analysis": ["D"],
    "Survey": ["S"],
}
TITLE = "# Awesome VLM Spatial Reasoning [![Awesome](https://awesome.re/badge.svg)](https://github.com/sindresorhus/awesome)"
HEAD = [["Name", "Title", "Venue", "Code"], ["名称", "论文标题", "会议或期刊", "代码"]]
SECTIONS = {
    "benchmarks": ("Benchmarks", "基准"),
    "methods": ("Methods", "方法"),
}


def read(name):
    with (ROOT / "data" / (name + ".csv")).open(encoding="utf8", newline="") as f:
        return list(csv.DictReader(f))


def published(p):
    match = re.search(r" (20\d\d)$", p["venue"])
    return match[1] if match else p["date"][:4]


def venue_label(p):
    name = p["venue"] or "arXiv"
    return name if re.search(r" 20\d\d$", name) else f"{name} {published(p)}"


def row(p, kind=None):
    name = venue_label(p)
    venue = link(name, p["venue_url"]) or md(name)
    cells = [link(p["title"], p["paper"]), venue, link("GitHub", p["code"]) or "—"]
    return [md(p[kind + "_name"]), *cells] if kind else cells


def group_papers(rows):
    groups = {}
    for p in rows:
        year = published(p)
        for flag in ROLES[p["role"]]:
            if flag == "B":
                slug = "benchmarks"
                topic = p["benchmark_topic"] or p["topic"]
            elif flag == "M":
                slug = "methods"
                topic = p["topic"]
            else:
                continue
            groups.setdefault((year, slug), {}).setdefault(topic, []).append(p)
    return groups


def section_badge(year, slug, lang):
    color = "#087b72" if slug == "benchmarks" else "#5a49b5"
    width = 92 if lang else (142 if slug == "benchmarks" else 118)
    title = SECTIONS[slug][lang]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="22" viewBox="0 0 {width} 22">
  <rect width="{width}" height="22" rx="5" fill="{color}"/>
  <path d="M41 5v12" stroke="white" stroke-opacity=".45"/>
  <g font-family="Arial,'Noto Sans CJK SC',sans-serif" font-weight="600" font-size="12" fill="white">
    <text x="7" y="15">{year}</text>
    <text x="48" y="15">{title}</text>
  </g>
  <path transform="translate({width - 11} 11)" stroke="white" stroke-width="1.5" stroke-linecap="round" fill="none" d="M0 4V-4 M-3 -1L0 -4 3 -1"/>
</svg>"""


def homepage(groups, lang):
    locale = ("en", "zh")[lang]
    header = [
        "**English** · [简体中文](README.zh-CN.md)",
        "[English](README.md) · **简体中文** · [中文导读](docs/all.md)",
    ][lang]
    browse = ("Browse by research area", "按研究方向浏览")[lang]
    back = link(("↑ Back to index", "↑ 返回目录")[lang], "#index")
    numbers = {topic: f"{n:02}" for n, topic in enumerate(FAMILIES, 1)}
    nav, body, area_links = [], [], {}
    for year in sorted({y for y, _ in groups}, reverse=True):
        body.append("## " + year)
        links = []
        for slug, names in SECTIONS.items():
            selected = groups.get((year, slug))
            if not selected:
                continue
            anchor = f"{slug}-{year}"
            links.append(link(names[lang], "#" + anchor))
            icon = f'<img src="assets/{slug}.svg" width="26" height="26" align="absmiddle" alt="">'
            body.extend([f'<a id="{anchor}"></a>', f"### {icon} &nbsp;{names[lang]}"])
            badge = (
                f'<a href="#{anchor}"><img align="right" alt="{year} {names[lang]}" '
                f'src="assets/{anchor}-{locale}.svg" height="22"></a>'
            )
            for topic, labels in FAMILIES.items():
                if topic not in selected:
                    continue
                target = f"{anchor}-{topic}"
                area_links.setdefault((topic, slug), []).append(
                    link(year, "#" + target)
                )
                body.extend(
                    [
                        f'<a id="{target}"></a>',
                        f"#### {badge}`{numbers[topic]}` &nbsp;{labels[lang]}",
                        table(
                            HEAD[lang],
                            [row(p, slug.removesuffix("s")) for p in selected[topic]],
                        ),
                    ]
                )
            body.append(back)
        nav.append(f"**[{year}](#{year})**　" + "　·　".join(links))

    columns = [
        ("Research Area", "研究方向")[lang],
        *(s[lang] for s in SECTIONS.values()),
    ]
    areas = []
    for topic, labels in FAMILIES.items():
        cells = [" · ".join(area_links.get((topic, slug), [])) for slug in SECTIONS]
        if any(cells):
            areas.append(
                [f"`{numbers[topic]}` {labels[lang]}", *(c or "—" for c in cells)]
            )

    footer = [
        ("Reading notes", "中文导读", "docs/all.md"),
        ("Surveys & analyses", "综述与分析", "docs/analysis.md"),
        ("Atlas", "研究脉络", "docs/atlas.md"),
        ("Offline search", "离线检索", "index.html"),
        ("Related work", "相邻研究", "docs/related.md"),
        ("Scope", "收录范围", "docs/scope.md"),
        ("CSV", "CSV", "data/papers.csv"),
        ("BibTeX", "BibTeX", "data/papers.bib"),
        ("Contribute", "补充论文", "CONTRIBUTING.md"),
    ]
    return "\n\n".join(
        [
            TITLE,
            '<a id="index"></a>',
            header,
            "<br>\n".join(nav),
            f"<details>\n<summary><strong>{browse}</strong></summary>",
            table(columns, areas),
            "</details>",
            *body,
            " · ".join(link(i[lang], i[2]) for i in footer),
        ]
    )


def resources(p):
    return [u for u in [p["code"], *p["resources"].split(" | ")] if u]


def refs(p):
    links = []
    for url in resources(p):
        host = urlsplit(url).hostname or ""
        if url == p["code"]:
            label = "GitHub"
        elif (
            "/datasets/" in url
            or "/annotations/" in url
            or url.endswith((".json", ".jsonl"))
        ):
            label = "Data"
        elif host == "arxiv.org":
            label = "Version"
        elif host == "huggingface.co":
            label = "Hugging Face"
        else:
            label = "Project"
        links.append(link(label, url))
    return " · ".join(links)


def guide(rows, entries, kind):
    bench = kind == "benchmark"
    names = {e["id"]: e for e in entries if e["kind"] == kind}
    selected = [p for p in rows if p["id"] in names]
    title = "Benchmark guide" if bench else "Method guide"
    out = ["# " + title, HOME]
    for year, papers in groupby(selected, key=lambda p: p["date"][:4]):
        data = []
        for p in papers:
            entry = names[p["id"]]
            cells = [link(entry["name"], p["paper"]), md(entry["description"])]
            if bench:
                cells.append(link(entry["scale"], entry["source"]))
            data.append([*cells, refs(p) or "—"])
        heads = (
            ["Benchmark", "Task", "Scale", "Links"]
            if bench
            else ["Method", "Approach", "Links"]
        )
        out.extend(["## " + year, table(heads, data)])
    return "\n\n".join(out)


def list_page(name, title, records):
    out = ["# " + title, HOME]
    if name == "all":
        out.append(
            "[基准选读](benchmark-guide.md) · [方法选读](method-guide.md) · [综述与分析](analysis.md) · [代码](code.md) · [按会议查找](venues.md) · [早期工作](foundations.md) · [相邻研究](related.md)"
        )
    groups = [(y, list(g)) for y, g in groupby(records, key=lambda p: p["date"][:4])]
    out.append(" · ".join(link(y, "#" + y) for y, _ in groups))
    for year, group in groups:
        out.append("## " + year)
        if name == "related":
            out.append(table(HEAD[0][1:], [row(p) for p in group]))
            continue
        for month, papers in groupby(group, key=lambda p: p["date"][:7]):
            out.append("### " + month)
            items = []
            for p in papers:
                more = refs(p)
                s = link(p["title"], p["paper"]) + (" · " + more if more else "")
                items.append("- " + s + "<br>\n  " + md(p["summary_zh"]))
            out.append("\n".join(items))
    return "\n\n".join(out)


def venues(rows):
    out = ["# Venues", HOME]
    years = sorted({published(p) for p in rows if p["venue"]}, reverse=True)
    for y in years:
        out.append("## " + y)
        for name in sorted(
            {p["venue"] for p in rows if p["venue"] and published(p) == y},
            key=str.casefold,
        ):
            out.append("### " + re.sub(r" 20\d\d$", "", name))
            out.append(
                "\n".join(
                    "- " + link(p["title"], p["venue_url"] or p["paper"])
                    for p in rows
                    if p["venue"] == name
                )
            )
    return "\n\n".join(out)


def viewer(rows, related):
    papers = []
    for p in [*rows, *related]:
        papers.append(
            dict(
                title=p["title"],
                paper=p["paper"],
                date=p["date"],
                authors=p["authors"].split(" | "),
                name=" ".join(
                    dict.fromkeys(
                        filter(None, [p.get("benchmark_name"), p.get("method_name")])
                    )
                ),
                topic=p.get("topic", "related"),
                benchmarkTopic=p.get("benchmark_topic", ""),
                roles=ROLES.get(p.get("role"), []),
                summary=p.get("summary_zh", ""),
                code=p["code"],
                resources=resources(p),
                venue=venue_label(p),
                other_version=p["venue_url"],
            )
        )
    payload = dict(topics={key: zh for key, (_, zh) in FAMILIES.items()}, papers=papers)
    data = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).replace(
        "<", "\\u003c"
    )
    return (
        (ROOT / "tools/viewer.html")
        .read_text(encoding="utf8")
        .replace("@@START@@", START)
        .replace("@@END@@", END)
        .replace("@@PAYLOAD@@", data)
    )


def build(check):
    def write(name, body):
        path = ROOT / name
        text = body.rstrip() + "\n"
        if check:
            if not path.exists() or path.read_text(encoding="utf8") != text:
                raise ValueError("Rebuild " + name)
        else:
            path.write_text(text, encoding="utf8")

    rows, related, guides = read("papers"), read("related"), read("guides")
    verify.inputs(rows, related, guides, START, END, FAMILIES, ROLES)
    groups = group_papers(rows)
    lists = {
        "all": ("VLM 空间推理", rows),
        "benchmarks": ("评测基准", [r for r in rows if "Benchmark" in r["role"]]),
        "methods": ("推理方法", [r for r in rows if "Method" in r["role"]]),
        "analysis": (
            "综述与分析",
            [r for r in rows if r["role"] in ("Survey", "Analysis")],
        ),
        "code": ("代码", [r for r in rows if r["code"]]),
        "related": ("Related work · 相邻研究", related),
    }
    for i, locale in enumerate(("en", "zh")):
        for year, slug in groups:
            write(f"assets/{slug}-{year}-{locale}.svg", section_badge(year, slug, i))
        write("README.zh-CN.md" if i else "README.md", homepage(groups, i))
    for name, (title, subset) in lists.items():
        if name not in ("benchmarks", "methods"):
            write(f"docs/{name}.md", list_page(name, title, subset))
    write("docs/venues.md", venues(rows))
    for kind in ["benchmark", "method"]:
        write(f"docs/{kind}-guide.md", guide(rows, guides, kind))
    foundations = read("foundations")
    write(
        "docs/foundations.md",
        "\n\n".join(
            [
                "# Foundations before 26 June 2024",
                HOME,
                table(
                    ["Paper", "Contribution", "Resources"],
                    [
                        [
                            link(r["name"], r["paper"]),
                            md(r["note"]),
                            link("Project", r["project"]) or "—",
                        ]
                        for r in foundations
                    ],
                ),
            ]
        ),
    )
    write("data/papers.bib", bibliography(rows))
    write("index.html", viewer(rows, related))
    atlas.render(rows, write)
    verify.outputs(ROOT, rows, lists)
    print(", ".join(f"{key} {len(v)}" for key, (_, v) in lists.items()))


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument(
        "--check", action="store_true", help="Fail if any generated file is stale"
    )
    build(cli.parse_args().check)
