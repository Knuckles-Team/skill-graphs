"""SG-CONTENT: graphs are discovered and enabled by an environment flag."""

from __future__ import annotations

from pathlib import Path

import pytest

from skill_graphs import skill_graph_utilities as util

PKG = Path(util.__file__).resolve().parent


def _flag(name: str) -> str:
    return f"{name.upper().replace('-', '_')}_ENABLE"


@pytest.fixture(autouse=True)
def _no_flags(monkeypatch: pytest.MonkeyPatch) -> None:
    for folder in (PKG / "skills").iterdir():
        monkeypatch.delenv(_flag(folder.name), raising=False)


@pytest.mark.spec("SG-CONTENT-R004.1")
def test_every_graph_is_disabled_by_default() -> None:
    assert util.get_skill_graphs_path() == []


@pytest.mark.spec("SG-CONTENT-R004.2")
@pytest.mark.parametrize("value", ["True", "true", "1", "t", "Y", "yes"])
def test_the_flag_enables_one_graph(
    monkeypatch: pytest.MonkeyPatch, value: str
) -> None:
    monkeypatch.setenv(_flag("pydantic-ai-docs"), value)
    assert util.get_skill_graphs_path() == [
        str((PKG / "skills" / "pydantic-ai-docs").resolve())
    ]


@pytest.mark.spec("SG-CONTENT-R004.2")
@pytest.mark.parametrize("value", ["False", "0", "no", "", "enabled"])
def test_any_other_flag_value_leaves_the_graph_disabled(
    monkeypatch: pytest.MonkeyPatch, value: str
) -> None:
    monkeypatch.setenv(_flag("pydantic-ai-docs"), value)
    assert util.get_skill_graphs_path() == []


@pytest.mark.spec("SG-CONTENT-R004.3")
def test_default_enabled_opens_all_and_an_explicit_flag_wins(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    folders = sorted(p for p in (PKG / "skills").iterdir() if (p / "SKILL.md").exists())
    assert util.get_skill_graphs_path(default_enabled=True) == [
        str(p.resolve()) for p in folders
    ]
    monkeypatch.setenv(_flag("postgres-docs"), "false")
    opened = util.get_skill_graphs_path(default_enabled=True)
    assert len(opened) == len(folders) - 1
    assert not any(p.endswith("/postgres-docs") for p in opened)
    assert util.get_skill_graphs_path("django-docs", default_enabled=True) == [
        str((PKG / "skills" / "django-docs").resolve())
    ]
    assert util.get_skill_graphs_path("no-such-docs", default_enabled=True) == []


@pytest.mark.spec("SG-CONTENT-R004.4")
def test_only_folders_with_a_skill_file_are_graphs(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    root = tmp_path / "skill_graphs"
    (root / "skills" / "b-docs").mkdir(parents=True)
    (root / "skills" / "b-docs" / "SKILL.md").write_text("x", encoding="utf-8")
    (root / "skills" / "a-docs").mkdir()
    (root / "skills" / "a-docs" / "SKILL.md").write_text("x", encoding="utf-8")
    (root / "skills" / "empty-docs").mkdir()
    (root / "skills" / "file.txt").write_text("x", encoding="utf-8")
    monkeypatch.setattr(util, "files", lambda _name: root)
    found = util.get_skill_graphs_path(default_enabled=True)
    assert [Path(p).name for p in found] == ["a-docs", "b-docs"]
    assert all(Path(p).is_absolute() for p in found)


@pytest.mark.spec("SG-CONTENT-R004.4")
def test_a_package_without_a_skills_folder_has_no_graphs(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(util, "files", lambda _name: tmp_path)
    assert util.get_skill_graphs_path(default_enabled=True) == []
