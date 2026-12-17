# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- `jesus-christ-ethiopian-bible-docs`: merged skill-graph of the historical-evidence archive for Jesus of Nazareth and the Bible of the Ethiopian Orthodox Tewahedo Church, rebuilt from public-domain sources after the predecessor graph was removed for licence violations — the research dossier (175 life entries, 100 prophecy connections, 238-entry reference register), 91 Bible files mirrored from the Open Ethiopian Bible (https://github.com/Knucklessg1/open-ethiopian-bible; regenerated with `scripts/sync_open_ethiopian_bible.py`): the Old and New Testaments, Meqabyan I–III translated from the Ge'ez and 4 Baruch translated from the Greek by Audel Rouhi, three broader-canon books, and 2 Enoch and 1 Clement as supplementary texts outside the canon; extracanonical and gnostic gospels, church fathers, ancient witnesses, Roman legal documents, archaeology, the 81-book canon registry with an exclusion ledger for the canon books that still lack an English text, and nine mined knowledge-graph cards; enable with `JESUS_CHRIST_ETHIOPIAN_BIBLE_DOCS_ENABLE=True`.
- `frequency-physics-anchors`: curated skill-graph of verified frequency-physics anchors — the Planck–Einstein relation, Compton matter oscillation, normal modes and Q, plasma frequency, the Schumann ladder, acoustic radiation force and the linear-acoustics stress ceiling, the vacuum oscillator bath with the verified quantum-energy-teleportation trio (Hotta 2008; Ikeda 2023; Xie–Sajjan–Kais 2024; Ragula–Martín-Martínez 2025), time crystals (tagged ACTIVE-FRONTIER), cavitation-bubble plasma and Casimir-scaling anchors (all primary-source verified 2026-12-06), a conservation ledger of published exclusions, and the compiler's Unified Frequency Model offered as CONJECTURE with its PREDICTION test specs; enable with `FREQUENCY_PHYSICS_ANCHORS_ENABLE=True`.

### Changed
- Every graph declares an SPDX `license`, and the content gate refuses a graph without an allowed licence. Sixteen graphs whose upstream documentation grants no licence that allows redistribution (no stated licence, non-commercial or source-available terms, or a source that moved) are removed: `aws-docs`, `c-docs`, `couchbase-docs`, `framer-docs`, `home-assistant-docs`, `java-docs`, `linux-docs`, `mariadb-docs`, `minio-docs`, `mongodb-docs`, `neo4j-docs`, `qdrant-docs`, `redis-docs`, `terraform-docs`, `uptime-kuma-docs` and `vercel-docs`.

### Fixed
-
