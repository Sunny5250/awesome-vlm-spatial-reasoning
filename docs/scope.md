# Search, scope and data dictionary

[Home](../README.md) · [All papers](all.md) · [Query log](queries.md) · [Venues](venues.md) · [Code](code.md) · [CSV](../data/papers.csv) · [BibTeX](../data/papers.bib)

## Scope

The snapshot covers 26 June 2024 through 26 December 2026, inclusive. The newest indexed arXiv v1 found here is dated 24 December. The collection combines preprints with public proceedings. An arXiv record alone carries no claim of peer review.

A core paper directly studies a spatial judgment or representation in a vision-language system. Examples include left/right relations, reference frames, metric scale, hidden objects, movement, spatial memory, geometry, mapping and planning. A related paper supplies a close task or component such as 3D referring expressions, embodied question answering, diagrams, map reading or a spatial subtask in a broader evaluation. The collection covers both general and specialist visual-language models. It also includes some contrastive encoders and vision-language-action systems with explicit spatial tasks. Pure language puzzles, audio-only work, generic video processing, pure reconstruction and generation without a relevant spatial-language task are outside the intended scope.

## Discovery and screening

- Seven date-limited arXiv queries retrieved candidates in batches. Separate ID lookups followed paper links from topic lists and searches. See [the exact query strings and hit counts](queries.md). These counts overlap.
- Publication metadata was supplemented with [Crossref](https://www.crossref.org/) and [OpenAlex](https://openalex.org/). Additional title checks used [ACL Anthology](https://aclanthology.org/), [PMLR](https://proceedings.mlr.press/), [NeurIPS proceedings](https://proceedings.neurips.cc/) and conference programme metadata. Sources included ACL and EMNLP 2024–26, COLING and NAACL 2025, EACL and AACL 2026, CVPR 2025 and [2026](https://cvpr.thecvf.com/virtual/2026/papers.html), WACV 2026, AAAI 2025–26, ACM Multimedia 2024–26, ICCV 2025, ECCV 2024 and 2026, ICLR 2025–26, and ICML and NeurIPS 2024–26. Some programmes provided only titles and author lists. Workshops, journals, non-English publications, OpenReview-only submissions and the last days of the window have uneven coverage.
- Public topic lists were used for discovery and cross-checking, including [SIBench](https://github.com/SIBench/Awesome-Visual-Spatial-Reasoning) and [Awesome Spatial VLMs](https://github.com/vulab-AI/Awesome-Spatial-VLMs). The main catalogue uses paper-level links. Resource links are optional.
- Title and abstract rules for modality and spatial relevance were followed by screening of ambiguous entries and selected checks against paper pages, figures and tables. Role, scope and topic tags are assisted by rules and manually corrected in part. They are navigation aids. The selected guides receive closer review than the broader index. The catalogue is neither exhaustive nor a systematic-review estimate of research volume.
- Versioned arXiv IDs are collapsed. Venue matches use normalized titles and author overlap, with some manual matches for renamed versions. For example, the authors of [Seeing Isn't Orienting](https://arxiv.org/abs/2505.21649) identify [the separate submission](https://arxiv.org/abs/2603.11410) as another version. Original studies and substantive extensions may have separate records. Identical acronyms can denote different projects.
- Journal-only records use the publisher’s online publication date where available. A date usually means the first arXiv submission in UTC. If a matched conference predates that month, or if only a conference record was found, we use the venue month. This is an observable proxy for disclosure. OpenReview posts or project websites may have appeared earlier. Dates sort by month and then by known day in descending order. The title and resources may reflect a later revision available at collection time.
- The [venue index](venues.md) distinguishes known Findings, workshops and some special tracks. Event matches may use a programme entry, proceedings, an OpenReview forum linked by the programme, a publisher DOI or an explicit statement from the authors. † flags the last category. Work can appear as a preprint months before the matched event.
- The [code index](code.md) records public GitHub repositories inspected for implementations, evaluation utilities, data-generation scripts or source submodules. A code link does not guarantee complete training assets, model weights, a specific license or successful execution. A project can change after inspection.
- The [BibTeX export](../data/papers.bib) follows the primary URL. arXiv entries use the first submission year and the indexed title and authors. For proceedings-only entries, book titles are abbreviated event names.
- The CSV and renderer reproduce this snapshot and the indexes. They do not replay the entire discovery and manual screening process. External links may change, and code, data, samples and checkpoints have their own licenses.

## Fields

| Fields | Interpretation |
|---|---|
| id, paper, title, authors | Stable catalogue key, primary paper URL, indexed title and author list. Multiple values use a spaced vertical bar. |
| date, arxiv_v1 | Sorting date and arXiv v1 submission date when known. Month-only precision is deliberate. |
| venue_index, venue_url, venue_basis | Matched publication label, link and evidence. `venue` denotes a publication or programme record. `author` denotes an author statement. An empty field says nothing about acceptance. |
| scope, role | Core or related. Benchmark includes evaluation resources and protocols. Method includes modelling and training resources. Dual-role papers appear in both indexes. Standalone analyses and surveys have a separate index. |
| family | One primary topic for the bilingual lists. [Available keys](../CONTRIBUTING.md) are shared across languages. |
| topics, keywords | Approximate subject filters and selected extra search terms such as benchmark aliases. A topic can reflect a subtask. |
| benchmark, inputs, evaluation | Name, evidence type and question tested for selected benchmark profiles. Empty fields do not rule out a benchmark. |
| size, size_source, inputs_zh, size_zh, task_zh | Scale for a benchmark profile with its unit, evidence URL and Chinese input, scale and task descriptions. A source can describe a particular split. |
| method, mechanism, approach | Name, short mechanism and implementation note for selected method profiles. |
| project, data, method_project | Links for selected profiles. The first project is shared unless a separate method page exists. Data can be annotations, a subset, examples or a collection. Access to raw imagery may be gated. |
| repository, repo_kind, repo_source | Inspected GitHub root, category (`code`, `project` or `data`) and a link establishing the association. |
| author_links | Links parsed from arXiv comments or abstracts. They can point to related code and have not all been checked for ownership or availability. |
| source_queries | Discovery query IDs, direct follow-up ID lookup or conference programme. Sources can overlap. |

The generated pages link to research papers. Rights to the referenced works and resources remain with their authors or rights holders.
