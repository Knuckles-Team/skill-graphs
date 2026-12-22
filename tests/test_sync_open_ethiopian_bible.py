"""Tests for scripts/sync_open_ethiopian_bible.py (the Bible mirror of the jesus graph)."""

from __future__ import annotations

import importlib.util
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

_SCRIPT = (
    Path(__file__).resolve().parents[1] / "scripts" / "sync_open_ethiopian_bible.py"
)
_spec = importlib.util.spec_from_file_location("sync_open_ethiopian_bible", _SCRIPT)
assert _spec is not None and _spec.loader is not None
sync = importlib.util.module_from_spec(_spec)
sys.modules[_spec.name] = sync  # dataclasses look the module up
_spec.loader.exec_module(sync)

_BOOK = """---
title: "{title}"
canon_book: "{title}"
canonical_section: "{section}"
ethiopian_canon_order: 1
ethiopian_canon: "included"
text_source: "Test source"
license: "Public domain"
chapters: 1
words: 3
note: "test"
---
# {title}

## Chapter 1

**1** In the beginning.
"""


def _git(cwd: Path, *args: str) -> None:
    # A git hook sets GIT_DIR: without this, the test would write to the real repository.
    subprocess.run(
        ["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", *args],
        cwd=cwd,
        env=sync.local_git_env(),
        check=True,
        capture_output=True,
    )


@pytest.fixture()
def env(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> tuple[Path, Path]:
    checkout = tmp_path / "bible"
    for section, name, title in [
        ("old-testament", "01-genesis.md", "Genesis"),
        ("new-testament", "01-matthew.md", "Matthew"),
        ("broader-canon", "01-didascalia.md", "Didascalia"),
        ("supplementary", "01-2-enoch.md", "2 Enoch"),
    ]:
        d = checkout / "books" / section
        d.mkdir(parents=True)
        (d / name).write_text(_BOOK.format(title=title, section=section), "utf-8")
    _git(checkout, "init", "-q")
    _git(checkout, "add", "-A")
    _git(checkout, "commit", "-q", "-m", "books")
    graph = tmp_path / "graph"
    shutil.copytree(sync.GRAPH, graph)
    (graph / "reference" / "scripture--old-testament--99-stale.md").write_text(
        "stale", "utf-8"
    )
    monkeypatch.setattr(sync, "GRAPH", graph)
    return checkout, graph


def _run(checkout: Path, monkeypatch: pytest.MonkeyPatch) -> int:
    monkeypatch.setattr(sys, "argv", ["sync", str(checkout)])
    return int(sync.main())


def test_mirrors_books_verbatim_and_is_idempotent(
    env: tuple[Path, Path], monkeypatch: pytest.MonkeyPatch
) -> None:
    checkout, graph = env
    ref = graph / "reference"
    quran_before = sorted(p.name for p in ref.glob("scripture--quran--*"))
    assert _run(checkout, monkeypatch) == 0

    mirrored = ref / "scripture--old-testament--01-genesis.md"
    source = (checkout / "books" / "old-testament" / "01-genesis.md").read_text("utf-8")
    text = mirrored.read_text("utf-8")
    assert text.endswith(source.split("---\n", 2)[2])
    assert 'source_path: "books/old-testament/01-genesis.md"' in text
    assert "source_commit:" in text
    assert not (ref / "scripture--old-testament--99-stale.md").exists()
    assert sorted(p.name for p in ref.glob("scripture--quran--*")) == quran_before
    assert len(list(ref.glob("scripture--old-testament--*"))) == 1

    snapshot = {p.name: p.read_bytes() for p in graph.rglob("*") if p.is_file()}
    assert _run(checkout, monkeypatch) == 0
    assert {p.name: p.read_bytes() for p in graph.rglob("*") if p.is_file()} == snapshot


def test_refuses_uncommitted_books(
    env: tuple[Path, Path], monkeypatch: pytest.MonkeyPatch
) -> None:
    checkout, _ = env
    (checkout / "books" / "old-testament" / "01-genesis.md").write_text("x", "utf-8")
    assert _run(checkout, monkeypatch) == 1
