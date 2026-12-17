#!/usr/bin/env python3
"""Regenerate the Bible files of ``jesus-christ-ethiopian-bible-docs`` from Open Ethiopian Bible.

The graph's Bible text is a mirror of the Open Ethiopian Bible
(https://github.com/Knucklessg1/open-ethiopian-bible). Given a local checkout of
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
* regenerates the Bible-texts table of ``reference/provenance.md`` and the
  scripture list of ``SKILL.md``;
* recomputes ``index.json`` and the file list, hashes and stats of
  ``sources.json``, and records the source repository URL and commit there.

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
import re
import subprocess
import sys
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GRAPH = ROOT / "skill_graphs" / "skills" / "jesus-christ-ethiopian-bible-docs"
SOURCE_URL = "https://github.com/Knucklessg1/open-ethiopian-bible"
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
# index.json entries of the files this script writes are always rebuilt
OWNED = (
    "reference/scripture--",
    "reference/canon--ethiopian-canonical-registry.md",
    "reference/provenance.md",
)


def git(checkout: Path, *args: str) -> str:
    return subprocess.run(  # nosec B607 - fixed git invocation on a local path
        ["git", "-C", str(checkout), *args], check=True, capture_output=True, text=True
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

Canon books that still have no English text are listed in
`canon--exclusion-ledger.md`.

Columns: `#` is the position in the source repository's reading order within its
section; `ethiopian_canon` is `included`, `broader-canon` or `outside-canon`; the
text source is quoted from each file's `text_source`.
"""


COVERAGE = """**Coverage**: every Old Testament book of the 54-book scholarly list and all 27 New
Testament books carry an English text. Of the eight broader-canon books, the Didascalia
is carried complete; the Te'ezaz is one of the four books of the Sinodos; the Book of
the Covenant is represented only by a Syriac parallel to its Part 1 (Cooper and
Maclean, 1902), not by a translation of the Ge'ez text. Meqabyan I–III are translated
from the Ge'ez by Audel Rouhi and 4 Baruch from the Greek by Audel Rouhi; these
translations are pending independent review.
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
        anchor = text.index("\n## How the site and tooling were represented")
        text = text[: anchor + 1] + "\n" + section + text[anchor:]
    else:
        end = text.find("\n## ", start + len(PROVENANCE_HEADING))
        text = text[:start] + section + text[end:]
    path.write_text(text, encoding="utf-8")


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
    srcs = [s for s in sources["sources"] if s.get("uri") != SOURCE_URL]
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
    (ref / "canon--ethiopian-canonical-registry.md").write_text(
        render_registry(books, commit), encoding="utf-8"
    )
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
