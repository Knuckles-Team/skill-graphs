# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [3.0.0] - 2026-12-22

### Added
- `jesus-christ-ethiopian-bible-docs`: skill-graph of the Ethiopian Orthodox 81-book canon and the early witnesses to Jesus, limited to texts with a clear licence. Its 91 Bible files mirror the Open Ethiopian Bible (https://github.com/Knuckles-Team/open-ethiopian-bible) and are regenerated with `scripts/sync_open_ethiopian_bible.py`; they include Meqabyan I-III and 4 Baruch, translated by Audel Rouhi and dedicated to the public domain, and 2 Enoch from *The Forgotten Books of Eden* (1926). Each file states its own licence; the exclusion ledger lists what was removed (the Talmud text, and the unlicensed upstream dossier, citations, archaeology, registry and catalog) and what would restore it.
- `frequency-physics-anchors`: curated skill-graph of verified frequency-physics anchors — the Planck–Einstein relation, Compton matter oscillation, normal modes and Q, plasma frequency, the Schumann ladder, acoustic radiation force and the linear-acoustics stress ceiling, the vacuum oscillator bath with the verified quantum-energy-teleportation trio (Hotta 2008; Ikeda 2023; Xie–Sajjan–Kais 2024; Ragula–Martín-Martínez 2025), time crystals (tagged ACTIVE-FRONTIER), cavitation-bubble plasma and Casimir-scaling anchors (all primary-source verified 2026-12-06), a conservation ledger of published exclusions, and the compiler's Unified Frequency Model offered as CONJECTURE with its PREDICTION test specs; enable with `FREQUENCY_PHYSICS_ANCHORS_ENABLE=True`.

### Removed
- Sixteen graphs, because their licences do not allow redistribution (no stated licence, non-commercial or source-available terms, or a source that moved): `aws-docs`, `c-docs`, `couchbase-docs`, `framer-docs`, `home-assistant-docs`, `java-docs`, `linux-docs`, `mariadb-docs`, `minio-docs`, `mongodb-docs`, `neo4j-docs`, `qdrant-docs`, `redis-docs`, `terraform-docs`, `uptime-kuma-docs` and `vercel-docs`. An installation that enables one of them no longer finds it. Read the documentation at its source, or build a private graph from it.

### Changed
- Every graph declares an SPDX `license`, and the content gate refuses a graph without an allowed licence.
- `infrastructure-blueprints`, `laravel-docs`, `quant-career-docs` and `trading-systems` moved from `skill_graphs/` to `skill_graphs/skills/`, where every other graph is and where the catalog finds them.
- The package needs `scion-sdk` 0.16.

### Fixed
- The service blueprints name example hosts and take the database user, the password and the bench directory from settings. No example value is a login.
- The CRM blueprint creates its database with the user of the settings.
