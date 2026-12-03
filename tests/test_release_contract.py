"""SG-CONTENT: the release version is declared once per file and published only by a tag."""

from __future__ import annotations

import configparser
import re
import tomllib
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent


def _pyproject_version() -> str:
    return tomllib.loads((ROOT / "pyproject.toml").read_text())["project"]["version"]


@pytest.mark.spec("SG-CONTENT-R005.1")
def test_the_version_agrees_across_pyproject_bumpversion_and_readme() -> None:
    cfg = configparser.ConfigParser()
    cfg.read(ROOT / ".bumpversion.cfg")
    version = _pyproject_version()
    assert cfg["bumpversion"]["current_version"] == version
    assert {s for s in cfg.sections() if s.startswith("bumpversion:file:")} == {
        "bumpversion:file:pyproject.toml",
        "bumpversion:file:README.md",
    }
    found = re.search(r"^\*Version: (\S+)\*$", (ROOT / "README.md").read_text(), re.M)
    assert found and found.group(1) == version


@pytest.mark.spec("SG-CONTENT-R005.2")
def test_only_a_version_tag_publishes() -> None:
    pipeline = (ROOT / ".github/workflows/pipeline.yml").read_text()
    assert re.search(r"tags:\s*\n\s*- 'v\*'", pipeline)
    assert "branches:" not in pipeline
    assert "require-tag: true" in pipeline
    ci = (ROOT / ".github/workflows/ci.yml").read_text()
    assert "PYPI_API_TOKEN" not in ci
