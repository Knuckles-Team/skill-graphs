# Provenance, verification and scope

**What this pack is.** The refined subset of a curated research library, compiled 2026-12-06. The library remains the system of record for every row here — public or not — and carries the full claim register, including rows deliberately not published.

**Curation gate.** A row enters the pack only if it is (a) mainstream physics with real citations, (b) an honest ledger entry — an exclusion or refutation is itself publishable discipline — or (c) clearly tagged frontier / conjecture / prediction.

**Classification legend.** Empirical claims carry five verdicts: ESTABLISHED, ACTIVE-FRONTIER, UNREPLICATED, EXCLUDED-BY-CONSERVATION, NON-FALSIFIABLE. The compiler's own model content carries two share-facing labels: CONJECTURE (a proposal offered as hypothesis) and PREDICTION (a distinguishing, testable consequence). The labels apply to the model and its formalizations only — reported claims from other sources are never laundered through them.

**Verification log (2026-12-06).** Every empirical citation in `themes--cavitation-plasma.md` (3 papers) and `themes--casimir-scaling.md` (4 papers) was checked against its primary source. Two conflations in the library shorthand were split onto their correct papers (the Xu temperature vs the Flannigan density; the 2022 Nanomaterials paper vs the 2025 J. Appl. Phys. paper); one factor figure ("~5×") was softened to the paper's "a few times". The QET trio was pinned the same day. The time-crystal chain was pinned against publisher records at build time, correcting the library shorthand "experiments since 2021" to the verified timeline (proposal 2012; stability theory 2016; first observations 2017; platform expansion 2021; RMP colloquium 2023).

**Build.** The reference corpus is hand-curated (source kind `generated`), not crawled; the machine manifests (`index.json`, `sources.json`) were produced with the universal-skills `skill_graph_pipeline` helpers (`write_index`, `write_sources_manifest`, `verify`), and the graph passes the repository's contract gate (`validate_skill_graphs.py`) and path-portability gate. Builder string: `science-curation/1.0.0`.

**Intentionally not included.** Unreplicated register rows of the library's themes; narrative/corpus material; frontier extensions beyond the library's own synthesis; secondary-source items pending verification. Their absence is a scope decision, recorded here so it is not read as an oversight.

**Enablement.** `FREQUENCY_PHYSICS_ANCHORS_ENABLE=True` enables the graph; it is disabled by default, per the catalog contract.
