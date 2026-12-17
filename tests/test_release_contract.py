"""SG-CONTENT: the release version is declared once and published only by a tag."""

from __future__ import annotations

import re
import tomllib
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent


def _pyproject_version() -> str:
    return tomllib.loads((ROOT / "pyproject.toml").read_text())["project"]["version"]


@pytest.mark.spec("SG-CONTENT-R005.1")
def test_the_version_agrees_between_pyproject_and_the_lock() -> None:
    lock = tomllib.loads((ROOT / "uv.lock").read_text())
    own = [p for p in lock["package"] if p["name"] == "skill-graphs"]
    assert len(own) == 1
    assert own[0]["version"] == _pyproject_version()


@pytest.mark.spec("SG-CONTENT-R005.2")
def test_only_a_version_tag_publishes() -> None:
    pipeline = (ROOT / ".github/workflows/pipeline.yml").read_text()
    assert re.search(r"tags:\s*\n\s*- 'v\*'", pipeline)
    assert "branches:" not in pipeline
    assert "require-tag: true" in pipeline
    ci = (ROOT / ".github/workflows/ci.yml").read_text()
    assert "PYPI_API_TOKEN" not in ci
