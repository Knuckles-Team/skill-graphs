"""Tests for the skill-graph contract gate (scripts/validate_skill_graphs.py)."""

from __future__ import annotations

import hashlib
import importlib.util
import json
from pathlib import Path

import pytest

_GATE = Path(__file__).resolve().parents[1] / "scripts" / "validate_skill_graphs.py"
_spec = importlib.util.spec_from_file_location("validate_skill_graphs", _GATE)
assert _spec is not None and _spec.loader is not None
gate = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(gate)


def _managed_graph(root: Path, name: str, file_count: int) -> Path:
    d = root / "skill_graphs" / name
    (d / "reference").mkdir(parents=True)
    for i in range(file_count):
        (d / "reference" / f"f{i}.md").write_text(f"# F{i}\n", encoding="utf-8")
    (d / "SKILL.md").write_text(
        f"---\nname: {name}\nskill_type: graph\ndescription: x\nlicense: MIT\nfile_count: {file_count}\n---\n# {name}\n",
        encoding="utf-8",
    )
    (d / "sources.json").write_text(
        json.dumps(
            {
                "schema": "skill-graph-sources/v1",
                "name": name,
                "builder_version": "1.0.0",
                "built_at": "2026-01-01T00:00:00Z",
                "sources": [{"kind": "dir", "uri": "/x"}],
            }
        ),
        encoding="utf-8",
    )
    return d


def test_parse_frontmatter_lists_and_scalars():
    fm = gate.parse_frontmatter("---\nname: a\nsource_types: [web, pdf]\n---\nbody\n")
    assert fm["name"] == "a" and fm["source_types"] == ["web", "pdf"]


@pytest.mark.spec("SG-CONTENT-R002.1")
def test_gate_passes_for_valid_managed_graph(tmp_path, monkeypatch):
    _managed_graph(tmp_path, "widget-docs", 2)
    monkeypatch.chdir(tmp_path)
    assert gate.main() == 0


@pytest.mark.spec("SG-CONTENT-R002.3")
def test_gate_fails_on_file_count_mismatch(tmp_path, monkeypatch):
    d = _managed_graph(tmp_path, "widget-docs", 2)
    md = d / "SKILL.md"
    md.write_text(md.read_text().replace("file_count: 2", "file_count: 99"), "utf-8")
    monkeypatch.chdir(tmp_path)
    assert gate.main() == 1


@pytest.mark.spec("SG-CONTENT-R002.7")
def test_gate_fails_on_missing_builder_fields_or_graph_type(
    tmp_path, monkeypatch, capsys
):
    d = _managed_graph(tmp_path, "widget-docs", 1)
    monkeypatch.chdir(tmp_path)
    assert gate.main() == 0
    sj = d / "sources.json"
    good = json.loads(sj.read_text())
    for field in ("builder_version", "built_at"):
        bad = {k: v for k, v in good.items() if k != field}
        sj.write_text(json.dumps(bad), encoding="utf-8")
        assert gate.main() == 1
        assert f"widget-docs: sources.json missing '{field}'" in capsys.readouterr().out
        sj.write_text(json.dumps({**good, field: ""}), encoding="utf-8")
        assert gate.main() == 1
    sj.write_text(json.dumps(good), encoding="utf-8")
    md = d / "SKILL.md"
    md.write_text(md.read_text().replace("skill_type: graph\n", ""), encoding="utf-8")
    assert gate.main() == 1
    assert "widget-docs: frontmatter 'skill_type' must be 'graph'" in capsys.readouterr().out
    md.write_text(
        md.read_text().replace("name: widget-docs\n", "name: widget-docs\nskill_type: skill\n"),
        encoding="utf-8",
    )
    assert gate.main() == 1


@pytest.mark.spec("SG-CONTENT-R002.2")
def test_gate_fails_on_nested_reference_file(tmp_path, monkeypatch):
    d = tmp_path / "skill_graphs" / "nested-docs"
    (d / "reference" / "sub").mkdir(parents=True)
    (d / "reference" / "sub" / "a.md").write_text("# A\n", encoding="utf-8")
    (d / "SKILL.md").write_text("---\nname: nested-docs\n---\n# nested\n", "utf-8")
    monkeypatch.chdir(tmp_path)
    assert gate.main() == 1


@pytest.mark.spec("SG-CONTENT-R002.8")
def test_gate_fails_on_binary_reference_file(tmp_path, monkeypatch, capsys):
    d = tmp_path / "skill_graphs" / "binary-docs"
    (d / "reference").mkdir(parents=True)
    (d / "reference" / "dossier.pdf").write_bytes(b"%PDF-1.7\n\xe2\xe3\xcf\xd3\n")
    (d / "SKILL.md").write_text("---\nname: binary-docs\n---\n# binary\n", "utf-8")
    monkeypatch.chdir(tmp_path)
    assert gate.main() == 1
    assert "binary-docs: reference/dossier.pdf is not UTF-8 text" in capsys.readouterr().out


def _managed_graph_with_manifests(root: Path, name: str) -> Path:
    d = root / "skill_graphs" / name
    (d / "reference").mkdir(parents=True)
    content = b"# hello\n"
    (d / "reference" / "abcd1234.md").write_bytes(content)
    sha = hashlib.sha256(content).hexdigest()
    (d / "SKILL.md").write_text(
        f"---\nname: {name}\nskill_type: graph\ndescription: x\nlicense: MIT\nfile_count: 1\n---\n# {name}\n",
        encoding="utf-8",
    )
    (d / "sources.json").write_text(
        json.dumps(
            {
                "schema": "skill-graph-sources/v1",
                "name": name,
                "builder_version": "1.0.0",
                "built_at": "2026-01-01T00:00:00Z",
                "sources": [{"kind": "dir", "uri": "/x"}],
                "files": [{"path": "reference/abcd1234.md", "sha256": f"sha256:{sha}", "bytes": len(content)}],
            }
        ),
        encoding="utf-8",
    )
    (d / "index.json").write_text(
        json.dumps(
            {
                "schema": "skill-graph-index/v1",
                "name": name,
                "sections": [{"path": "reference/abcd1234.md", "title": "Hello", "group": ".", "bytes": len(content)}],
            }
        ),
        encoding="utf-8",
    )
    return d


def test_gate_passes_when_index_and_sources_paths_and_sha_are_valid(tmp_path, monkeypatch):
    _managed_graph_with_manifests(tmp_path, "widget-docs")
    monkeypatch.chdir(tmp_path)
    assert gate.main() == 0


def test_gate_fails_on_missing_sources_path(tmp_path, monkeypatch):
    d = _managed_graph_with_manifests(tmp_path, "widget-docs")
    sj = d / "sources.json"
    data = json.loads(sj.read_text())
    data["files"][0]["path"] = "reference/does-not-exist.md"
    sj.write_text(json.dumps(data), encoding="utf-8")
    monkeypatch.chdir(tmp_path)
    assert gate.main() == 1


@pytest.mark.spec("SG-CONTENT-R002.4")
def test_gate_fails_on_sources_sha256_mismatch(tmp_path, monkeypatch):
    d = _managed_graph_with_manifests(tmp_path, "widget-docs")
    (d / "reference" / "abcd1234.md").write_bytes(b"# changed content\n")
    monkeypatch.chdir(tmp_path)
    assert gate.main() == 1


def test_gate_fails_on_missing_index_path(tmp_path, monkeypatch):
    d = _managed_graph_with_manifests(tmp_path, "widget-docs")
    ij = d / "index.json"
    data = json.loads(ij.read_text())
    data["sections"][0]["path"] = "reference/does-not-exist.md"
    ij.write_text(json.dumps(data), encoding="utf-8")
    monkeypatch.chdir(tmp_path)
    assert gate.main() == 1


@pytest.mark.spec("SG-CONTENT-R002.6")
def test_gate_fails_on_graph_without_manifest(tmp_path, monkeypatch, capsys):
    d = tmp_path / "skill_graphs" / "no-manifest-docs"
    (d / "reference").mkdir(parents=True)
    (d / "reference" / "a.md").write_text("# A\n", "utf-8")
    (d / "SKILL.md").write_text("---\nname: no-manifest-docs\n---\n# x\n", "utf-8")
    monkeypatch.chdir(tmp_path)
    assert gate.main() == 1
    assert "no-manifest-docs: has reference/ and no sources.json" in capsys.readouterr().out


@pytest.mark.spec("SG-CONTENT-R002.9")
def test_gate_refuses_a_graph_without_an_allowed_licence(tmp_path, monkeypatch, capsys):
    root = tmp_path / "skill_graphs"
    for name, header in (
        ("unlicensed-docs", ""),
        ("noncommercial-docs", "license: CC-BY-NC-SA-3.0\n"),
        ("open-docs", "license: CC-BY-4.0\n"),
    ):
        (root / name).mkdir(parents=True)
        (root / name / "SKILL.md").write_text(
            f"---\nname: {name}\n{header}---\n# {name}\n", encoding="utf-8"
        )
    monkeypatch.chdir(tmp_path)
    assert gate.main() == 1
    out = capsys.readouterr().out
    assert "unlicensed-docs: frontmatter missing 'license' (an SPDX identifier)" in out
    assert (
        "noncommercial-docs: license 'CC-BY-NC-SA-3.0' does not allow redistribution"
        in out
    )
    assert "open-docs" not in out
