#!/usr/bin/env python3
"""Regenerate the Bible files of ``jesus-christ-ethiopian-bible-docs`` from Open Ethiopian Bible.

The graph's Bible text is a mirror of the Open Ethiopian Bible
(https://github.com/Knuckles-Team/open-ethiopian-bible). Given a local checkout of
that repository, this script:

* writes one ``reference/scripture--<section>--<file>.md`` per book under the
  checkout's ``books/<section>/`` (sections ``old-testament``, ``new-testament``,
  ``broader-canon`` and ``supplementary``): the source frontmatter is copied
  line for line, ``collection``, ``source_repo``, ``source_commit`` and
  ``source_path`` are added, and the body is copied unchanged;
* deletes every other ``scripture--<section>--*.md`` file of those sections
  (other scripture files, such as the Qur'an surahs, are left alone);
* regenerates ``reference/canon--ethiopian-canonical-registry.md`` from the
  books' frontmatter;
* regenerates the Bible-texts section of ``reference/provenance.md`` and the
  rows of its file register for the files written here, and the scripture list
  and file count of ``SKILL.md``;
* recomputes ``index.json`` and the file list, hashes and stats of
  ``sources.json``, and records the source repository URL and commit there
  (replacing the datasets the Bible files were previously built from).

The output depends only on the checkout's commit, so running it twice gives the
same files. The ``books/`` tree must be clean (committed) in the checkout.

Usage::

    python scripts/sync_open_ethiopian_bible.py /path/to/open-ethiopian-bible

Self-contained (standard library only).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GRAPH = ROOT / "skill_graphs" / "skills" / "jesus-christ-ethiopian-bible-docs"
SOURCE_URL = "https://github.com/Knuckles-Team/open-ethiopian-bible"
SECTIONS = ("old-testament", "new-testament", "broader-canon", "supplementary")
SECTION_NAMES = {
    "old-testament": "Old Testament",
    "new-testament": "New Testament",
    "broader-canon": "Broader canon",
    "supplementary": "Supplementary (outside the canon)",
}
_FM = re.compile(r"\A---\n(.*?)\n---\n", re.DOTALL)
_HEADING = re.compile(r"^#{1,3} (.+)$", re.MULTILINE)
_MAX_HEADINGS = 12
# sources.json entries for the datasets the Bible files were built from before
# they mirrored the Open Ethiopian Bible; superseded by the SOURCE_URL entry
SUPERSEDED_SOURCES = (
    "https://github.com/swvincent/BibleInJson",
    "https://www.pseudepigrapha.com/jubilees/",
)
REGISTRY = "canon--ethiopian-canonical-registry.md"
# index.json entries of the files this script writes are always rebuilt
OWNED = (
    "reference/scripture--",
    f"reference/{REGISTRY}",
    "reference/provenance.md",
)


def local_git_env() -> dict[str, str]:
    """The environment without git's own variables: in a git hook they name another repository."""
    return {
        key: value for key, value in os.environ.items() if not key.startswith("GIT_")
    }


def git(checkout: Path, *args: str) -> str:
    return subprocess.run(  # nosec B607 - fixed git invocation on a local path
        ["git", "-C", str(checkout), *args],
        env=local_git_env(),
        check=True,
        capture_output=True,
        text=True,
    ).stdout.strip()


@dataclass(frozen=True)
class Book:
    section: str
    source_path: str
    target: str
    lines: list[str]
    values: dict[str, object]
    body: str
    source_sha256: str


def frontmatter(text: str) -> tuple[list[str], dict[str, object], str]:
    """Return the frontmatter lines, their parsed values and the body."""
    m = _FM.match(text)
    if not m:
        raise ValueError("no frontmatter")
    lines = m.group(1).split("\n")
    values: dict[str, object] = {}
    for line in lines:
        key, _, raw = line.partition(":")
        raw = raw.strip()
        if raw == "null":
            values[key.strip()] = None
        elif raw and raw[0] in '"-0123456789':
            values[key.strip()] = json.loads(raw)
        else:
            values[key.strip()] = raw
    return lines, values, text[m.end() :]


def read_books(checkout: Path) -> list[Book]:
    books = []
    for section in SECTIONS:
        for path in sorted((checkout / "books" / section).glob("*.md")):
            raw = path.read_bytes()
            lines, values, body = frontmatter(raw.decode("utf-8"))
            if values.get("canonical_section") != section:
                raise ValueError(f"{path}: canonical_section is not {section}")
            books.append(
                Book(
                    section=section,
                    source_path=f"books/{section}/{path.name}",
                    target=f"scripture--{section}--{path.name}",
                    lines=lines,
                    values=values,
                    body=body,
                    source_sha256=hashlib.sha256(raw).hexdigest(),
                )
            )
    return books


def render_book(book: Book, commit: str) -> str:
    lines = list(book.lines)
    lines.insert(1, 'collection: "scripture"')
    lines += [
        f'source_repo: "{SOURCE_URL}"',
        f'source_commit: "{commit}"',
        f'source_path: "{book.source_path}"',
    ]
    return "---\n" + "\n".join(lines) + "\n---\n" + book.body


def cell(value: object) -> str:
    return "—" if value is None else str(value).replace("|", "\\|")


REGISTRY_HEAD = """---
title: "The Ethiopian Orthodox canon: registry"
collection: "canon"
kg_card: "canon-registry"
license: "CC0-1.0"
---

# The Ethiopian Orthodox canon: registry

The Bible files of this graph mirror the Open Ethiopian Bible ({url}, commit
`{commit}`). This registry is generated from the frontmatter of its book files and
follows its `CANON.md`.

## The canon: 81 books

The Ethiopian Orthodox Tewahedo Church uses an 81-book Bible. The same 81 books are
counted in two ways:

- **Scholarly breakdown:** 54 Old Testament books and 27 New Testament books.
- **The church's traditional count:** 46 Old Testament books and 35 New Testament
  books. This count takes 1–2 Samuel and 1–2 Kings each as one book, and its New
  Testament includes eight church-order books (the four books of the Sinodos, the two
  Books of the Covenant, the Ethiopic Clement and the Didascalia), which scholarly
  lists call the *broader canon*.

Lists and orderings vary between sources. The order below is the source repository's
reading order, not a claim about the church's official order. Several canonical books
are carried in more than one file (`canon_book` names the canonical book): the Prayer
of Manasses belongs to 2 Chronicles; Psalm 151 to Psalms; the Song of the Three,
Susanna and Bel and the Dragon to Daniel; both forms of Esther are carried. The
church divides Proverbs into two books, Messale (chapters 1–24) and Tagsas (chapters
25–31); one file carries both.
2 Enoch and the Greek First Epistle of Clement are **not** part of the Ethiopian
canon; they are listed separately as supplementary. The Ethiopic Clement
(*Qälēmentos*) of the broader canon is a different work from the Greek 1 Clement.

Canon books that still have no English text are listed at the end of this
registry. What the graph has removed for licence reasons is listed in
`canon--exclusion-ledger.md`.

Columns: `#` is the position in the source repository's reading order within its
section; `ethiopian_canon` is `included`, `broader-canon` or `outside-canon`; the
text source is quoted from each file's `text_source`.
"""


COVERAGE = """**Coverage**: every Old Testament book of the 54-book scholarly list and all 27 New
Testament books carry an English text. Of the eight broader-canon books, the Didascalia
is carried complete; the Te'ezaz is one of the four books of the Sinodos; the Book of
the Covenant is represented only by a Syriac parallel to its Part 1 (Cooper and
Maclean, 1902), not by a translation of the Ge'ez text.

**Meqabyan, 4 Baruch and 2 Enoch**: Meqabyan I–III are new translations by Audel
Rouhi from the Ge'ez text published by Beta maṣāḥǝft (an ancient text, public
domain); 4 Baruch is a new translation by Audel Rouhi from the public-domain Greek
text. Both are dedicated to the public domain under CC0 1.0 and are pending
independent review. 2 Enoch is the text of *The Forgotten Books of Eden* (ed. R. H.
Platt, New York, 1926); a work published in the United States in 1926 entered the
public domain there on 1 January 2022, and its translation goes back to Morfill and
Charles (1896), also public domain.

## Canon books without an English text

Neither this graph nor the Open Ethiopian Bible carries an English text of these
canon books; no public-domain English translation of them is known.

| Book | Part of the canon | Status | What is carried instead |
|------|-------------------|--------|-------------------------|
| Josippon | often listed with the broader canon (counted in the Old Testament) | no public-domain English translation known | nothing |
| Ethiopic Clement (*Qälēmentos*) | broader canon (New Testament count) | no public-domain English translation known | nothing; the Greek First Epistle of Clement is a different work and is carried only as a supplementary text outside the canon (`scripture--supplementary--02-1-clement.md`) |
| Sinodos: Ser'ata Seyon | broader canon, one of the four books of the Sinodos | no public-domain English translation located | nothing |
| Sinodos: Gessew | broader canon, one of the four books of the Sinodos | no public-domain English translation; the only 19th-century edition (Fell, 1871) is in Latin | nothing |
| Sinodos: Abtelis | broader canon, one of the four books of the Sinodos | no published translation known (unpublished as of Cowley, 1974) | nothing |
| Book of the Covenant (Mäṣafä Kidan), Ge'ez text | broader canon (two books) | no public-domain English translation; the critical editions (Beylot 1984 for Part 1; Guerrier and Grébaut 1913 for Part 2) are in French and under copyright | *The Testament of Our Lord* (Cooper and Maclean, 1902), an English translation of the Syriac Testamentum Domini, carried as a parallel to Part 1 only (`scripture--broader-canon--02-book-of-the-covenant-syriac-parallel.md`); it is not a translation of the Ge'ez text and does not include Part 2 |
"""


def render_registry(books: list[Book], commit: str) -> str:
    out = [REGISTRY_HEAD.format(url=SOURCE_URL, commit=commit)]
    for section in SECTIONS:
        out.append(f"\n## {SECTION_NAMES[section]}\n")
        out.append(
            "| # | Title | canon_book | Section | ethiopian_canon | Text source | Licence | File |"
        )
        out.append(
            "|---|-------|------------|---------|-----------------|-------------|---------|------|"
        )
        for book in (b for b in books if b.section == section):
            v = book.values
            assert isinstance(v, dict)
            order = v.get("ethiopian_canon_order")
            out.append(
                f"| {cell(order)} | {cell(v['title'])} | {cell(v.get('canon_book'))} | {section} "
                f"| {cell(v['ethiopian_canon'])} | {cell(v['text_source'])} "
                f"| {cell(v['license'])} | {book.target} |"
            )
    per_section = {s: sum(b.section == s for b in books) for s in SECTIONS}
    out.append(
        f"\n**Files**: {len(books)} ({per_section['old-testament']} Old Testament, "
        f"{per_section['new-testament']} New Testament, {per_section['broader-canon']} broader canon, "
        f"{per_section['supplementary']} supplementary).\n"
    )
    out.append(COVERAGE)
    return "\n".join(out)


PROVENANCE_HEADING = "## Bible texts: Open Ethiopian Bible"


def render_provenance_section(
    books: list[Book], commit: str, sizes: dict[str, int]
) -> str:
    rows = [
        PROVENANCE_HEADING,
        "",
        f"The Bible files are regenerated from [{SOURCE_URL}]({SOURCE_URL}) at commit "
        f"[`{commit[:12]}`]({SOURCE_URL}/tree/{commit}) by "
        "`python scripts/sync_open_ethiopian_bible.py <checkout>`. Each file's frontmatter is the "
        "source file's frontmatter plus `collection`, `source_repo`, `source_commit` and "
        "`source_path`; the text is unchanged. The source repository is dedicated to the "
        "public domain (CC0 1.0); each book's `text_source` names its edition.",
        "",
        "| This graph | Source path | Source blob | Source sha256 | Bytes here | Notes |",
        "|---|---|---|---|---|---|",
    ]
    for book in books:
        target = f"reference/{book.target}"
        rows.append(
            f"| {target} | {book.source_path} | {SOURCE_URL}/blob/{commit}/{book.source_path} "
            f"| sha256:{book.source_sha256} | {sizes[target]} | {book.values['license']} |"
        )
    return "\n".join(rows) + "\n"


REGISTER_HEADING = "## File register"
_REGISTER_ROW = re.compile(r"^\| ([^ |]+\.md) \|")


def update_register(text: str, books: list[Book]) -> str:
    """Rewrite the file-register rows of the files this script writes."""
    start = text.index(REGISTER_HEADING)
    end = text.find("\n## ", start + len(REGISTER_HEADING))
    end = len(text) if end == -1 else end + 1
    lines = text[start:end].splitlines(keepends=True)
    owned = {
        b.target: f"| {b.target} | {cell(b.values['license'])} | {cell(b.values['text_source'])} |\n"
        for b in books
    }
    owned[REGISTRY] = f"| {REGISTRY} | CC0-1.0 | - |\n"
    head: list[str] = []
    rows: dict[str, str] = {}
    tail: list[str] = []
    for line in lines:
        m = _REGISTER_ROW.match(line)
        if m and m.group(1) != "File":
            rows[m.group(1)] = line
        elif rows:
            tail.append(line)
        else:
            head.append(line)
    rows = {
        name: row
        for name, row in rows.items()
        if not (name.startswith("scripture--") and name.split("--")[1] in SECTIONS)
    }
    rows.update(owned)
    body = "".join(rows[name] for name in sorted(rows))
    return text[:start] + "".join(head) + body + "".join(tail) + text[end:]


def update_provenance(books: list[Book], commit: str) -> None:
    path = GRAPH / "reference" / "provenance.md"
    text = path.read_text(encoding="utf-8")
    sizes = {
        f"reference/{b.target}": len((GRAPH / "reference" / b.target).read_bytes())
        for b in books
    }
    section = render_provenance_section(books, commit, sizes)
    start = text.find(PROVENANCE_HEADING)
    if start == -1:
        anchor = text.index("\n" + REGISTER_HEADING)
        text = text[: anchor + 1] + section + text[anchor:]
    else:
        end = text.find("\n## ", start + len(PROVENANCE_HEADING))
        text = text[:start] + section + text[end:]
    path.write_text(update_register(text, books), encoding="utf-8")


def update_skill_md(books: list[Book], count: int) -> None:
    path = GRAPH / "SKILL.md"
    text = path.read_text(encoding="utf-8")
    m = re.search(r"^- 📁 \*\*scripture[^\n]*\n((?:  - [^\n]*\n)+)", text, re.MULTILINE)
    if not m:
        raise ValueError("SKILL.md: scripture section not found")
    others = [
        ln
        for ln in m.group(1).splitlines(keepends=True)
        if "](reference/scripture--quran--" in ln
    ]
    bible = [f"  - [{b.values['title']}](reference/{b.target})\n" for b in books]
    text = text[: m.start(1)] + "".join(bible + others) + text[m.end(1) :]
    text = re.sub(
        r"^file_count: \d+$", f"file_count: {count}", text, count=1, flags=re.MULTILINE
    )
    text = re.sub(
        r"\*\*Contains\*\*: \d+ markdown files\.",
        f"**Contains**: {count} markdown files.",
        text,
    )
    path.write_text(text, encoding="utf-8")


def section_entry(rel: str, data: bytes) -> dict[str, object]:
    text = data.decode("utf-8")
    m = _FM.match(text)
    body = text[m.end() :] if m else text
    title_m = re.search(r'^title: "(.*)"$', m.group(1), re.MULTILINE) if m else None
    headings = [h.strip() for h in _HEADING.findall(body)][:_MAX_HEADINGS]
    title = (
        title_m.group(1) if title_m else (headings[0] if headings else Path(rel).stem)
    )
    name = Path(rel).stem
    return {
        "path": rel,
        "title": title,
        "group": name.split("--")[0] if "--" in name else name,
        "bytes": len(data),
        "headings": headings,
    }


def update_manifests(books: list[Book], commit: str, committed_at: str) -> int:
    ref = GRAPH / "reference"
    files = sorted(p for p in ref.iterdir() if p.is_file())
    payload = {f"reference/{p.name}": p.read_bytes() for p in files}

    index_path = GRAPH / "index.json"
    index = json.loads(index_path.read_text(encoding="utf-8"))
    old: dict[str, dict[str, object]] = {s["path"]: s for s in index["sections"]}
    sections: list[dict[str, object]] = []
    for rel, data in payload.items():
        prev = old.get(rel)
        if prev is None or prev["bytes"] != len(data) or rel.startswith(OWNED):
            prev = section_entry(rel, data)
        sections.append(prev)
    groups: dict[str, int] = {}
    for s in sections:
        groups[str(s["group"])] = groups.get(str(s["group"]), 0) + 1
    index["file_count"] = len(sections)
    index["groups"] = dict(sorted(groups.items()))
    index["sections"] = sections
    index_path.write_text(json.dumps(index, indent=2) + "\n", encoding="utf-8")

    sources_path = GRAPH / "sources.json"
    sources = json.loads(sources_path.read_text(encoding="utf-8"))
    entry = {
        "kind": "web",
        "uri": SOURCE_URL,
        "options": {
            "commit": commit,
            "paths": "books/" + "/**, books/".join(SECTIONS) + "/**",
            "licence": "CC0-1.0 (repository); every source text public domain, see each file's text_source",
            "regenerate": "python scripts/sync_open_ethiopian_bible.py <checkout>",
        },
        "extractor": "git-checkout+frontmatter-copy",
        "fetched_at": committed_at,
        "doc_count": len(books),
    }
    srcs = [
        s
        for s in sources["sources"]
        if s.get("uri") != SOURCE_URL and s.get("uri") not in SUPERSEDED_SOURCES
    ]
    sources["sources"] = [srcs[0], entry, *srcs[1:]] if srcs else [entry]
    sources["files"] = [
        {
            "path": rel,
            "sha256": "sha256:" + hashlib.sha256(data).hexdigest(),
            "bytes": len(data),
        }
        for rel, data in payload.items()
    ]
    sources["stats"] = {
        "file_count": len(payload),
        "source_count": len(sources["sources"]),
        "total_bytes": sum(len(d) for d in payload.values()),
    }
    sources_path.write_text(json.dumps(sources, indent=2) + "\n", encoding="utf-8")
    return len(payload)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument(
        "checkout", type=Path, help="local checkout of open-ethiopian-bible"
    )
    args = parser.parse_args()
    checkout: Path = args.checkout.resolve()
    if git(checkout, "status", "--porcelain", "--", "books"):
        print(
            f"{checkout}: books/ has uncommitted changes; commit them first",
            file=sys.stderr,
        )
        return 1
    commit = git(checkout, "rev-parse", "HEAD")
    committed_at = datetime.fromtimestamp(
        int(git(checkout, "show", "-s", "--format=%ct", "HEAD")), timezone.utc
    ).strftime("%Y-%m-%dT%H:%M:%SZ")
    books = read_books(checkout)

    ref = GRAPH / "reference"
    wanted = {b.target for b in books}
    for path in sorted(ref.glob("scripture--*.md")):
        if path.name.split("--")[1] in SECTIONS and path.name not in wanted:
            path.unlink()
    for book in books:
        (ref / book.target).write_text(render_book(book, commit), encoding="utf-8")
    (ref / REGISTRY).write_text(render_registry(books, commit), encoding="utf-8")
    update_provenance(books, commit)
    count = len([p for p in ref.iterdir() if p.is_file()])
    update_skill_md(books, count)
    update_manifests(books, commit, committed_at)
    print(
        f"{len(books)} Bible files from {SOURCE_URL} at {commit}; {count} reference files"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
