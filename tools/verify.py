"""Check catalogue integrity, links and generated views."""

from collections import Counter
from datetime import date
from html import unescape
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree as ET

from directory import md


def require(test, message):
    if not test:
        raise ValueError(message)


def inputs(rows, related, guides, start, end, topics, roles):
    combined = rows + related
    for field in ["id", "paper", "title"]:
        seen = set()
        for r in combined:
            key = r[field].strip().casefold()
            require(key and key not in seen, f"Duplicate or empty {field} {key}")
            seen.add(key)
    for group in (rows, related):
        require(
            group == sorted(group, key=lambda p: p["date"], reverse=True),
            "Out of order",
        )
    for p in combined:
        d = p["date"]
        date.fromisoformat(d + "-01" if len(d) == 7 else d)
        require(start <= d <= end and p["authors"], p["id"])
        if p["code"]:
            require(
                re.fullmatch(r"https://github.com/[\w.-]+/[\w.-]+", p["code"]),
                p["code"],
            )
        for u in [p["paper"], p["code"], p["venue_url"], *p["resources"].split(" | ")]:
            if u:
                require(
                    u.startswith("https://")
                    and urlsplit(u).netloc
                    and not re.search(r"[\s<>]", u),
                    u,
                )
    for p in rows:
        require(
            p["role"] in roles
            and p["topic"] in topics
            and (
                not p["benchmark_topic"]
                or (p["benchmark_topic"] in topics and "Benchmark" in p["role"])
            )
            and p["summary_zh"],
            p["id"],
        )
        for kind in ("benchmark", "method"):
            name = p[kind + "_name"]
            require(
                name == name.strip() and not any(c in name for c in "\r\n|"), p["id"]
            )
            require(not name or kind.capitalize() in p["role"], p["id"])
    by_id = {p["id"]: p for p in rows}
    seen = set()
    for g in guides:
        key = g["id"], g["kind"]
        require(
            key not in seen and g["kind"].capitalize() in by_id[g["id"]]["role"], key
        )
        require(
            g["name"]
            and g["description"]
            and (g["kind"] == "method" or (g["scale"] and g["source"])),
            key,
        )
        seen.add(key)


def outputs(root: Path, rows: list[dict], groups: dict) -> None:
    pages = {
        p.resolve(): p.read_text(encoding="utf8")
        for folder in (root, root / "docs")
        for p in folder.glob("*.md")
    }
    targets = {}
    for path, body in pages.items():
        anchors = re.findall(r'<a id="([-\w]+)"', body)
        require(
            len(set(anchors)) == len(anchors),
            f"Duplicate explicit anchor in {path.name}",
        )
        # All generated links use explicit slugs or plain, unformatted headings.
        titles = re.findall(r"^#+ (.+)$", body, re.M)
        targets[path] = set(anchors) | {
            re.sub(r"[^\w -]", "", t.lower()).replace(" ", "-") for t in titles
        }
    for path, body in pages.items():
        urls = re.findall(r"\]\(([^)\n]*)\)", body)
        urls.extend(re.findall(r'<(?:a|img)\b[^>]*? (?:href|src)="([^"]*)"', body))
        for href in urls:
            url = urlsplit(href)
            if url.scheme == "https" and url.netloc:
                continue
            dest = (path.parent / unquote(url.path)).resolve() if url.path else path
            require(
                not url.scheme
                and not url.netloc
                and dest.is_relative_to(root)
                and dest.is_file(),
                f"Bad link in {path.name} to {href}",
            )
            if url.fragment:
                require(
                    unquote(url.fragment) in targets.get(dest, set()),
                    f"Bad anchor in {path.name} to {href}",
                )

    def paper_links(text, pattern):
        return [unquote(unescape(u)) for u in re.findall(pattern, text, re.M)]

    for name in ["README.md", "README.zh-CN.md"]:
        body = pages[root / name]
        seen = Counter()
        sections = re.split(
            r'<a id="((?:benchmarks|methods)-20\d{2}-[a-z]+)"></a>', body
        )
        index = body.partition("<details>")[2].partition("</details>")[0]
        indexed = re.findall(r"\]\(#([-\w]+)\)", index)
        require(
            Counter(indexed) == Counter(sections[1::2]), f"Check area index in {name}"
        )
        for anchor, section in zip(sections[1::2], sections[2::2]):
            kind, year, _ = anchor.split("-", 2)
            require(
                f'<a href="#{kind}-{year}">' in section, f"Check badge for {anchor}"
            )
            for line in section.splitlines():
                if not line.startswith("| "):
                    continue
                cells = re.split(r"(?<!\\)\|", line)[1:-1]
                require(len(cells) == 4, f"Expected four columns in {name}")
                if not cells[1].strip().startswith("["):
                    continue
                paper = paper_links(cells[1], r"\]\((https://[^)]+)\)")[0]
                require(year in cells[2], f"Missing publication year for {paper}")
                seen[kind, paper, cells[0].strip()] += 1
        expected = Counter(
            (kind, unquote(r["paper"]), md(r[kind.removesuffix("s") + "_name"]))
            for kind in ("benchmarks", "methods")
            for r in groups[kind][1]
        )
        require(seen == expected, f"Incorrect paper or name in {name}")
    for name, (_, subset) in groups.items():
        if name in ("benchmarks", "methods"):
            continue
        text = pages[root / "docs" / (name + ".md")]
        links = paper_links(text, r"^(?:\| |-) *\[.*?\]\((https://[^)]+)\)")
        require(
            links == [unquote(r["paper"]) for r in subset],
            f"Check ordering or membership in {name}",
        )
    keys = re.findall(
        r"^@\w+\{([^,]+),", (root / "data/papers.bib").read_text(encoding="utf8"), re.M
    )
    require(len(set(keys)) == len(keys) == len(rows), "Invalid bibliography keys")
    for svg in (root / "assets").glob("*.svg"):
        ET.parse(svg)
