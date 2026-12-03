"""SG-CONTENT-R003: each graph's concept layer is an ontology module rooted in the core."""

from __future__ import annotations

import asyncio
import importlib.util
import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
PKG = ROOT / "skill_graphs"
MODULES = PKG / "ontology"
_GATE = ROOT / "scripts" / "validate_skill_graphs.py"
_spec = importlib.util.spec_from_file_location("validate_skill_graphs_ontology", _GATE)
assert _spec is not None and _spec.loader is not None
gate = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(gate)

BASE = "https://knuckles-team.github.io/ontology"
CORE = f"{BASE}/core"


def _layered() -> list[Path]:
    return sorted(MODULES.glob("*.ttl"))


def _module(root: Path, graph: str, body: str, *, iri: str | None = None) -> None:
    (root / "skill_graphs" / "ontology").mkdir(parents=True, exist_ok=True)
    (root / "skill_graphs" / "skills" / graph).mkdir(parents=True, exist_ok=True)
    (root / "skill_graphs" / "skills" / graph / "SKILL.md").write_text(f"---\nname: {graph}\n---\n", "utf-8")
    head = f"<{iri or f'{BASE}/connector/skillgraph/{graph}'}> a owl:Ontology .\n"
    (root / "skill_graphs" / "ontology" / f"{graph}.ttl").write_text(head + body, "utf-8")


@pytest.mark.spec("SG-CONTENT-R003.1")
def test_module_is_named_by_graph_and_parses() -> None:
    rdflib = pytest.importorskip("rdflib")
    assert _layered()
    for path in _layered():
        graph = rdflib.Graph().parse(path, format="turtle")
        iri = rdflib.URIRef(f"{BASE}/connector/skillgraph/{path.stem}")
        assert (iri, rdflib.RDF.type, rdflib.OWL.Ontology) in graph
        assert (PKG / "skills" / path.stem / "SKILL.md").is_file()
    assert gate.validate_ontology_modules(PKG) == []


@pytest.mark.spec("SG-CONTENT-R003.2")
def test_orphan_class_and_core_import_fail_the_gate(tmp_path: Path) -> None:
    good = f"<{BASE}/connector/skillgraph/g#A> a owl:Class ; rdfs:subClassOf <{CORE}#Concept> .\n"
    _module(tmp_path, "g", good)
    assert gate.validate_ontology_modules(tmp_path / "skill_graphs") == []
    orphan = f"<{BASE}/connector/skillgraph/o#B> a owl:Class .\n"
    _module(tmp_path, "o", orphan)
    chained = (
        f"<{BASE}/connector/skillgraph/c#D> a owl:Class ; rdfs:subClassOf <{BASE}/connector/skillgraph/c#E> .\n"
        f"<{BASE}/connector/skillgraph/c#E> a owl:Class ; rdfs:subClassOf <{CORE}#Concept> .\n"
    )
    _module(tmp_path, "c", chained)
    imports = f"<{BASE}/connector/skillgraph/i> owl:imports <{CORE}> .\n" + good.replace("/g#", "/i#")
    _module(tmp_path, "i", imports)
    errors = gate.validate_ontology_modules(tmp_path / "skill_graphs")
    assert any("o.ttl" in e and "skillgraph/o#B" in e for e in errors)
    assert any("i.ttl" in e and f"imports '{CORE}'" in e for e in errors)
    assert not any("g.ttl" in e or "c.ttl" in e for e in errors)
    wrong = tmp_path / "other"
    _module(wrong, "w", good, iri="http://example.invalid/w")
    assert any("ontology IRI" in e for e in gate.validate_ontology_modules(wrong / "skill_graphs"))


@pytest.mark.spec("SG-CONTENT-R003.3")
def test_manifest_layer_matches_module() -> None:
    layered = {p.stem for p in _layered()}
    assert layered
    for sources in sorted((PKG / "skills").glob("*/sources.json")):
        data = json.loads(sources.read_text(encoding="utf-8"))
        graph = sources.parent.name
        if graph in layered:
            assert data["kg_ontology"] == graph
            _, classes, _ = gate._read_module(MODULES / f"{graph}.ttl")
            assert set(data["concepts"]) == set(classes) and classes
        else:
            assert data["kg_ontology"] is None and data["concepts"] == []
        assert gate.validate_manifest_layer(sources.parent, PKG) == []


@pytest.mark.spec("SG-CONTENT-R003.4")
def test_pack_holds_one_skill_and_one_ontology_per_layered_graph() -> None:
    from scion_sdk.artifacts.pack import build_connector_content_pack
    from scion_sdk.mcp.content import ConnectorContent

    content = ConnectorContent(connector="skill-graphs", package_root=PKG, package_version="0.0.0")
    pack = asyncio.run(build_connector_content_pack(content))
    layered = {p.stem for p in _layered()}
    assert layered
    for graph in layered:
        assert f"ontology://skill-graphs/{graph}.ttl" in pack.resource_uris
        skills = [u for u in pack.resource_uris if u.startswith(f"skill://{graph}/") and u.endswith("/SKILL.md")]
        assert len(skills) == 1
    ontology_uris = [u for u in pack.resource_uris if u.startswith("ontology://skill-graphs/")]
    assert len([u for u in ontology_uris if u.endswith(".ttl")]) >= len(layered)
