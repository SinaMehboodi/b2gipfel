# B2-Gipfel – Project handover for an AI assistant

> **How to use this file:** Read it completely before touching anything. It describes what the app is, how the code and data are built, how every type of update is done, and which rules must never be broken. The owner is **Sina** (physics PhD student, intensive German course B2, Berlin). Sina sends material (daily course PDFs, photos of practice exams, screenshots) and asks for changes. **Answer Sina in Persian (Farsi)**, in simple words. The app content itself stays **German**.

---

## 1. What the app is

**B2-Gipfel** is a free, offline-capable web app (PWA) for Sina's intensive German course (B1+ → B2, exam: telc Deutsch-Test für den Beruf B2). It runs on iPhone from the home screen.

- Live site: https://sinamehboodi.github.io/b2gipfel/
- Repo: `sinamehboodi/b2gipfel` (branch `main`, GitHub Pages serves the repo root)
- Also mirrored as a private Claude artifact (only Claude can publish there – ignore if you are not Claude).

### Main tabs (bottom navigation)
| Tab | Content |
|---|---|
| **Wortschatz** | Flashcards from the daily course protocols ("Unterricht 1 … 36"), B1+ course, and "Meine Wörter" (user's own cards). Selection bar B2-Kurs / B1+ Kurs / Meine Wörter. |
| **Linie B2** | Flashcards from the textbook *Linie B2* (Kapitel 1–4) and *Linie 1 Beruf B1/B2* (B1+, Kapitel 1–4). Own words/definitions, not copied from the book. |
| **▶ (center)** | Starts "Smarte Wiederholung" (spaced repetition). |
| **Grammatik** | Grammar topics from the protocols (tables, formulas, examples, drills) + "Allgemeine Grammatik" (Deklination tables, `data/allgemein.html`). Newest topic first. |
| **Prüfung** | Schreiben (E-Mail, Forumsbeitrag), Kurzvortrag (with timer), Modelltests (vocabulary per exam part). |

Other features: profile (daily goal, streak, statistics, optional translations EN/UK/EL/FR/FA on card backs, toggles for Audio/Transkript), search across all words, LEO dictionary link and text-to-speech per card, star/mark, own notes per card, word decomposition ("Wortzerlegung"), audio player + transcript reader for exam listening files **stored only on the user's device (IndexedDB)**, backup/restore of progress.

Card status = border colour only (red "Weiß ich nicht", orange "Unsicher", green "Kann ich"). Review uses Anki-style growing intervals.

---

## 2. Code & files

Everything is static. **No build step.**

```
index.html          ← the whole app (HTML + CSS + JS in one file, ~275 KB). JS is inside an IIFE.
sw.js               ← service worker, cache name `karteikasten-vN` (N = build number)
manifest.json, icon-*.png, flags/*.svg
data/words.json     ← course protocol cards (Unterricht), B1+ lessons, ordered newest first per level
data/buch.json      ← Linie B2 + B1+ textbook chapters
data/grammatik.json ← grammar topics {id,title,sub,src,blocks[],drill[]}
data/allgemein.html ← "Allgemeine Grammatik" (Deklination etc.)
data/schreiben.json ← {email:{title,src,task,lesen,formen,steps,models[],pannen[]}, forum:{…,themen[],models[]}}
data/kurzvortrag.json ← {topics:[{id,title,src,task,parts[{title,sec,…}],…}]}
data/modelltests.json ← {tests:[{id:'m1'…'m4',title,sub,sections:[{id,title,emo,parts:[{id,title,words[],solve?}]}]}]}
data/zer.json       ← word decomposition per normalized headword {p,s,ex,fam,f[],syn[],ant[],w?}
data/tr/{en,uk,el,fr,fa}.json ← translations per normalized headword
data/verbs.json
lib/pdf.min.mjs, lib/pdf.worker.min.mjs ← pdf.js for the transcript reader
tools/              ← Python builder scripts (see §5)
CHANGELOG.md        ← every release, newest first
```

### Text markers inside the data (important!)
Strings use private-use Unicode characters for colours:
- ` … ` = **AKK** (red), ` … ` = **DAT** (green), ` … ` = **GEN** (purple), ` … ` = **Redemittel** (yellow)
- ` … ` = **bold**

In builder scripts you write `[A:…]`, `[D:…]`, `[G:…]`, `[R:…]` and `**…**`; `tools/lib27.py → M()/deep()` converts them. In a front like `sich vorbereiten auf + AKK` the app turns `+ AKK/DAT/GEN` into a coloured pill automatically.

### Card object (words.json / buch.json)
```json
{"id":"B2-35-7","section":"Wörter","group":"","front":"etwas erweitern",
 "def":"größer machen","ex":"first example","m":[["def",["ex1","ex2"]]],
 "notes":[["rel","…"],["ex","…"]],   // shown under "Alles aus dem Protokoll"
 "family":["weit","die Erweiterung"],"forms":["erweitern","erweiterte","hat erweitert"],
 "label":"Nominalisierung"?, "gd":1?, "ge":1?}   // gd/ge = definition/example added by AI ("ergänzt" tag)
```
Lesson: `{"id":"B2-35","level":"B2","num":35,"date":"10. Dezember 2026","cards":[…]}`.
`zer.json` and `tr/*.json` are keyed by the **normalized front**: remove markers, lowercase, collapse spaces, strip trailing punctuation.

### Modelltest word object
```json
{"id":"mt4-l2-3","front":"unlösbar","def":"…","ex":"simple own example","forms":null,"lv":"B2",
 "ext":"context sentence shown first under 'Im Modelltest'", "zer":{…}}
```
`solve` (only Sprachbausteine parts): `{title:'Lösungen & Erklärungen', tip:[…], gaps:[[nr, context, letter, word, why, why-not-others]], rest:'Nicht benutzt: …'}`.

---

## 3. Release checklist (do this for EVERY change)

1. Make the change (data and/or `index.html`).
2. Bump the build: in `sw.js` increase `karteikasten-vN` by 1; in `index.html` set `const APP_VERSION = 'X.Y.Z', APP_BUILD = N, APP_DATE = 'D. Monat YYYY';` (semantic version: content additions = minor, fixes/design tweaks = patch).
3. Add an entry at the top of `CHANGELOG.md` (German, short bullet list).
4. Test on a 390×844 phone viewport (light **and** dark theme; localStorage key `karteikasten-theme` = `light|dark`). Check: no JS errors, nothing overflows horizontally, nothing cut off.
5. Commit (author Sina Mehboodi) and push to `main`. Only push `main` (no tags).
6. Tell Sina in Persian what changed, short, with a screenshot if it is visual. Tell them to fully close and reopen the app to get the new version.

Current version: **2.8.4 / Build 166** (11 Dec 2026).

---

## 4. Workflow: a new daily course protocol ("Unterricht_NN.pdf")

Each protocol has: 0. Informationen (absences, WLAN, e-mails, groups) · I. Wortschatz · II. Grammatik · III. Prüfungsvorbereitung (E-Mail/Forum/Kurzvortrag models, solutions) · IV/V. Hausaufgaben.

1. **Wortschatz → new lesson `B2-NN`** in `data/words.json`, inserted before the previous B2 lesson (newest first). One card per bold word/expression. Keep the teacher's definition and **the teacher's example sentences** from the protocol (they are course material). Add case markers (AKK/DAT/GEN), verb forms (Infinitiv/Präteritum/Perfekt), word family, `label:'Nominalisierung'` where it fits. Lists like "Was kann man erweitern?" go into `notes`. If the protocol has no example, write one short simple sentence and set `ge:1` (shows "ergänzt").
2. Add **translations** (5 languages) to `data/tr/*.json` and a **Wortzerlegung** entry to `data/zer.json` for each new card (see `tools/u35.py` for the exact pattern).
3. **Grammatik:** if the topic already exists, only extend the source label (e.g. `"B2 · Unterricht 28–36"`); add new tables/rules only if really new. Newest topic first. Use own example sentences for anything coming from the textbook exercises.
4. **Schreiben:** a new E-Mail model → append to `email.models` (title, src, lines[] exactly as the teacher wrote it). Reasons/solutions go into `email.pannen` (categories personal/liefer/praktikant/software; only sentences taken from the course's own models, with source "Name · U35"). New Forum task → `forum.themen` `[title, src, text]`. Update the `src` ranges (e.g. "Unterricht 3–35").
5. **Kurzvortrag:** same idea; extend `src` when a topic repeats.
6. **Never import:** WLAN password, e-mail addresses, absence rules, names of classmates, group lists, the "Berufe" (who has which job) table.
7. Release (§3).

Template script: `tools/u35.py` (multi-card lesson + Schreiben + labels), `tools/u36.py` (single card + grammar block). Run from repo root: `python3 tools/u35.py`.

---

## 5. Workflow: a new Modelltest (photos of a practice exam)

Structure: Lesen 1–4, Hören 1–4, Hören und Schreiben, Sprachbausteine 1–2 → section/part ids `l1…l4, h1…h4, hs, s1, s2`.

1. Release a test **only after the class has done it** (no spoilers).
2. Collect **all important words** of every part, B1 to B2, including key words/verbs from the **questions and answer options** (not only the texts). ~150–230 words per test.
3. For each word: simple German definition, one simple own example (`ex`), verb forms, level, **context sentence `ext`** (shown first under "Im Modelltest"): use the actual original sentence in which the word appears, rather than a paraphrase, wherever its use and publication are permitted. Each sentence must contain the word itself. If publication is not permitted, keep the original sentence in the local transcript only.
4. Sprachbausteine: add `solve` with an explanation for every gap ("why this word" + "why not the others") and the list of unused words. Check the letters against the teacher's answer key (it usually appears in a later protocol).
5. Translations + zer as above.
6. Build with `tools/mt4.py` + `tools/mt4data.txt` (pipe-separated: `front|def|ex|forms(~)|lv|ext|zer.p|zer.s|zer.ex|fam(;)|syn(;)|ant(;)|en|uk|el|fr|fa`) and `tools/mt4ext.py` (context-sentence overrides). Copy and rename to mt5… for the next test; change `id`, `title`, prefix `mt5-`.
7. New test appears **first** in the list.
8. Audio: never put exam audio in the repo. Sina loads MP3 files locally in the app (IndexedDB). You may merge the track files into one MP3 for Sina and give it to them directly.

Existing tests: m1 (234 words), m2 (190), m3 (147), m4 = Prüfungsexpress Modelltest 1 (172). Sprachbausteine solutions exist for all four.

---

## 6. Hard rules (do not break)

**Content / copyright**
- No exam texts, questions, answer keys (Lesen/Hören), transcripts or audio from telc or from books (Prüfungsexpress, Linie B2 …) in the app or repo. **Exceptions:** Sprachbausteine "Lösungen & Erklärungen" and individual original example sentences for Modelltest cards where publication is permitted.
- The first example ("Im Modelltest") should be the actual sentence from the test, not a paraphrase, where publication is permitted. The separate simple example must use original wording. Each example must contain its own word.
- Textbook (Linie B2) cards: own definitions and examples.
- The repo/site is public → anything committed is published.

**Privacy**
- No private class data (see §4.6). No real names of classmates anywhere.

**Design system (consistency is very important to Sina)**
- Before any visual/design change: make **2–4 mockup variants as screenshots in light and dark** and let Sina choose. Apply only the chosen one.
- Spacing grid: boxes radius 18 px, inner padding 16 px; 16 px between blocks, 12 px between tiles, 28 px before section titles.
- Typography: page/box title 21 px, tile title 19 px, section title 17 px, body text 14 px; labels plain (no uppercase/bold).
- **Boxes are only for things you can tap/use.** Titles without an action are plain text.
- Sub-pages: sticky breadcrumb bar ("‹ Linie B2 › Kapitel 4") with a round blue back button; the title appears only there (not again in the box).
- Buttons: round gradient icon buttons 32 px (blue = search/upload, purple = edit/main, grey = close, red = delete, green = save, yellow = star, orange = LEO); action pills `ac sv/cn/dl/ed`.
- Source colours: kurs #7c5cc4, buch #2f6fd6, mt #0e8fa3, gram #d0457c, rm #b58a00, mein #e2702a, mix #1aa37a.
- Study screen: the answer row and the "Umdrehen" button have the same height/position; nothing may jump when the card flips.
- Case pills on cards min. 14 px. Nothing may overflow horizontally or be cut off ("…") except the breadcrumb.
- Lernstand (seit 2.11.0): Übersichtsbox oben = Balken 12 px (`heroBar`), Kacheln = 8 px (`tileBar`); darunter immer die Prozentzeile (`pctInner`, grau „% neu“). Stapel immer als `pkBtn`-Kacheln (farbiger Kreis + Symbol aus `PICO`, keine Emojis). Smarte Wiederholung immer über `smartInner(list)` (Logo, Gesamtzahl, Reihenfolge ✕ › ? › ✓). Neue Seiten mit Lernstand müssen diese Helfer benutzen. Kacheln mit Lernstand (seit 2.12.0) bekommen die Klasse `pt` und eine Kopfzeile `<span class="t1"><b>Titel</b><small>Info</small></span>` (17 px), keine Wortvorschau. Getestet wird auf 390 und 375 px Breite. Profil (seit 2.15.0): Übersicht mit Zeilen (`PF_SUBS`), jede Zeile öffnet eine Unterseite (`pfSub`: res, stat, set, about); neue Profil-Inhalte gehören in eine dieser Unterseiten.
- Lists newest first (lessons, grammar, Modelltests).

**Communication with Sina**
- Reply in Persian, simply, without technical jargon. Screenshots without text → ask what is meant (you may suggest your guess).
- Give the version/build number after each release.

---

## 7. Open items / ideas not yet decided
- Lesson multi-select indicator (models S1/S2), Deklination table scroll hint (T1), Kurzvortrag task highlighting (K1/K2) – shown to Sina, **not chosen yet**.
- Star button redesign (models A–H) – postponed by Sina.
- E-Mail "Gründe & Lösungen": category Softwarefehler still empty (fill when a course model covers it).
- Forum "Interview für die Mitarbeiterzeitung": task only, model text missing.
- Next Modelltests (Prüfungsexpress 2 …) and new protocols as the course continues.

See `CHANGELOG.md` for the full history (v2.0.0 → today).

- Grammatik (seit 2.18.0): Übersicht nach Bereichen (`CATS` in `renderGram`). Neue Themen-IDs dort einem Bereich zuordnen – sonst landen sie unter „Weitere Themen“.

- Typografie (seit 2.20.0): nur Carlito (`--f-body`, `--f-display`, `--f-word`). Größen nur aus der Skala 13/15/17/19/22/26/30 (32/36/44 für große Zahlen), Stärken nur 400/700. Seitentitel 26, Kachel-/Kartentitel 19.
