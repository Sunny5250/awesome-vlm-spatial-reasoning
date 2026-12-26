# Contributing

Open an issue with the paper URL, the spatial task and any links to code or data. For a correction, include the source that supports it.

For a pull request, add the paper to [papers.csv](data/papers.csv) or [related.csv](data/related.csv) in reverse release order. Check [scope](docs/scope.md) and reuse the existing entry for another version of the same work. Use the code column for repositories with source files and the resources column for project pages and data.

Regenerate and check the lists with Python 3.10 or later.

```sh
python3 tools/build.py
python3 tools/build.py --check
```
