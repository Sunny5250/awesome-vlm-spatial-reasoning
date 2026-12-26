# Contributing

Corrections to dates, resource links, aliases and scope are welcome. Please include a primary paper URL and a short explanation of the spatial task. For a benchmark, identify the input and the target judgment. For a method, state whether geometry, extra observations or outside tools are used in training or at inference.

1. Search [papers.csv](data/papers.csv) for the title, acronym, authors and arXiv ID. Update an existing row for a renamed version or proceedings release. Use one row for a joint benchmark and method.
2. Edit the UTF-8 CSV with a CSV-aware editor. Use the unversioned arXiv ID, or a stable venue-prefixed ID if no arXiv version is known. Preserve the header and sort by descending ISO date. Put records dated only to month after the days of that month. Use `manual` in `source_queries` for an individually checked submission.
3. Set `scope` to `core` or `related`. The accepted roles are `Benchmark`, `Method`, `Benchmark + Method`, `Analysis` and `Survey`. See [scope](docs/scope.md). Add maintainable author URLs. Leave unknown fields empty.
4. For the selected guides, fill in all three of `benchmark`, `inputs`, `evaluation` or all three of `method`, `mechanism`, `approach`. Please use your own wording. Put early papers in `data/foundations.csv`.
5. Run `python3 tools/build.py` and then `python3 tools/build.py --check` with Python 3.10 or newer. The generator requires only the standard library and runs offline. Edit the templates under `tools/` for README or viewer changes.
6. Include the updated CSV and generated files in your contribution. For changes to snapshot boundaries, update the validation dates, scope notes and templates together.

Please link to the original publication and author resources. Do not redistribute papers, data, gated content or credentials.
