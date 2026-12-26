#!/usr/bin/env python3
"""Render the catalogue with only the Python standard library."""

import argparse
import csv
from collections import Counter
from datetime import date
import verify as audit
import atlas
import directory
from directory import md, link, refs, venue
import json
from pathlib import Path
import re
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
CHECK = argparse.ArgumentParser()
CHECK.add_argument("--check", action="store_true", help="Fail if generated files are stale.")
check = CHECK.parse_args().check
stale = []


def read(name):
    with (ROOT / "data" / (name + ".csv")).open(encoding="utf8", newline="") as file:
        return list(csv.DictReader(file))


def write(name, text):
    path = ROOT / name
    text = text.strip() + "\n"
    if check:
        if not path.exists() or path.read_text(encoding="utf8") != text:
            stale.append(name)
    else:
        path.parent.mkdir(exist_ok=True, parents=True)
        path.write_text(text, encoding="utf8")


def url(s):
    u = urlparse(s)
    return u.scheme == "https" and u.hostname and not re.search(r"[\s<>]", s)


def require(value, msg):
    if not value:
        raise ValueError(msg)


def verify(rows):
    for field in ["id", "title", "paper"]:
        seen = set()
        for r in rows:
            v = r[field].strip().casefold()
            require(v and v not in seen, f"Duplicate or empty {field}: {v}")
            seen.add(v)
    for r in rows:
        i = r["id"]
        require(r["scope"] in {"core", "related"}, i)
        require(r["role"] in {"Method", "Benchmark", "Benchmark + Method", "Survey", "Analysis"}, i)
        require(r["authors"] and r["topics"] and r["source_queries"], i)
        require(r["date"] >= "2024-06-26" and r["date"] <= "2026-12-26", i)
        date.fromisoformat(r["date"] + ("-01" if len(r["date"]) == 7 else ""))
        if r["arxiv_v1"]:
            date.fromisoformat(r["arxiv_v1"])
            require(r["paper"] == "https://arxiv.org/abs/" + i and re.fullmatch(r"\d{4}\.\d{5}", i), i)
        require(r["family"] in directory.FAMILIES, f"{i} family")
        require(r["repo_kind"] in {"", "code", "data", "project"}, f"{i} repository type")
        require(bool(r["repository"]) == bool(r["repo_kind"]) == bool(r["repo_source"]), f"{i} repository")
        require(
            not r["repository"] or re.fullmatch(r"https://github.com/[\w.-]+/[\w.-]+", r["repository"]), i
        )
        require(r["venue_basis"] in {"", "venue", "author"}, i)
        require(bool(r["venue_index"]) == bool(r["venue_url"]) == bool(r["venue_basis"]), f"{i} venue")
        require(
            bool(r["benchmark"])
            == bool(r["size"])
            == bool(r["size_source"])
            == bool(r["task_zh"])
            == bool(r["inputs_zh"])
            == bool(r["size_zh"]),
            f"{i} scale",
        )
        for k in [
            "paper",
            "venue_url",
            "project",
            "method_project",
            "data",
            "author_links",
            "repository",
            "repo_source",
            "size_source",
        ]:
            for item in r[k].split(" | "):
                require(not item or url(item), f"{i} {k} {item}")
        for k in ["benchmark", "method"]:
            require(not r[k] or k.title() in r["role"], f"{i} {k}")
        require(not r["benchmark"] or (r["inputs"] and r["evaluation"]), i)
        require(not r["method"] or (r["mechanism"] and r["approach"]), i)
    require(all(a["date"] >= b["date"] for a, b in zip(rows, rows[1:])), "Sort rows newest first")


def paper(r):
    return link(r["title"], r["paper"])


def sections(rows, fmt, headings):
    out = []
    last = ""
    for r in rows:
        month = r["date"][:7]
        if month != last:
            out += ["", "## " + month, "", "| " + " | ".join(headings) + " |", "|" + "---|" * len(headings)]
            last = month
        out.append("| " + " | ".join(fmt(r)) + " |")
    return "\n".join(out)


def catalog(r):
    names = list(
        dict.fromkeys(
            x
            for x in (r["benchmark"], r["method"], r["keywords"])
            if x and x.lower() not in r["title"].lower()
        )
    )
    title = paper(r) + (" • " + md(" / ".join(names)) if names else "")
    links = " · ".join(filter(None, [venue(r), refs(r, full=True)]))
    return [
        r["date"],
        title,
        r["role"] + " · " + r["scope"],
        md(r["topics"].replace(" | ", " · ")),
        links or "—",
    ]


rows = read("papers")
verify(rows)
old = read("foundations")
for r in old:
    require(url(r["paper"]) and url(r["project"]) and r["date"] <= "2024-06", r["name"])
require(not {p["paper"] for p in rows} & {p["paper"] for p in old}, "Foundations overlap")
home = "[Home](../README.md) · [中文](../README.zh-CN.md) · [Venues](venues.md) · [Code](code.md) · [All papers](all.md) · [Benchmarks](benchmarks.md) · [Methods](methods.md) · [Reviews and analyses](analysis.md) · [Scope](scope.md)"
groups = {
    "all": ("All papers", rows),
    "benchmarks": ("Benchmark and evaluation papers", [r for r in rows if "Benchmark" in r["role"]]),
    "methods": ("Methods and training resources", [r for r in rows if "Method" in r["role"]]),
    "analysis": ("Analyses and surveys", [r for r in rows if r["role"] in ("Analysis", "Survey")]),
}
for name, (title, subset) in groups.items():
    c = Counter(r["scope"] for r in subset)
    years = Counter(r["date"][:4] for r in subset)
    page = [
        f"# {title}",
        home,
        f"**{len(subset):,} papers** · {c['core']} core · {c['related']} related",
        " · ".join(
            f"[{y} ({years[y]})](#{max(r['date'][:7] for r in subset if r['date'].startswith(y))})"
            for y in sorted(years, reverse=True)
        ),
        "Within each month, month-only records follow the dated entries. Topic and role tags assist discovery. Code marks inspected repositories with source files. † marks venues reported by authors.",
    ]
    if name == "benchmarks":
        page += [
            "[Browse the annotated benchmark guide with input types and data links](benchmark-guide.md)"
        ]
    if name == "methods":
        page += [
            "[Browse the annotated method guide with training and inference dependencies](method-guide.md)"
        ]
    page += [sections(subset, catalog, ["Date", "Paper", "Role · scope", "Topics", "Resources"])]
    write("docs/" + name + ".md", "\n\n".join(page))

for k in ["benchmark", "method"]:
    subset = [r for r in rows if r[k]]
    if k == "benchmark":
        title = "Benchmark guide"
        desc = "Start with the visual evidence required by the question. Data links sometimes contain annotations, examples or a collection. Source imagery may require separate access."
        heads = [
            "Date",
            "Benchmark ↗ paper",
            "Inputs",
            "Scale ↗ source",
            "What the evaluation measures",
            "Resources",
        ]

        def fmt(r):
            return [
                r["date"],
                link(r["benchmark"], r["paper"]),
                md(r["inputs"]),
                link(r["size"], r["size_source"]),
                md(r["evaluation"]),
                refs(r) or "—",
            ]
    else:
        title = "Method guide"
        desc = "Look for the stage at which geometry enters a method. A training teacher, an inference-time encoder and ground-truth poses imply different costs. Implementation links indicate visible source files, which may cover only part of the pipeline."
        heads = ["Date", "Method ↗ paper", "Mechanism", "How it works", "Resources"]

        def fmt(r):
            return [
                r["date"],
                link(r["method"], r["paper"]),
                md(r["mechanism"]),
                md(r["approach"]),
                refs(r) or "—",
            ]

    write(
        "docs/" + k + "-guide.md",
        "\n\n".join(
            [
                "# " + title,
                home,
                f"**{len(subset)} selected papers.** " + desc,
                sections(subset, fmt, heads),
            ]
        ),
    )

lines = [
    "# Foundations before 26 June 2024",
    "",
    home,
    "",
    "These historical references are outside the main counts. B indicates a benchmark, M a method, and B+M both. Dates here use month precision.",
    "",
    "| Month | Name ↗ paper | Role | Contribution | Link |",
    "|---|---|---|---|---|",
]
for r in old:
    lines.append(
        "| "
        + " | ".join(
            [
                r["date"],
                link(r["name"], r["paper"]),
                r["role"],
                md(r["note"]),
                link("Project", r["project"]),
            ]
        )
        + " |"
    )
write("docs/foundations.md", "\n".join(lines))
counts = Counter(r["scope"] for r in rows)
counts.update({k: len(v[1]) for k, v in groups.items()})
counts.update(
    {
        "both": sum("+" in r["role"] for r in rows),
        "bg": sum(bool(r["benchmark"]) for r in rows),
        "mg": sum(bool(r["method"]) for r in rows),
        "old": len(old),
    }
)
counts.update(
    {
        "code": sum(r["repo_kind"] == "code" for r in rows),
        "matched": sum(bool(r["venue_index"]) for r in rows),
        "reported": sum(r["venue_basis"] == "author" for r in rows),
        "families": len(directory.FAMILIES),
    }
)
atlas.render(rows, write)
directory.render(ROOT, rows, counts, write)
# Only embed display and search fields. This file opens directly from disk.
viewer_rows = [
    dict(
        {
            k: v
            for k, v in r.items()
            if v
            and k
            in {
                "date",
                "title",
                "authors",
                "paper",
                "arxiv_v1",
                "id",
                "topics",
                "scope",
                "role",
                "benchmark",
                "method",
                "mechanism",
                "approach",
                "evaluation",
                "inputs",
                "size",
                "size_source",
                "keywords",
                "repo_kind",
                "venue_url",
            }
        },
        family=directory.FAMILIES[r["family"]][0],
        venue=directory.venue_name(r["venue_index"]),
        reported=r["venue_basis"] == "author",
        links=directory.resources(r, full=True),
    )
    for r in rows
]
js = (
    json.dumps(viewer_rows, ensure_ascii=False, separators=(",", ":"))
    .replace("<", r"\u003c")
    .replace(">", r"\u003e")
)
write(
    "index.html", (ROOT / "tools" / "viewer.html").read_text(encoding="utf8").replace("/* RECORDS */", js)
)
if stale:
    raise SystemExit("Regenerate these files with python3 tools/build.py: " + ", ".join(stale))
audit.validate(ROOT, rows, groups)
print("Validated", len(rows), "papers and", len(old), "foundations.")
