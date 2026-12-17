---
name: jesus-christ-ethiopian-bible-docs
license: CC0-1.0
skill_type: graph
description: "Skill-graph of the Ethiopian Orthodox 81-book canon in texts whose licence is clear (91 Bible files mirrored from the Open Ethiopian Bible: World English Bible, King James Apocrypha, R. H. Charles 1913 and 1917, Meqabyan I-III and 4 Baruch translated by Audel Rouhi, the broader-canon church orders, and 2 Enoch and 1 Clement outside the canon; gospels dedicated to the public domain, the Church Fathers, ancient witnesses and the Qur'an in the Palmer translation), with a canon registry, an exclusion ledger that says what was removed and why, and five knowledge graphs mined from the scripture and witness texts."
skill_graph_version: 1.0.0
source_types: [web, generated]
source_url: "https://github.com/Knuckles-Team/skill-graphs"
built_at: "2026-12-14T05:34:45Z"
builder_version: "jesus-ethiopian-merge/1.0.0"
file_count: 148
kg_ingested: false
kg_ontology: jesus-christ-ethiopian-bible-docs
index: index.json
categories: [Documentation, Knowledge Base, Reference]
tags: [docs, reference, jesus-christ, ethiopian-orthodox, ethiopian-canonical, 81-book-canon, open-ethiopian-bible, knowledge-graph, biblical-studies]
---

# jesus-christ-ethiopian-bible-docs

> Skill-graph of the Ethiopian Orthodox 81-book canon and the early witnesses to Jesus, limited to text whose licence is clear. What could not be shown free was removed, and `canon--exclusion-ledger.md` says what, why, and what licence would restore it.

**Licence**: the graph's own original text (indexes, registry, ledger, knowledge-graph cards) is CC0-1.0. Every other file keeps the true licence in its own frontmatter: public domain by age, public domain by the translator's dedication, or public domain with the notes recorded there. `reference/provenance.md` lists them per file.

**Bible text source**: the [Open Ethiopian Bible](https://github.com/Knuckles-Team/open-ethiopian-bible), an English Bible following the Ethiopian Orthodox Tewahedo canon, dedicated to the public domain (CC0 1.0). Every `scripture--old-testament--*`, `scripture--new-testament--*`, `scripture--broader-canon--*` and `scripture--supplementary--*` file mirrors one book file of that repository, text unchanged; its frontmatter is copied and `source_repo`, `source_commit` and `source_path` record where it came from. The files are regenerated with `python scripts/sync_open_ethiopian_bible.py <checkout>`, which also rebuilds the canon registry, the Bible sections of `provenance.md`, `index.json` and `sources.json`. Each file's `text_source` names its edition:
- World English Bible (public domain), via the swvincent/BibleInJson dataset (Unlicense): most of the Old Testament and all 27 New Testament books
- King James Version (1769), Apocrypha: Song of the Three, Susanna, Bel and the Dragon. Public domain in the United States; in the United Kingdom the King James text is subject to the Crown letters patent.
- R. H. Charles, *The Book of Jubilees* (Clarendon Press, 1913) and *The Book of Enoch* (SPCK, 1917)
- Meqabyan I-III: new translation by Audel Rouhi from the Ge'ez text published by Beta maṣāḥǝft (an ancient text, public domain); 4 Baruch: new translation by Audel Rouhi from the public-domain Greek text. Both dedicated to the public domain (CC0 1.0).
- Broader canon: the Te'ezaz of the Sinodos (G. W. Horner, 1904), *The Testament of Our Lord* as a Syriac parallel to the Book of the Covenant (Cooper and Maclean, 1902), the Ethiopic Didascalia (J. M. Harden, 1920)
- Supplementary, outside the canon: 2 Enoch from *The Forgotten Books of Eden* (ed. R. H. Platt, New York, 1926; public domain in the United States since 1 January 2022, translation going back to Morfill and Charles, 1896) and the Greek First Epistle of Clement (Ante-Nicene Fathers, vol. 1)

**Canon**: the Ethiopian Orthodox Tewahedo canon has 81 books, counted by scholars as 54 Old Testament and 27 New Testament books, and by the church as 46 Old Testament and 35 New Testament books (the church's New Testament count includes eight church-order books, the *broader canon*). Every Old Testament and New Testament book carries a text here. `canon--ethiopian-canonical-registry.md` lists every Bible file with its canon book, section, canon status and text source, and the canon books that have no English text (Josippon, the Ethiopic Clement, three of the four books of the Sinodos, and the Ge'ez Book of the Covenant).

**Contains**: 148 markdown files.
*Last updated: 2026-12-17*

## 📚 Table of Contents

- 📁 **canon — the Ethiopian Orthodox canon registry and exclusion ledger**
  - [The Ethiopian Orthodox canon: registry](reference/canon--ethiopian-canonical-registry.md)
  - [Exclusion ledger: what this graph does not carry, and what would restore it](reference/canon--exclusion-ledger.md)

- 📁 **scripture — the Open Ethiopian Bible (Old Testament, New Testament, broader canon, supplementary) and the Qur'an surahs**
  - [The First Book of Moses, Genesis](reference/scripture--old-testament--01-genesis.md)
  - [The Second Book of Moses, Exodus](reference/scripture--old-testament--02-exodus.md)
  - [The Third Book of Moses, Leviticus](reference/scripture--old-testament--03-leviticus.md)
  - [The Fourth Book of Moses, Numbers](reference/scripture--old-testament--04-numbers.md)
  - [The Fifth Book of Moses, Deuteronomy](reference/scripture--old-testament--05-deuteronomy.md)
  - [The Book of Joshua](reference/scripture--old-testament--06-joshua.md)
  - [The Book of Judges](reference/scripture--old-testament--07-judges.md)
  - [The Book of Ruth](reference/scripture--old-testament--08-ruth.md)
  - [The First Book of Samuel](reference/scripture--old-testament--09-1-samuel.md)
  - [The Second Book of Samuel](reference/scripture--old-testament--10-2-samuel.md)
  - [The First Book of Kings](reference/scripture--old-testament--11-1-kings.md)
  - [The Second Book of Kings](reference/scripture--old-testament--12-2-kings.md)
  - [The First Book of Chronicles](reference/scripture--old-testament--13-1-chronicles.md)
  - [The Second Book of Chronicles](reference/scripture--old-testament--14-2-chronicles.md)
  - [The Prayer of Manasses](reference/scripture--old-testament--15-prayer-of-manasses.md)
  - [The Book of Jubilees, or The Little Genesis](reference/scripture--old-testament--16-jubilees.md)
  - [The Book of Enoch](reference/scripture--old-testament--17-book-of-enoch.md)
  - [The Book of Ezra](reference/scripture--old-testament--18-ezra.md)
  - [The Book of Nehemiah](reference/scripture--old-testament--19-nehemiah.md)
  - [The First Book of Esdras, or Ezra Kali](reference/scripture--old-testament--20-1-esdras.md)
  - [The Second Book of Esdras, or Ezra Sutu'el](reference/scripture--old-testament--21-2-esdras.md)
  - [The Book of Tobit](reference/scripture--old-testament--22-tobit.md)
  - [The Book of Judith](reference/scripture--old-testament--23-judith.md)
  - [Esther (Hebrew text)](reference/scripture--old-testament--24-esther.md)
  - [Esther (Greek text, including the Additions)](reference/scripture--old-testament--25-additions-to-esther.md)
  - [The Book of Meqabyan I](reference/scripture--old-testament--26-meqabyan-i.md)
  - [The Book of Meqabyan II](reference/scripture--old-testament--27-meqabyan-ii.md)
  - [The Book of Meqabyan III](reference/scripture--old-testament--28-meqabyan-iii.md)
  - [The Book of Job](reference/scripture--old-testament--29-job.md)
  - [The Psalms](reference/scripture--old-testament--30-psalms.md)
  - [Psalm 151](reference/scripture--old-testament--31-psalm-151.md)
  - [The Proverbs](reference/scripture--old-testament--32-proverbs.md)
  - [The Wisdom of Solomon](reference/scripture--old-testament--33-wisdom-of-solomon.md)
  - [Ecclesiastes or, The Preacher](reference/scripture--old-testament--34-ecclesiastes.md)
  - [The Song of Songs, or Song of Solomon](reference/scripture--old-testament--35-song-of-songs.md)
  - [The Wisdom of Jesus the Son of Sirach, or Ecclesiasticus](reference/scripture--old-testament--36-sirach.md)
  - [The Book of the Prophet Isaiah](reference/scripture--old-testament--37-isaiah.md)
  - [The Book of Jeremiah](reference/scripture--old-testament--38-jeremiah.md)
  - [The Lamentations of Jeremiah](reference/scripture--old-testament--39-lamentations.md)
  - [The Book of Baruch](reference/scripture--old-testament--40-baruch.md)
  - [The Letter of Jeremiah](reference/scripture--old-testament--41-letter-of-jeremiah.md)
  - [4 Baruch, or Paralipomena of Jeremiah](reference/scripture--old-testament--42-4-baruch.md)
  - [The Book of Ezekiel](reference/scripture--old-testament--43-ezekiel.md)
  - [The Book of Daniel](reference/scripture--old-testament--44-daniel.md)
  - [The Song of the Three Holy Children, or The Prayer of Azariah](reference/scripture--old-testament--45-song-of-the-three.md)
  - [The History of Susanna](reference/scripture--old-testament--46-susanna.md)
  - [Bel and the Dragon](reference/scripture--old-testament--47-bel-and-the-dragon.md)
  - [The Book of Hosea](reference/scripture--old-testament--48-hosea.md)
  - [The Book of Joel](reference/scripture--old-testament--49-joel.md)
  - [The Book of Amos](reference/scripture--old-testament--50-amos.md)
  - [The Book of Obadiah](reference/scripture--old-testament--51-obadiah.md)
  - [The Book of Jonah](reference/scripture--old-testament--52-jonah.md)
  - [The Book of Micah](reference/scripture--old-testament--53-micah.md)
  - [The Book of Nahum](reference/scripture--old-testament--54-nahum.md)
  - [The Book of Habakkuk](reference/scripture--old-testament--55-habakkuk.md)
  - [The Book of Zephaniah](reference/scripture--old-testament--56-zephaniah.md)
  - [The Book of Haggai](reference/scripture--old-testament--57-haggai.md)
  - [The Book of Zechariah](reference/scripture--old-testament--58-zechariah.md)
  - [The Book of Malachi](reference/scripture--old-testament--59-malachi.md)
  - [The Good News According to Matthew](reference/scripture--new-testament--01-matthew.md)
  - [The Good News According to Mark](reference/scripture--new-testament--02-mark.md)
  - [The Good News According to Luke](reference/scripture--new-testament--03-luke.md)
  - [The Good News According to John](reference/scripture--new-testament--04-john.md)
  - [The Acts of the Apostles](reference/scripture--new-testament--05-acts.md)
  - [Paul’s Letter to the Romans](reference/scripture--new-testament--06-romans.md)
  - [Paul’s First Letter to the Corinthians](reference/scripture--new-testament--07-1-corinthians.md)
  - [Paul’s Second Letter to the Corinthians](reference/scripture--new-testament--08-2-corinthians.md)
  - [Paul’s Letter to the Galatians](reference/scripture--new-testament--09-galatians.md)
  - [Paul’s Letter to the Ephesians](reference/scripture--new-testament--10-ephesians.md)
  - [Paul’s Letter to the Philippians](reference/scripture--new-testament--11-philippians.md)
  - [Paul’s Letter to the Colossians](reference/scripture--new-testament--12-colossians.md)
  - [Paul’s First Letter to the Thessalonians](reference/scripture--new-testament--13-1-thessalonians.md)
  - [Paul’s Second Letter to the Thessalonians](reference/scripture--new-testament--14-2-thessalonians.md)
  - [Paul’s First Letter to Timothy](reference/scripture--new-testament--15-1-timothy.md)
  - [Paul’s Second Letter to Timothy](reference/scripture--new-testament--16-2-timothy.md)
  - [Paul’s Letter to Titus](reference/scripture--new-testament--17-titus.md)
  - [Paul’s Letter to Philemon](reference/scripture--new-testament--18-philemon.md)
  - [The Letter to the Hebrews](reference/scripture--new-testament--19-hebrews.md)
  - [The Letter from James](reference/scripture--new-testament--20-james.md)
  - [Peter’s First Letter](reference/scripture--new-testament--21-1-peter.md)
  - [Peter’s Second Letter](reference/scripture--new-testament--22-2-peter.md)
  - [John’s First Letter](reference/scripture--new-testament--23-1-john.md)
  - [John’s Second Letter](reference/scripture--new-testament--24-2-john.md)
  - [John’s Third Letter](reference/scripture--new-testament--25-3-john.md)
  - [The Letter from Jude](reference/scripture--new-testament--26-jude.md)
  - [The Revelation to John](reference/scripture--new-testament--27-revelation.md)
  - [Sinodos — Te'ezaz (Book of Canons)](reference/scripture--broader-canon--01-sinodos-teezaz.md)
  - [The Testament of Our Lord — Syriac Parallel to the Book of the Covenant (Part 1)](reference/scripture--broader-canon--02-book-of-the-covenant-syriac-parallel.md)
  - [Didascalia (Didesqelya) — The Ethiopic Didascalia](reference/scripture--broader-canon--03-didascalia.md)
  - [The Second Book of Enoch, or Slavonic Enoch, or The Book of the Secrets of Enoch](reference/scripture--supplementary--01-2-enoch.md)
  - [First Epistle of Clement to the Corinthians](reference/scripture--supplementary--02-1-clement.md)
  - [Qur'an, Surah 3 (Al-Imran), Palmer translation (1880)](reference/scripture--quran--surah-03.md)
  - [Qur'an, Surah 4 (An-Nisa), Palmer translation (1880)](reference/scripture--quran--surah-04.md)
  - [Qur'an, Surah 5 (Al-Maidah), Palmer translation (1880)](reference/scripture--quran--surah-05.md)
  - [Qur'an, Surah 19 (Maryam), Palmer translation (1880)](reference/scripture--quran--surah-19.md)

- 📁 **knowledge graphs — mined structure over the scripture and witness texts (genealogy, christological titles, geography, interfaith, ancient witnesses)**
  - [Knowledge graph: the ancient witnesses index](reference/kg--ancient-witnesses.md)
  - [Knowledge graph: christological titles in the New Testament](reference/kg--christological-titles.md)
  - [Knowledge graph: the genealogies of Jesus](reference/kg--genealogy.md)
  - [Knowledge graph: the geography of the Gospels](reference/kg--geography.md)
  - [Knowledge graph: interfaith references to Jesus and John](reference/kg--interfaith.md)

- 📁 **gospels — extracanonical and gnostic gospels**
  - [Extracanonical and Gnostic Texts](reference/gospels--README.md)
  - [Apocryphal Gospels Anf08 Walker 1870](reference/gospels--apocryphal-gospels-anf08-walker-1870.md)
  - [gospels--apocryphal-new-testament-hone-1820.md](reference/gospels--apocryphal-new-testament-hone-1820.md)
  - [Diatessaron Tatian Hogg 1896](reference/gospels--diatessaron-tatian-hogg-1896.md)
  - [The Unknown Gospel: Egerton Papyrus 2](reference/gospels--egerton-gospel.md)
  - [gospels--gnosis-of-the-light-lamplugh-1918.md](reference/gospels--gnosis-of-the-light-lamplugh-1918.md)
  - [gospels--gnostic-crucifixion-mead-1907.md](reference/gospels--gnostic-crucifixion-mead-1907.md)
  - [The Gospel of Judas](reference/gospels--gospel-of-judas.md)
  - [The Gospel of Mary](reference/gospels--gospel-of-mary.md)
  - [The Gospel of Peter](reference/gospels--gospel-of-peter.md)
  - [The Gospel of Philip](reference/gospels--gospel-of-philip.md)
  - [The Gospel of Thomas](reference/gospels--gospel-of-thomas.md)
  - [The Gospel of Truth](reference/gospels--gospel-of-truth.md)
  - [The Infancy Gospel of James](reference/gospels--infancy-gospel-of-james.md)
  - [The Infancy Gospel of Thomas](reference/gospels--infancy-gospel-of-thomas.md)
  - [gospels--pistis-sophia-horner-1924.md](reference/gospels--pistis-sophia-horner-1924.md)
  - [The Gospel of Q](reference/gospels--q-sayings-source.md)
  - [Sayings of Jesus: P.Oxy 5575](reference/gospels--sayings-of-jesus-p-oxy-5575.md)
  - [The Secret Book of James](reference/gospels--secret-book-of-james.md)
  - [The Secret Gospel of Mark](reference/gospels--secret-gospel-of-mark.md)
  - [The Stranger’s Book](reference/gospels--strangers-book.md)

- 📁 **fathers — the Church Fathers (incl. 1 Clement, outside the Ethiopian canon)**
  - [First Epistle of Clement to the Corinthians](reference/fathers--1-clement.md)
  - [Athanasius, Festal Letter 39 (367)](reference/fathers--athanasius-festal-39.md)
  - [The Didache (Teaching of the Twelve Apostles)](reference/fathers--didache.md)
  - [Eusebius, Church History, Book I](reference/fathers--eusebius-he-1.md)
  - [Eusebius, Church History, Book III](reference/fathers--eusebius-he-3.md)
  - [Eusebius, Church History, Book IV](reference/fathers--eusebius-he-4.md)
  - [Eusebius, Church History, Book V](reference/fathers--eusebius-he-5.md)
  - [Hippolytus, Refutation of All Heresies, Book IX](reference/fathers--hippolytus-refutation-9.md)
  - [Epistle of Ignatius to the Smyrnaeans](reference/fathers--ignatius-smyrnaeans.md)
  - [Irenaeus, Against Heresies, Book I](reference/fathers--irenaeus-ah-1.md)
  - [Irenaeus, Against Heresies, Book III](reference/fathers--irenaeus-ah-3.md)
  - [The First Apology of Justin Martyr](reference/fathers--justin-first-apology.md)
  - [Origen, Against Celsus, Book I](reference/fathers--origen-contra-celsum-1.md)
  - [Fragments of Papias](reference/fathers--papias-fragments.md)

- 📁 **witnesses — ancient witnesses (Josephus, Tacitus, Suetonius, Mara bar Serapion, Lucian, Africanus)**
  - [Josephus, Antiquities of the Jews, Book 18](reference/witnesses--josephus-antiquities-18.md)
  - [Josephus, Antiquities of the Jews, Book 20](reference/witnesses--josephus-antiquities-20.md)
  - [Lucian, The Passing of Peregrinus (The Death of Peregrine)](reference/witnesses--lucan-peregrinus.md)
  - [The Letter of Mara bar Serapion to his son](reference/witnesses--mara-bar-serapion.md)
  - [Suetonius, Life of Claudius 25](reference/witnesses--suetonius-claudius-25.md)
  - [Tacitus, Annals 15.44](reference/witnesses--tacitus-annals-15-44.md)
  - [Julius Africanus, Extant Fragments of the Chronography (incl. Thallus & Phlegon notices)](reference/witnesses--thallus-phlegon-fragments.md)

- 📁 **legal — Roman legal documents**
  - [Eusebius, Church History 4.9 — Hadrian's Rescript to Minucius Fundanus](reference/legal--hadrian-rescript-minucius-fundanus.md)
  - [Pliny the Younger, Letters 10.96-97 (with Trajan's rescript)](reference/legal--pliny-trajan-letters-10-96-97.md)

- 📁 **modern — modern devotional and apologetics claims, cited for completeness (not ancient evidence)**
  - [Our Lady of Guadalupe: the tilma claim in modern apologetics (Truthly video)](reference/modern--guadalupe-tilma-claim.md)

- 📁 **provenance — per-file licence register**
  - [Provenance](reference/provenance.md)
