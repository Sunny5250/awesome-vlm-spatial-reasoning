# Contributing a paper or a correction

For a single addition, open an issue with the original paper URL, first public date, main spatial task and evidence for the code, data or venue. Corrections can point to an existing catalogue ID. Please flag changes of title and shared repositories.

## Editing the catalogue

1. Search [papers.csv](data/papers.csv) by title, acronym, authors and arXiv ID. Keep a single row for versions of the same study and for joint benchmark and method papers. Place older background work in [foundations.csv](data/foundations.csv).
2. Use a CSV-aware editor. Keep the UTF-8 header. Use an unversioned arXiv ID or a stable venue-prefixed key. Sort by descending ISO date. Records dated only to month follow the dated entries for that month. Use `manual` in `source_queries` for a new individual submission.
3. Pick one main `family` from the table below. Add other useful search terms to `topics` and `keywords`. Choose `core` or `related` for scope, then `Benchmark`, `Method`, `Benchmark + Method`, `Analysis` or `Survey` for role. See the [field definitions](docs/scope.md).
4. For a matched venue, include the event and year, a URL and evidence type. Mark Findings and workshops explicitly. Use `author` for a statement by the authors without a corresponding programme or publisher record.
5. Inspect the linked repository. Store its root URL, the source that connects it to the paper and the type of release. Use `code` for visible source files, `data` for data alone and `project` for descriptions or placeholders. Leave unconfirmed fields blank.
6. A benchmark profile needs its name, input, evaluation, scale with units, source and short Chinese descriptions of the input, scale and task. A method profile needs its name, mechanism and a note on dependencies during training and inference. Use your own wording.

| Main area | Family keys |
|---|---|
| Evaluation | `reviews`, `diagnostics`, `ability` |
| Spatial representation | `grounding`, `geometry`, `views`, `maps`, `diagrams` |
| Video and embodied tasks | `video`, `memory`, `navigation`, `robotics` |
| Learning and inference | `learning`, `reward`, `distillation`, `tools`, `compression` |

## Building offline

Use Python 3.10 or later. The renderer uses the standard library.

```sh
python3 tools/build.py
python3 tools/build.py --check
```

Commit the CSV and generated files together. Edit the templates in `tools/` for introductory text and the offline explorer. The bilingual selections and topic names live in `tools/directory.py`. The figures use paper IDs listed in `tools/atlas.py`. When extending the date window, update the date checks, dated selections, search notes and page copy together.

Only link to the authors’ resources. Keep credentials, private material and copies of gated content out of the repository.
