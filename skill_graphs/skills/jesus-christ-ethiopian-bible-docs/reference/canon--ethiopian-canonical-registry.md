---
title: "The Ethiopian Orthodox canon: registry"
collection: "canon"
kg_card: "canon-registry"
license: "CC0-1.0"
---

# The Ethiopian Orthodox canon: registry

The Bible files of this graph mirror the Open Ethiopian Bible (https://github.com/Knuckles-Team/open-ethiopian-bible, commit
`d832f6dd61ce4b698bed557a14a7684576510fcc`). This registry is generated from the frontmatter of its book files and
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


## Old Testament

| # | Title | canon_book | Section | ethiopian_canon | Text source | Licence | File |
|---|-------|------------|---------|-----------------|-------------|---------|------|
| 1 | The First Book of Moses, Genesis | Genesis | old-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--old-testament--01-genesis.md |
| 2 | The Second Book of Moses, Exodus | Exodus | old-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--old-testament--02-exodus.md |
| 3 | The Third Book of Moses, Leviticus | Leviticus | old-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--old-testament--03-leviticus.md |
| 4 | The Fourth Book of Moses, Numbers | Numbers | old-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--old-testament--04-numbers.md |
| 5 | The Fifth Book of Moses, Deuteronomy | Deuteronomy | old-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--old-testament--05-deuteronomy.md |
| 6 | The Book of Joshua | Joshua | old-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--old-testament--06-joshua.md |
| 7 | The Book of Judges | Judges | old-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--old-testament--07-judges.md |
| 8 | The Book of Ruth | Ruth | old-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--old-testament--08-ruth.md |
| 9 | The First Book of Samuel | 1 Samuel | old-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--old-testament--09-1-samuel.md |
| 10 | The Second Book of Samuel | 2 Samuel | old-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--old-testament--10-2-samuel.md |
| 11 | The First Book of Kings | 1 Kings | old-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--old-testament--11-1-kings.md |
| 12 | The Second Book of Kings | 2 Kings | old-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--old-testament--12-2-kings.md |
| 13 | The First Book of Chronicles | 1 Chronicles | old-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--old-testament--13-1-chronicles.md |
| 14 | The Second Book of Chronicles | 2 Chronicles | old-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--old-testament--14-2-chronicles.md |
| 15 | The Prayer of Manasses | 2 Chronicles | old-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--old-testament--15-prayer-of-manasses.md |
| 16 | The Book of Jubilees, or The Little Genesis | Jubilees | old-testament | included | The Book of Jubilees, translated by R. H. Charles (Oxford: Clarendon Press, 1913) — via pseudepigrapha.com (public domain; published before 1931) | Public domain | scripture--old-testament--16-jubilees.md |
| 17 | The Book of Enoch | 1 Enoch | old-testament | included | The Book of Enoch, translated by R. H. Charles (London: Society for Promoting Christian Knowledge, 1917) — via Project Gutenberg ebook #77935 (public domain in the USA) | Public domain | scripture--old-testament--17-book-of-enoch.md |
| 18 | The Book of Ezra | Ezra | old-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--old-testament--18-ezra.md |
| 19 | The Book of Nehemiah | Nehemiah | old-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--old-testament--19-nehemiah.md |
| 20 | The First Book of Esdras, or Ezra Kali | 1 Esdras (Greek Esdras) | old-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--old-testament--20-1-esdras.md |
| 21 | The Second Book of Esdras, or Ezra Sutu'el | 2 Esdras (4 Ezra) | old-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--old-testament--21-2-esdras.md |
| 22 | The Book of Tobit | Tobit | old-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--old-testament--22-tobit.md |
| 23 | The Book of Judith | Judith | old-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--old-testament--23-judith.md |
| 24 | Esther (Hebrew text) | Esther | old-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--old-testament--24-esther.md |
| 25 | Esther (Greek text, including the Additions) | Esther | old-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--old-testament--25-additions-to-esther.md |
| 26 | The Book of Meqabyan I | 1 Meqabyan | old-testament | included | Translated from the Ge'ez by Audel Rouhi. Ge'ez base: the Beta maṣāḥǝft text (record LIT1819), digitized from printed Ethiopic editions; reference witness manuscript EMML 515 (vHMML 202354). Ancient text, public domain. Pending independent review by a Ge'ez reader. | CC0-1.0 | scripture--old-testament--26-meqabyan-i.md |
| 27 | The Book of Meqabyan II | 2 Meqabyan | old-testament | included | Translated from the Ge'ez by Audel Rouhi. Ge'ez base: the Beta maṣāḥǝft text (record LIT5840), digitized from printed Ethiopic editions; reference witness manuscript EMML 515 (vHMML 202354) (2 Meqabyan 20:1–21:3 checked against EMML 652, vHMML 202935). Ancient text, public domain. Pending independent review by a Ge'ez reader. | CC0-1.0 | scripture--old-testament--27-meqabyan-ii.md |
| 28 | The Book of Meqabyan III | 3 Meqabyan | old-testament | included | Translated from the Ge'ez by Audel Rouhi. Ge'ez base: the Beta maṣāḥǝft text (record LIT5839), digitized from printed Ethiopic editions; reference witness manuscript EMML 515 (vHMML 202354). Ancient text, public domain. Pending independent review by a Ge'ez reader. | CC0-1.0 | scripture--old-testament--28-meqabyan-iii.md |
| 29 | The Book of Job | Job | old-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--old-testament--29-job.md |
| 30 | The Psalms | Psalms | old-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--old-testament--30-psalms.md |
| 31 | Psalm 151 | Psalms | old-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--old-testament--31-psalm-151.md |
| 32 | The Proverbs | Proverbs | old-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--old-testament--32-proverbs.md |
| 33 | The Wisdom of Solomon | Wisdom of Solomon | old-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--old-testament--33-wisdom-of-solomon.md |
| 34 | Ecclesiastes or, The Preacher | Ecclesiastes | old-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--old-testament--34-ecclesiastes.md |
| 35 | The Song of Songs, or Song of Solomon | Song of Songs | old-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--old-testament--35-song-of-songs.md |
| 36 | The Wisdom of Jesus the Son of Sirach, or Ecclesiasticus | Sirach | old-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--old-testament--36-sirach.md |
| 37 | The Book of the Prophet Isaiah | Isaiah | old-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--old-testament--37-isaiah.md |
| 38 | The Book of Jeremiah | Jeremiah | old-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--old-testament--38-jeremiah.md |
| 39 | The Lamentations of Jeremiah | Lamentations | old-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--old-testament--39-lamentations.md |
| 40 | The Book of Baruch | Baruch | old-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--old-testament--40-baruch.md |
| 41 | The Letter of Jeremiah | Letter of Jeremiah | old-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--old-testament--41-letter-of-jeremiah.md |
| 42 | 4 Baruch, or Paralipomena of Jeremiah | 4 Baruch | old-testament | included | Translated from the Greek by Audel Rouhi, from the public-domain Greek text of the Paralipomena of Jeremiah (Longer Version), Penn/CCAT (ccat.sas.upenn.edu/rak/publics/pseudepig/ParJer-Greek.html). Pending independent review. | CC0-1.0 | scripture--old-testament--42-4-baruch.md |
| 43 | The Book of Ezekiel | Ezekiel | old-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--old-testament--43-ezekiel.md |
| 44 | The Book of Daniel | Daniel | old-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--old-testament--44-daniel.md |
| 45 | The Song of the Three Holy Children, or The Prayer of Azariah | Daniel | old-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--old-testament--45-song-of-the-three.md |
| 46 | The History of Susanna | Daniel | old-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--old-testament--46-susanna.md |
| 47 | Bel and the Dragon | Daniel | old-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--old-testament--47-bel-and-the-dragon.md |
| 48 | The Book of Hosea | Hosea | old-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--old-testament--48-hosea.md |
| 49 | The Book of Joel | Joel | old-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--old-testament--49-joel.md |
| 50 | The Book of Amos | Amos | old-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--old-testament--50-amos.md |
| 51 | The Book of Obadiah | Obadiah | old-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--old-testament--51-obadiah.md |
| 52 | The Book of Jonah | Jonah | old-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--old-testament--52-jonah.md |
| 53 | The Book of Micah | Micah | old-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--old-testament--53-micah.md |
| 54 | The Book of Nahum | Nahum | old-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--old-testament--54-nahum.md |
| 55 | The Book of Habakkuk | Habakkuk | old-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--old-testament--55-habakkuk.md |
| 56 | The Book of Zephaniah | Zephaniah | old-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--old-testament--56-zephaniah.md |
| 57 | The Book of Haggai | Haggai | old-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--old-testament--57-haggai.md |
| 58 | The Book of Zechariah | Zechariah | old-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--old-testament--58-zechariah.md |
| 59 | The Book of Malachi | Malachi | old-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--old-testament--59-malachi.md |

## New Testament

| # | Title | canon_book | Section | ethiopian_canon | Text source | Licence | File |
|---|-------|------------|---------|-----------------|-------------|---------|------|
| 1 | The Good News According to Matthew | Matthew | new-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--new-testament--01-matthew.md |
| 2 | The Good News According to Mark | Mark | new-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--new-testament--02-mark.md |
| 3 | The Good News According to Luke | Luke | new-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--new-testament--03-luke.md |
| 4 | The Good News According to John | John | new-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--new-testament--04-john.md |
| 5 | The Acts of the Apostles | Acts | new-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--new-testament--05-acts.md |
| 6 | Paul’s Letter to the Romans | Romans | new-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--new-testament--06-romans.md |
| 7 | Paul’s First Letter to the Corinthians | 1 Corinthians | new-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--new-testament--07-1-corinthians.md |
| 8 | Paul’s Second Letter to the Corinthians | 2 Corinthians | new-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--new-testament--08-2-corinthians.md |
| 9 | Paul’s Letter to the Galatians | Galatians | new-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--new-testament--09-galatians.md |
| 10 | Paul’s Letter to the Ephesians | Ephesians | new-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--new-testament--10-ephesians.md |
| 11 | Paul’s Letter to the Philippians | Philippians | new-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--new-testament--11-philippians.md |
| 12 | Paul’s Letter to the Colossians | Colossians | new-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--new-testament--12-colossians.md |
| 13 | Paul’s First Letter to the Thessalonians | 1 Thessalonians | new-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--new-testament--13-1-thessalonians.md |
| 14 | Paul’s Second Letter to the Thessalonians | 2 Thessalonians | new-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--new-testament--14-2-thessalonians.md |
| 15 | Paul’s First Letter to Timothy | 1 Timothy | new-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--new-testament--15-1-timothy.md |
| 16 | Paul’s Second Letter to Timothy | 2 Timothy | new-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--new-testament--16-2-timothy.md |
| 17 | Paul’s Letter to Titus | Titus | new-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--new-testament--17-titus.md |
| 18 | Paul’s Letter to Philemon | Philemon | new-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--new-testament--18-philemon.md |
| 19 | The Letter to the Hebrews | Hebrews | new-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--new-testament--19-hebrews.md |
| 20 | The Letter from James | James | new-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--new-testament--20-james.md |
| 21 | Peter’s First Letter | 1 Peter | new-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--new-testament--21-1-peter.md |
| 22 | Peter’s Second Letter | 2 Peter | new-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--new-testament--22-2-peter.md |
| 23 | John’s First Letter | 1 John | new-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--new-testament--23-1-john.md |
| 24 | John’s Second Letter | 2 John | new-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--new-testament--24-2-john.md |
| 25 | John’s Third Letter | 3 John | new-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--new-testament--25-3-john.md |
| 26 | The Letter from Jude | Jude | new-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--new-testament--26-jude.md |
| 27 | The Revelation to John | Revelation | new-testament | included | based on the World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense) | Public domain | scripture--new-testament--27-revelation.md |

## Broader canon

| # | Title | canon_book | Section | ethiopian_canon | Text source | Licence | File |
|---|-------|------------|---------|-----------------|-------------|---------|------|
| 1 | Sinodos — Te'ezaz (Book of Canons) | Sinodos (Te'ezaz) | broader-canon | broader-canon | Horner, George William, rev., The Statutes of the Apostles, or Canones Ecclesiastici: Edited with Translation and Collation from Ethiopic and Arabic MSS. (London: Williams & Norgate, 1904), pp. 127–232 'Translation of the Ethiopic Text' — the Te'ezaz (book of canons) of the Sinodos; the other three books of the Sinodos are not included, https://archive.org/details/statutesapostle00unkngoog (public domain) | Public domain | scripture--broader-canon--01-sinodos-teezaz.md |
| 2 | The Testament of Our Lord — Syriac Parallel to the Book of the Covenant (Part 1) | Books of Covenant | broader-canon | broader-canon | Cooper, James, and Arthur John Maclean, trans., The Testament of Our Lord: Translated into English from the Syriac, with Introduction and Notes (Edinburgh: T. & T. Clark; New York: Charles Scribner's Sons, 1902), https://archive.org/details/cu31924029296170 (public domain) | Public domain | scripture--broader-canon--02-book-of-the-covenant-syriac-parallel.md |
| 3 | Didascalia (Didesqelya) — The Ethiopic Didascalia | Didascalia | broader-canon | broader-canon | Harden, J. M. (John Mason), The Ethiopic Didascalia (London: Society for Promoting Christian Knowledge; New York: Macmillan, 1920), https://archive.org/details/cu31924096083336 (Cornell copy; public domain) | Public domain | scripture--broader-canon--03-didascalia.md |

## Supplementary (outside the canon)

| # | Title | canon_book | Section | ethiopian_canon | Text source | Licence | File |
|---|-------|------------|---------|-----------------|-------------|---------|------|
| — | The Second Book of Enoch, or Slavonic Enoch, or The Book of the Secrets of Enoch | — | supplementary | outside-canon | The Book of the Secrets of Enoch (2 Enoch), in The Forgotten Books of Eden, ed. R. H. Platt, Jr. (New York: Alpha Books, 1926) — public domain; extracted verbatim from the archive.org scan (forgotten-books-of-eden-the, djvu OCR text) with a curated OCR-correction pass cross-checked against a second 1926 copy (archive.org bwb_Y0-DTC-326) and the Wikisource transcription | Public domain | scripture--supplementary--01-2-enoch.md |
| — | First Epistle of Clement to the Corinthians | — | supplementary | outside-canon | Ante-Nicene Fathers, vol. 1 (The Apostolic Fathers; edited by Alexander Roberts & James Donaldson; public domain) — text extracted from the CCEL ANF01 text (ccel.org/ccel/s/schaff/anf01) | Public domain | scripture--supplementary--02-1-clement.md |

**Files**: 91 (59 Old Testament, 27 New Testament, 3 broader canon, 2 supplementary).

**Coverage**: every Old Testament book of the 54-book scholarly list and all 27 New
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
