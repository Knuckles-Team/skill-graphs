---
name: coc-wiki-docs
skill_type: graph
description: Clash of Clans wiki reference — troop/spell/siege/hero rosters with deploy-tray avatar icons for raid planning and tray-icon vision identification.
file_count: 5
categories: [Documentation, Knowledge Base, Reference, Game]
tags: [docs, reference, coc-wiki-docs, knowledge-base, clash-of-clans, troop-icons, vision]
---

# Clash of Clans Wiki Docs

Roster reference for Clash of Clans raid planning, with the wiki's deploy-tray
avatar icons stored locally so agents can run vision comparison of tray cards
against known troop identities.

**Original Sources**:
- [https://clashofclans.fandom.com/wiki/Army](https://clashofclans.fandom.com/wiki/Army)
- [https://clashofclans.fandom.com/wiki/Spells](https://clashofclans.fandom.com/wiki/Spells)
- [https://clashofclans.fandom.com/wiki/Siege_Machines](https://clashofclans.fandom.com/wiki/Siege_Machines)
- [https://clashofclans.fandom.com/wiki/Heroes](https://clashofclans.fandom.com/wiki/Heroes)

**Contains**: 5 markdown files + 83 avatar icons under `assets/icons/`.
*Last updated: 2026-12-10*

## Table of Contents

- [Troops](reference/troops.md) — elixir / dark / super roster with icons + intros
- [Spells](reference/spells.md) — elixir / dark spells with icons + semantics
- [Siege Machines](reference/siege-machines.md) — all nine Home Village machines
- [Heroes](reference/heroes.md) — the six Home Village heroes
- [Icon identification](reference/icon-identification.md) — tray-crop → identity procedure, Meat Shield preset map, misidentification log

## Agent Usage Guide

- Identifying an unknown deploy-tray card: read
  [icon-identification.md](reference/icon-identification.md), then compare
  the tray crop against `assets/icons/*.png`.
- Planning a raid composition or spell pick: the roster files carry intro
  text and wiki links; exact stats live on each entity's wiki page.
- Never identify a troop by face resemblance alone — the misidentification
  log in icon-identification.md records why.
