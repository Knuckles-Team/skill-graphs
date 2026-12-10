# SG-CONTENT — Research

Findings that support the decisions in [plan.md](plan.md).

## Where the ontology layer lives

The SDK convention reads `ontology/` beside `skills/` in the package. A per-graph module there reaches the pack as an ontology entry with no new code. The engine already refuses a class that has no path to a core class. A module inside the graph folder would reach the pack only as a supporting file, which the engine does not read as an ontology.

## Why the graph type key is `skill_type`

All 326 skills and graphs in the fleet declare `skill_type` in their frontmatter. The engine reads the key `type`, so it finds no declared type today. Renaming the key in 326 files costs more than reading the one key in the engine. `MEDULLA-TYPED-PACKS-R700.7` changes the engine side.

## Grounding

- Entry point: `pyproject.toml:25` declares the one `scion_sdk.connector` entry. The resolver is `scion_sdk/connector/_decl.py:164` (`SCION-CONNECTOR-CONTROL-R071.1`).
- Content convention: `scion_sdk/connector/_decl.py:146` maps the package to `skills/` and `ontology/`.
- Served resources: `scion_sdk/mcp/content.py:135` registers the skills directory provider for `SG-CONTENT-R001.3`.
- Pack builder: `scion_sdk/artifacts/pack.py:196` builds the content pack for `SG-CONTENT-R003.4`.
- Gate hook: `.pre-commit-config.yaml:126` runs `scripts/validate_skill_graphs.py:215` on every commit.
- Managed graph checks: `scripts/validate_skill_graphs.py:64` checks name, schema, graph type, builder fields, source kinds and `file_count`.
- Flat corpus: `scripts/validate_skill_graphs.py:100` checks the depth of every `reference/` file and refuses a file that is not UTF-8 text.
- Index and digests: `scripts/validate_skill_graphs.py:116` and `scripts/validate_skill_graphs.py:130` resolve paths and compare `sha256`.
- Missing manifest: `scripts/validate_skill_graphs.py:249` fails a graph with `reference/` and no `sources.json`.
- Ontology modules: `scripts/validate_skill_graphs.py:186` checks the IRI, the graph name, the core path and imports.
- Manifest layer: `scripts/validate_skill_graphs.py:211` checks `kg_ontology` and `concepts` against the module.
- Discovery: `skill_graphs/skill_graph_utilities.py:61` lists graphs, and `skill_graphs/skill_graph_utilities.py:48` reads a flag value.
- Wheel content: `pyproject.toml:38` packs `skill_graphs/**`, and `tests/test_wheel_portability.py:137` checks the wheel.
- Release: `.bumpversion.cfg:2` holds the version, and `.github/workflows/pipeline.yml:4` publishes on a `v*` tag only.
- Licence gate: `scripts/validate_skill_graphs.py` `validate_license` checks each `SKILL.md` `license` against `ALLOWED_LICENSES` for `SG-CONTENT-R002.9`.
- Text-only corpus: `scripts/validate_skill_graphs.py:92` decodes each reference file as UTF-8 for `SG-CONTENT-R002.8`. Its bound test is `tests/test_validate_skill_graphs.py:103`.
- Licence facts: `LICENSE:1` is the MIT licence, and `pyproject.toml:10` declares a public-domain classifier.
- Cross-repository rows: `US-SKILL-GRAPH-BUILDER-R001` writes graphs, and `MEDULLA-TYPED-PACKS-R700` imports them.
- Engine rules: `MEDULLA-TYPED-PACKS-R105` refuses orphan classes, and `MEDULLA-TYPED-PACKS-R700.7` reads `skill_type`.

## Assumptions

- A-1: The gate has no refusal-code taxonomy. Status: resolved-by-fact `contracts/builder-output.md:12`. Decision: a gate row writes `Refuses: none.`, and its failure is exit code 1 with a named line.
- A-2: The engine codes `ONTOLOGY_ORPHAN` and `SKILL_GRAPH_HASH_MISMATCH` belong to the import, not to this package. Status: resolved-by-fact `MEDULLA-TYPED-PACKS-R700.4`. Decision: no row of this spec names an engine code.
- A-3: The published package carries only content with a compatible licence and recorded attribution. Status: resolved-by-fact `SG-CONTENT-R002.8`. Decision: the gate refuses binary files, and the unlicensed graph is removed.
- A-4: A graph with only a `SKILL.md` and no `reference/` needs no manifest. Status: resolved-by-fact `scripts/validate_skill_graphs.py:249`. Decision: the gate checks a manifest only where a corpus exists.

## Gap sweep

- crud: SG-CONTENT-R002.6 (a rebuild replaces a graph whole, and the builder owns creation)
- consumers: SG-CONTENT-R001.3
- config: SG-CONTENT-R004.2
- docs: n/a: each graph is itself documentation, and the repository docs carry no requirement
- observability: n/a: the package is static content with no run time, so it emits no trace events or metrics
- security-privacy: SG-CONTENT-R002.8 and SG-CONTENT-R002.9 (only text under an allowed licence ships, and article R-II keeps code and credentials out)
- performance: n/a: the plan states a 60-second gate goal, and no gate measures it yet
- deploy: SG-CONTENT-R005.2
- non-goals: n/a: graph building, source fetching and engine storage belong to other repositories, as `spec.md` states

## Contradictions

- same-repo: C-1 `SG-CONTENT-R002.5` says the wheel carries the whole corpus, but owner decision D15 removes unlicensed third-party content. Resolution: resolved `SG-CONTENT-R002.8`; the removed graph left with its manifests, so the wheel carries the whole remaining corpus.
- same-repo: C-2 `plan.md` called the group `scion_sdk.connector` retired, but `SG-CONTENT-R001.1` declares it. Resolution: resolved `pyproject.toml:25`; `plan.md` now names the retired group `agent_connector_sdk.connector`.
- same-repo: C-3 `pyproject.toml:10` declares a public-domain classifier, but `LICENSE:1` is the MIT licence. Resolution: decided D-2.
- cross-repo-index: none found. Every cited row exists in the index, and no other repository row covers graph licensing.
- constitution: C-4 article R-II allows markdown, JSON and Turtle only, but one graph held a PDF. Resolution: resolved `SG-CONTENT-R002.8`; the gate refuses any binary reference file, and the graph is removed.
- ecosystem-boundaries: none found. The package is content of one connector, and the builder and the engine own their parts.

## Decisions

- D-1: Owner decision D15 (2026-12-09) binds. Unlicensed third-party content and the PDF leave the published package. `SG-CONTENT-R002.8` delivers it.
- D-4: Owner decision D28 (2026-12-10) binds. Every graph declares an SPDX licence, and the gate refuses a graph without an allowed one. `SG-CONTENT-R002.9` delivers it. Each crawled graph's licence was read from its upstream documentation's stated terms; a graph whose upstream states no open licence, or only non-commercial or no-derivatives terms, is removed under D-3.
- D-3: A licence removal deletes each file with its `index.json` section and `sources.json` entry, or deletes the whole graph folder. The `SG-CONTENT-R002.4` gate and the `SG-CONTENT-R002.5` wheel test then hold on the remaining corpus. The removal changes content only, so it needs no new behaviour row.
- D-2: The `LICENSE` file states the package licence. The classifier mismatch is outside every row of this spec and goes to the owner.

## Alternatives

- Keep every graph in the wheel and add a licence notice. Rejected: owner decision D15 removes unlicensed content.
- Give the gate its own refusal codes now. Rejected: no row asks for them, and the gate contract has none.
- Store the ontology module inside each graph folder. Rejected: the engine reads only pack ontology entries, as the section above states.

## Review

- Author: spec-readiness author agent C
- Reviewer: spec-readiness reviewer agent R2
- R-1: `SG-CONTENT-R002.2` named reference files by a short hash. `validate_flat_reference` checks no file name, and 5 389 files carry other names. Closed by: SG-CONTENT-R002.2
- R-2: `SG-CONTENT-R002.6` said `django-docs`, `neo4j-docs` and `tanstack-docs` are rebuilt, but they hold only a `SKILL.md` and the gate skips them. Closed by: SG-CONTENT-R002.6
- R-3: `SG-CONTENT-R003.2` refused only an import of the core, but `validate_ontology_modules` refuses every `owl:imports`. Closed by: SG-CONTENT-R003.2
- R-4: `SG-CONTENT-R003.2` called `validate_ontology_modules` new, but the function exists and its test passes. Closed by: SG-CONTENT-R003.2
- R-5: `test-spec.md` marked T-012 and T-015 to T-018 planned, but each bound test exists in `tests/`. Closed by: SG-CONTENT-R003.4
- R-6: `data-model.md`, `plan.md` and the builder-output contract claimed hash-named pages and a `-docs` folder suffix, which the code never checks. Closed by: SG-CONTENT-R002.2
- R-7: `SG-CONTENT-R002.3` omitted that a graph with no `file_count` skips the count check. Closed by: SG-CONTENT-R002.3
- R-8: `SG-CONTENT-R002.8` removes unlicensed content, but a partial removal breaks the digest gate and the wheel test. Closed by: decided D-3
- R-9: `plan.md` counted 64 graphs, but `skills/` holds 69 graph folders. Closed by: SG-CONTENT-R001.2
- R-10: `SG-CONTENT-R002.8` lacked its Trigger, Outcome, Refuses and Depends clauses and its failure-mode line. Closed by: SG-CONTENT-R002.8
- R-11: The licence half of `SG-CONTENT-R002.8` has no gate or test, since no file states its licence. Closed by: SG-CONTENT-R002.9
