"""Offline checks for Markdown links, paper coverage and generated artifacts."""

from pathlib import Path
import re
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree as ET


def validate(root: Path, rows: list[dict], groups: dict) -> None:
    def require(test, message):
        if not test:
            raise ValueError(message)

    pages = {
        p.resolve(): p.read_text(encoding="utf8")
        for folder in (root, root / "docs")
        for p in folder.glob("*.md")
    }
    targets = {}
    for path, body in pages.items():
        anchors = re.findall(r'<a id="([-\w]+)"', body)
        require(len(set(anchors)) == len(anchors), f"Duplicate explicit anchor in {path.name}")
        # All generated links use explicit slugs or plain, unformatted headings.
        titles = re.findall(r"^#+ (.+)$", body, re.M)
        targets[path] = set(anchors) | {re.sub(r"[^\w -]", "", t.lower()).replace(" ", "-") for t in titles}
    for path, body in pages.items():
        for href in re.findall(r"\]\(([^)\n]*)\)", body):
            url = urlsplit(href)
            if url.scheme == "https" and url.netloc:
                continue
            dest = (path.parent / unquote(url.path)).resolve() if url.path else path
            require(
                not url.scheme and not url.netloc and dest.is_relative_to(root) and dest.is_file(),
                f"Bad link in {path.name} to {href}",
            )
            if url.fragment:
                require(
                    unquote(url.fragment) in targets.get(dest, set()),
                    f"Bad anchor in {path.name} to {href}",
                )
    papers = {r["paper"] for r in rows}
    for name in ["README.md", "README.zh-CN.md"]:
        body = pages[root / name].split('<a id="topics"></a>')[1].split('<a id="contribute"></a>')[0]
        topic_lines = [s for s in body.splitlines() if s.startswith("- `")]
        require(len(topic_lines) == len(rows), f"Topic count mismatch in {name}")
        covered = {re.search(r"\]\((https://[^)]+)\)", s).group(1) for s in topic_lines}
        require(covered == papers, f"Incomplete {name} topical catalogue")
    for name, (_, subset) in groups.items():
        body = pages[root / "docs" / f"{name}.md"]
        links = set(re.findall(r"\]\((https://[^)]+)\)", body))
        require(not {r["paper"] for r in subset} - links, f"Incomplete {name} list")
    keys = re.findall(r"^@\w+\{([^,]+),", (root / "data/papers.bib").read_text(encoding="utf8"), re.M)
    require(len(set(keys)) == len(keys) == len(rows), "Invalid bibliography keys")
    for svg in (root / "assets").glob("*.svg"):
        ET.parse(svg)
