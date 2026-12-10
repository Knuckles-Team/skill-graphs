#!/usr/bin/env python3
"""Skill-graph contract gate (pre-commit/CI).

Validates that every skill-graph built by the unified pipeline conforms to the
standardized contract: a parseable ``SKILL.md`` whose ``name`` matches the directory,
plus a ``sources.json`` provenance manifest (schema ``skill-graph-sources/v1``) whose
declared ``file_count`` matches the actual ``reference/`` tree.

Every graph that has a ``reference/`` corpus must carry a ``sources.json``; a graph
with a corpus and no manifest fails the gate.

Also enforces the cross-platform ``reference/`` layout produced by
``scripts/flatten_reference.py``: files sit exactly one level under
``reference/`` (no nested subdirs), and every path an ``index.json``/
``sources.json`` declares actually resolves to a file on disk with matching
content (``sources.json``'s ``sha256``).

Self-contained (no third-party imports) so it runs in pre-commit's isolated env.
"""

from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

SOURCES_SCHEMA = "skill-graph-sources/v1"
SOURCE_KINDS = {
    "web", "pdf", "office", "dir", "url_reader", "rest", "database",
    "mcp_tool", "generated", "kg_query", "llms",
}
ONTOLOGY_BASE = "https://knuckles-team.github.io/ontology"
CORE_BASE = f"{ONTOLOGY_BASE}/core"
MODULE_BASE = f"{ONTOLOGY_BASE}/connector/skillgraph"
_STATEMENT_END = re.compile(r"\s\.\s*(?:\n|$)")
_SUBJECT = re.compile(r"^\s*<([^>]+)>\s+a\s+(owl:Ontology|owl:Class)\b")
_SUBCLASS = re.compile(r"rdfs:subClassOf\s+((?:<[^>]+>\s*,?\s*)+)")
_IRI = re.compile(r"<([^>]+)>")
_FM_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n", re.DOTALL)
# SPDX identifiers whose terms let this package redistribute the text and
# derive from it (SG-CONTENT-R002.9). Non-commercial, no-derivatives and
# proprietary terms are absent on purpose.
ALLOWED_LICENSES = frozenset({
    "0BSD", "Apache-2.0", "BSD-2-Clause", "BSD-3-Clause", "CC-BY-3.0",
    "CC-BY-4.0", "CC-BY-SA-3.0", "CC-BY-SA-4.0", "CC0-1.0", "ISC",
    "LicenseRef-Matplotlib", "MIT", "MPL-2.0", "PostgreSQL", "PSF-2.0",
    "Unlicense",
})


def parse_frontmatter(text: str) -> dict:
    m = _FM_RE.match(text)
    if not m:
        return {}
    out: dict = {}
    for line in m.group(1).splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        key, sep, raw = line.partition(":")
        if not sep:
            continue
        val = raw.strip()
        if val.startswith("[") and val.endswith("]"):
            inner = val[1:-1].strip()
            out[key.strip()] = [s.strip().strip("'\"") for s in inner.split(",") if s.strip()]
        else:
            out[key.strip()] = val.strip("'\"")
    return out


def validate_managed(d: Path, fm: dict, md_files: list[Path]) -> list[str]:
    errors: list[str] = []
    if not fm.get("name"):
        errors.append(f"{d.name}: frontmatter missing 'name'")
    elif fm["name"] != d.name:
        errors.append(f"{d.name}: frontmatter name '{fm['name']}' != directory name")
    if not fm.get("description"):
        errors.append(f"{d.name}: frontmatter missing 'description'")
    try:
        data = json.loads((d / "sources.json").read_text(encoding="utf-8"))
    except (ValueError, OSError) as exc:
        return errors + [f"{d.name}: sources.json unreadable: {type(exc).__name__}"]
    if data.get("schema") != SOURCES_SCHEMA:
        errors.append(f"{d.name}: sources.json schema '{data.get('schema')}' != {SOURCES_SCHEMA}")
    if fm.get("skill_type") != "graph":
        errors.append(f"{d.name}: frontmatter 'skill_type' must be 'graph'")
    for field in ("builder_version", "built_at"):
        if not data.get(field):
            errors.append(f"{d.name}: sources.json missing '{field}'")
    for src in data.get("sources", []):
        if src.get("kind") not in SOURCE_KINDS:
            errors.append(f"{d.name}: unknown source kind '{src.get('kind')}'")
    declared = fm.get("file_count")
    if declared not in (None, "") and str(declared) != str(len(md_files)):
        errors.append(f"{d.name}: file_count {declared} != actual {len(md_files)}")
    return errors


def validate_license(d: Path, fm: dict) -> list[str]:
    """SG-CONTENT-R002.9: every graph declares an allowed SPDX licence."""
    declared = fm.get("license")
    if not declared:
        return [f"{d.name}: frontmatter missing 'license' (an SPDX identifier)"]
    if declared not in ALLOWED_LICENSES:
        return [f"{d.name}: license '{declared}' does not allow redistribution in this package"]
    return []


def _is_text(path: Path) -> bool:
    try:
        path.read_bytes().decode("utf-8")
    except UnicodeDecodeError:
        return False
    return True


def validate_flat_reference(d: Path, ref: Path) -> list[str]:
    """A portable ``reference/`` sits exactly one level deep and holds text only.

    SG-CONTENT-R002.8: a PDF or any other binary document is not corpus.
    """
    errors: list[str] = []
    for f in ref.rglob("*"):
        if not f.is_file():
            continue
        if len(f.relative_to(ref).parts) > 1:
            errors.append(f"{d.name}: {f.relative_to(d)} is nested more than one level under reference/")
        if not _is_text(f):
            errors.append(f"{d.name}: {f.relative_to(d)} is not UTF-8 text; the corpus holds text only")
    return errors


def validate_index_paths(d: Path) -> list[str]:
    """Every index.json sections[].path must resolve to an existing file."""
    errors: list[str] = []
    try:
        data = json.loads((d / "index.json").read_text(encoding="utf-8"))
    except (ValueError, OSError) as exc:
        return [f"{d.name}: index.json unreadable: {type(exc).__name__}"]
    for section in data.get("sections", []):
        path = section.get("path")
        if not path or not (d / path).is_file():
            errors.append(f"{d.name}: index.json section path '{path}' does not exist")
    return errors


def validate_sources_paths_and_sha(d: Path) -> list[str]:
    """Every sources.json files[].path must exist and its sha256 must match."""
    errors: list[str] = []
    try:
        data = json.loads((d / "sources.json").read_text(encoding="utf-8"))
    except (ValueError, OSError) as exc:
        return [f"{d.name}: sources.json unreadable: {type(exc).__name__}"]
    for entry in data.get("files", []):
        path = entry.get("path")
        full = d / path if path else None
        if not path or full is None or not full.is_file():
            errors.append(f"{d.name}: sources.json file path '{path}' does not exist")
            continue
        expected_sha = entry.get("sha256")
        if expected_sha:
            actual_sha = "sha256:" + hashlib.sha256(full.read_bytes()).hexdigest()
            if actual_sha != expected_sha:
                errors.append(
                    f"{d.name}: sources.json sha256 mismatch for '{path}' "
                    f"(expected {expected_sha}, got {actual_sha})"
                )
    return errors


def _read_module(path: Path) -> tuple[str | None, dict[str, list[str]], list[str]]:
    """Read one Turtle module in the form the builder writes.

    Returns the ontology IRI, a map of each class IRI to its parent IRIs, and the
    imported ontology IRIs.
    """
    text = path.read_text(encoding="utf-8")
    ontology: str | None = None
    classes: dict[str, list[str]] = {}
    imports = [m for block in re.findall(r"owl:imports\s+((?:<[^>]+>\s*,?\s*)+)", text) for m in _IRI.findall(block)]
    for statement in _STATEMENT_END.split(text.replace("\r\n", "\n") + "\n"):
        lines = [ln for ln in statement.splitlines() if not ln.lstrip().startswith("@prefix")]
        head = _SUBJECT.match("\n".join(lines))
        if head is None:
            continue
        if head.group(2) == "owl:Ontology":
            ontology = head.group(1)
            continue
        parents = [m for block in _SUBCLASS.findall(statement) for m in _IRI.findall(block)]
        classes[head.group(1)] = parents
    return ontology, classes, imports


def _reaches_core(cls: str, classes: dict[str, list[str]], seen: frozenset[str] = frozenset()) -> bool:
    if cls in seen:
        return False
    for parent in classes.get(cls, []):
        if parent.startswith(CORE_BASE + "#") or _reaches_core(parent, classes, seen | {cls}):
            return True
    return False


def validate_ontology_modules(root: Path) -> list[str]:
    """Each ontology module is named by its graph, rolls up to the core and imports nothing."""
    errors: list[str] = []
    modules = root / "ontology"
    if not modules.is_dir():
        return errors
    for path in sorted(modules.glob("*.ttl")):
        try:
            ontology, classes, imports = _read_module(path)
        except (OSError, UnicodeDecodeError) as exc:
            errors.append(f"{path.name}: unreadable: {type(exc).__name__}")
            continue
        expected = f"{MODULE_BASE}/{path.stem}"
        if ontology != expected:
            errors.append(f"{path.name}: ontology IRI '{ontology}' != {expected}")
        if not (root / "skills" / path.stem / "SKILL.md").is_file():
            errors.append(f"{path.name}: no graph named '{path.stem}'")
        for imported in imports:
            errors.append(f"{path.name}: imports '{imported}'; a module imports nothing")
        for cls in classes:
            if not _reaches_core(cls, classes):
                errors.append(f"{path.name}: class '{cls}' has no rdfs:subClassOf path to the core {CORE_BASE}")
    return errors


def validate_manifest_layer(d: Path, root: Path) -> list[str]:
    """``kg_ontology`` is a module file stem or null and ``concepts`` lists the module classes."""
    try:
        data = json.loads((d / "sources.json").read_text(encoding="utf-8"))
    except (ValueError, OSError):
        return []
    layer = data.get("kg_ontology")
    concepts = data.get("concepts") or []
    if layer is None:
        return [f"{d.name}: concepts listed with no kg_ontology"] if concepts else []
    module = root / "ontology" / f"{layer}.ttl"
    if layer != d.name or not module.is_file():
        return [f"{d.name}: kg_ontology '{layer}' is not the module of this graph"]
    _, classes, _ = _read_module(module)
    if set(concepts) != set(classes):
        return [f"{d.name}: concepts do not match the classes of ontology/{module.name}"]
    return []


def main() -> int:
    root = Path.cwd() / "skill_graphs"
    if not root.is_dir():
        print("no skill_graphs/ directory; nothing to validate")
        return 0
    errors: list[str] = []
    managed = 0
    for skill_md in sorted(root.rglob("SKILL.md")):
        d = skill_md.parent
        fm = parse_frontmatter(skill_md.read_text(encoding="utf-8"))
        ref = d / "reference"

        errors.extend(validate_license(d, fm))
        if ref.is_dir():
            errors.extend(validate_flat_reference(d, ref))
        if (d / "index.json").exists():
            errors.extend(validate_index_paths(d))
        if (d / "sources.json").exists():
            errors.extend(validate_sources_paths_and_sha(d))

        if not (d / "sources.json").exists():
            if ref.is_dir():
                errors.append(f"{d.name}: has reference/ and no sources.json")
            continue
        managed += 1
        md_files = sorted(ref.rglob("*.md")) if ref.is_dir() else []
        errors.extend(validate_managed(d, fm, md_files))
        errors.extend(validate_manifest_layer(d, root))
    errors.extend(validate_ontology_modules(root))

    print(f"🧭 skill-graph contract: {managed} managed")
    if errors:
        print("\n❌ Skill-graph contract violations:")
        for i, e in enumerate(errors, 1):
            print(f"  [{i}] {e}")
        return 1
    print("✅ All managed skill-graphs conform to the unified contract.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
