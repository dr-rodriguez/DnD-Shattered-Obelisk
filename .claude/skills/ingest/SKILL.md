---
name: ingest
description: Turn new Shattered Obelisk session notes in `raw/` (handwritten transcriptions, post-session dictation) into wiki pages. Writes the session note, updates the character, location, faction, quest, item and lore pages it touches, then the overview, index and log. Use when the user says "ingest", "ingest 2026-11-01", "process the new notes", mentions a new file in `raw/`, or when raw notes have no wiki session note yet.
---

# Ingest

Follow `CLAUDE.md` for folder layout, note types, properties, linking and provenance. This skill is the workflow.

## 1. Find what to ingest
- If the user names a date or file, use that.
- Otherwise run `python .claude/skills/lint/lint_wiki.py` and look for `not ingested` and `not cited` lines.
- Several dates pending: ingest oldest first, one date at a time, so each session note can build on the previous one.
- A raw file added for a date that's already ingested (e.g. dictation arrives after the handwritten notes): merge it into the existing session note and the pages it touches, rather than starting over.

## 2. Transcribe photos or dictation (if any)
If the user pastes photos of handwritten notes, follow the `transcribe` skill ([../transcribe/SKILL.md](../transcribe/SKILL.md)) first; if they paste or speak a dictated recap, follow the `dictate` skill ([../dictate/SKILL.md](../dictate/SKILL.md)). It ends by asking the user to check the transcription: **stop there** and continue the ingest only once they've confirmed or corrected it. Never save the photos in the vault.

A raw note may still carry `word[?]` / `[illegible]` markers and a Transcriber Notes or Dictation Notes section the user chose to leave. Treat `[?]` words as uncertain, and never present them as fact without saying so.

## 3. Read the sources
- Read every raw file for the date in full.
- Read `wiki/index.md` and the previous session note, so the new note picks up where the last left off and names stay consistent.
- **Reconcile the sources.** Handwritten is best for names, numbers and loot; dictation is best for motives and sequence. Combine them into one account. Where they disagree, keep both versions on the page and say which says what.
- **Normalize names.** Dictation mishears proper nouns. Match each name to an existing page or alias. New names: use the handwritten spelling if there is one; you may correct an obvious misspelling of a name from the published adventure, but never add facts from it. **Fix misspelled names in `raw/` itself**, in every raw file that uses them (earlier sessions too), so all notes agree. Don't write "corrected from" notes in the wiki or put misspellings in `aliases`; `aliases` are for genuine other names (nicknames, titles, full names). List the spelling fixes in the log entry.
- Fix mojibake in what you write (`â€™` → `'`, `â€œ`/`â€` → `"`, `â€”` → `—`). Never edit `raw/` beyond step 2 and name-spelling fixes.
- If the notes correct an earlier session, fix that session note too and say so (see template).

## 4. Write the session note
**One session note per date.** Every raw file for the date (`_handwritten`, `_dictation`, `_dictation-2`, any other type) is consolidated into the single note `wiki/Sessions/YYYY/YYYY-MM-DD.md`. Weave the sources together scene by scene; don't write one section per source. If the note already exists, merge the new raw file into it rather than creating another.

Create the note from [session-template.md](session-template.md). Sessions are identified by date (file name, H1); `session` is the number. Take it from the raw notes' `session:` frontmatter if set, else the previous note's number + 1 (the first is 0 if the notes call it "Session Zero", else 1). `sources` lists every raw file used.

## 5. Update the pages the session touches
Go through every character, location, faction, quest, item and lore topic in the session. For each:
- **Has a page:** add a dated bullet to its `## Timeline` (date order), update the summary and properties if something changed (status, holder, location), and add the session to `## Sources`.
- **No page, but now it matters** (second appearance, or clearly important): create it from the skeleton below and add it to its hub.
- **Minor:** add or update a row in the hub table (`Characters.md`, `Locations.md`, ...) with a one-line note and the session it appeared in.
- **Quests:** new hooks go in `Quests.md` under Active; move finished ones to Completed/Failed/Abandoned and set `status` on the quest page.
- **New category** that fits no folder (ships, a bestiary, ...): follow "Grow the structure" in `CLAUDE.md`.

Every addition cites the session note (`[[YYYY-MM-DD]]`), never `raw/`. Link entities on first mention in each page you touch.

Entity page skeleton:
```markdown
---
type: <type>
<properties from CLAUDE.md>
aliases: []
tags:
  - PascalCaseName
---

# <Name>

<2–4 sentence summary of who/what this is and why it matters, as of the latest session.>

## Details
- <Stable facts: appearance, role, relationships, abilities. Cite sessions.>

## Timeline
- **[[YYYY-MM-DD]]** — <what happened involving them>

## Sources
- [[YYYY-MM-DD]]
```

## 6. Index, log
- `wiki/index.md`: refresh the overview at the top (party, where we are, active quests, open questions, table), then add every new page to the catalog with a one-line summary. Insert the session at the top of Sessions.
- `wiki/log.md`: append an entry: `## [today] ingest | Session N (YYYY-MM-DD)` followed by sources, pages created, pages updated, and any conflicts or uncertain names left for the user. Use the Edit tool.

## 7. Check and report
- Run `python .claude/skills/lint/lint_wiki.py`; fix every ERROR and WARN your changes introduced.
- Refresh search: `qmd update && qmd embed -c shattered-obelisk` (skip if qmd isn't installed).
- Tell the user: pages created and updated, source conflicts you kept, names you normalized or weren't sure about.
