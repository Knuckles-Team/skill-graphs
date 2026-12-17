# SG-CONTENT — Implementation tasks

Governing spec: [spec.md](spec.md). Design: [plan.md](plan.md). Rows: [requirements.md](requirements.md).

Each task line reads `- [ ] T001 [P] [US1] <ID>-R012.4 description`. The task number and the row ID are required.

- [ ] T001 [US1] SG-CONTENT-R001 Serve the package as a content-only connector (rollup).
- [ ] T002 [US1] SG-CONTENT-R001.1 Declare one `scion_sdk.connector` entry point and the SDK floor.
- [ ] T003 [P] [US1] SG-CONTENT-R001.2 Keep every graph flat and named by its folder.
- [ ] T004 [P] [US1] SG-CONTENT-R001.3 List every graph as a skill resource.
- [ ] T005 [US1] SG-CONTENT-R001.4 Move the four stray graphs under `skills/` and add the layout test.
- [ ] T006 [US2] SG-CONTENT-R002 Validate every graph (rollup).
- [ ] T007 [P] [US2] SG-CONTENT-R002.1 Bind the managed graph test.
- [ ] T008 [P] [US2] SG-CONTENT-R002.2 Bind the flat reference test.
- [ ] T009 [P] [US2] SG-CONTENT-R002.3 Bind the file count test.
- [ ] T010 [P] [US2] SG-CONTENT-R002.4 Bind the digest test.
- [ ] T011 [P] [US2] SG-CONTENT-R002.5 Bind the wheel test.
- [ ] T012 [US2] SG-CONTENT-R002.6 Fail a graph without a manifest and rebuild the seven legacy graphs.
- [ ] T013 [US2] SG-CONTENT-R002.7 Require the builder fields and the graph type.
- [ ] T027 [US2] SG-CONTENT-R002.8 Refuse binary reference files; keep unlicensed upstream content out of the package.
- [ ] T028 [US2] SG-CONTENT-R002.9 Require an allowed SPDX licence in every graph; remove each graph whose content has none.
- [ ] T014 [US3] SG-CONTENT-R003 Layer an ontology on a graph (rollup).
- [ ] T015 [US3] SG-CONTENT-R003.1 Add the module layout and its test.
- [ ] T016 [US3] SG-CONTENT-R003.2 Add `validate_ontology_modules` to the gate.
- [ ] T017 [US3] SG-CONTENT-R003.3 Align `kg_ontology` and `concepts` with the module.
- [ ] T018 [US3] SG-CONTENT-R003.4 Prove the pack holds one skill and one ontology entry per layered graph.
- [ ] T019 [US4] SG-CONTENT-R004 Enable a graph by flag (rollup).
- [ ] T020 [P] [US4] SG-CONTENT-R004.1 Keep every graph disabled by default.
- [ ] T021 [P] [US4] SG-CONTENT-R004.2 Enable one graph with its flag.
- [ ] T022 [P] [US4] SG-CONTENT-R004.3 Let a default open all and a flag win.
- [ ] T023 [P] [US4] SG-CONTENT-R004.4 List only folders that hold a `SKILL.md`.
- [ ] T024 [US5] SG-CONTENT-R005 Release one version by one tag (rollup).
- [ ] T025 [P] [US5] SG-CONTENT-R005.1 Keep the version equal between `pyproject.toml` and `uv.lock`.
- [ ] T026 [P] [US5] SG-CONTENT-R005.2 Publish only on a version tag.
- [x] T029 [US1] SG-CONTENT-R006 Serve the scion-sdk 0.16 line: move the pin, relock, and bind the test.
