# Shattered Obelisk — LLM Wiki Schema

This vault is an LLM Wiki (after Karpathy's pattern): a persistent, compounding knowledge base for our D&D campaign *Phandelver and Below: The Shattered Obelisk*. The human curates raw session notes; you (the LLM) compile them into an interlinked wiki and keep it current. Knowledge is compiled once at ingest time, not re-derived from raw notes at every question.

Three layers:
1. **`raw/`** — human-written source notes. Immutable. Read them; edit them only for the exceptions below (writing transcriptions and dictations, fixing name spellings, and corrections the human asks for).
2. **`wiki/`** — LLM-owned markdown pages. You create, update and cross-link these.
3. **This file** — the schema: structure, conventions, workflows. The human and you refine it over time.

Workflows live in skills: `.claude/skills/transcribe`, `.claude/skills/dictate`, `.claude/skills/ingest`, `.claude/skills/query`, `.claude/skills/lint`.

## Ground Rules
- **The notes are the canon.** Write only what the raw notes say. Never fill gaps from the published adventure: it would spoil the campaign, and our table diverges from the book. The one allowed use of module knowledge is fixing the *spelling* of a proper noun that the notes already mention (e.g. dictation's "Fan Dalin" → Phandalin).
- **Say when you're unsure.** If notes are ambiguous or disagree, say so on the page ("the notes call him 'the dwarf merchant'", "handwritten says 3 goblins, dictation says 4") rather than guessing.
- **Edit `raw/` only to:** fix the spelling of a name (so every note spells it the same way), or apply a correction the human asks for (e.g. a DM correction; add a short note at the end of the file saying what changed). Every other fix goes in the wiki.
- **Whose notes:** the notes are written by David, who plays **Varrik**. "I", "me" and "my character" in raw notes mean Varrik's player.

## `raw/` — Source Notes
```
raw/
  2026/
    2026-11-01_handwritten.md     # transcription of photographed handwritten notes
    2026-11-01_dictation.md       # post-session voice dictation
```
- One folder per year. File name: `YYYY-MM-DD_<type>.md`, where the date is the **session date** (not the day the note was written) and `<type>` is lowercase kebab-case.
- Known types (add new ones here as they appear):

  | Type | What it is | Strengths / quirks |
  | --- | --- | --- |
  | `handwritten` | Transcribed from photos of notes taken at the table | Written in the moment: best for names, numbers, loot, exact quotes. Terse. Uncertain readings marked `word[?]`, unreadable ones `[illegible]`; a Transcriber Notes section lists open questions. |
  | `dictation` | Spoken recap recorded after the session, cleaned up by the `dictate` skill | Narrative and reflective: best for why things happened, relationships and intentions. Keeps the speaker's hedges ("probably", "we shall see"), so it separates settled facts from plans. Names already matched to other notes; doubtful ones marked `Name[?]`. |

- A session can have several raw files (one per type). Together they produce **one** wiki session note. If two files of the same type exist for a date, suffix them: `_handwritten-2.md`.
- **Photos of notes never go in the vault.** (Maps, handouts and character art are the exception: see `wiki/Images/`.) The human pastes them in chat; the `transcribe` skill writes `YYYY-MM-DD_handwritten.md` from them (common typos fixed, names kept as written) and asks the human to check it. Likewise the `dictate` skill writes `YYYY-MM-DD_dictation.md` from a dictation pasted in chat. Beyond these, you write in `raw/` only to fix name spellings and apply corrections the human asks for (see Ground Rules).
- Raw notes may carry frontmatter (`date`, `session`, `type`, `pages`). Sessions are identified by date; `session` is the number (0 for Session Zero).
- When sources conflict: handwritten wins on spelling of names and on numbers, unless the dictation explicitly corrects it. **Misspelled names are fixed in the raw files themselves** (every raw file that uses the wrong spelling, earlier sessions included), not called out in the wiki: no "corrected from" notes, no misspellings in `aliases`. `aliases` hold genuine other names only (nicknames, titles, full names). Disagreements about *what happened* (numbers, events) are still noted in the session note.

## `wiki/` — Folder Structure
```
wiki/
  index.md                 # campaign overview + catalog of every page (read this first)
  log.md                   # append-only history of ingests, queries, lints
  Sessions/YYYY/YYYY-MM-DD.md
  Characters/Characters.md # roster of all PCs and NPCs (minor NPCs live only here)
  Characters/PC/<Name>.md
  Characters/NPC/<Name>.md
  Locations/Locations.md   # hub; minor places live only as rows here
  Locations/<Place>.md
  Factions/Factions.md     # hub; guilds, cults, gangs, noble houses, churches
  Factions/<Faction>.md
  Quests/Quests.md         # hub with active / completed / abandoned lists
  Quests/<Quest>.md
  Items/Items.md           # hub; magic items, artifacts, notable loot
  Items/<Item>.md
  Lore/Lore.md             # hub; history, deities, creatures, magic, mysteries
  Lore/<Topic>.md
  Images/<Name>.jpg         # maps, handouts and character art (no hub, no frontmatter)
```
- **`Images/`** holds maps and handouts the human asks to keep, named descriptively in Title Case (`Phandalin Map.jpg`). Embed them on the session note where they were received (`![[Phandalin Map.jpg]]`, listed under Sources as a handout) and on the page they depict. Their labels may be used as facts, cited to that session. Character art (portraits, miniatures, e.g. `Varrik Miniature.jpg`) is embedded at the top of that character's page, under the heading (`![[Varrik Miniature.jpg|300]]`); it isn't tied to a session and isn't a source of facts. Never photos of notes.
- Every folder except `Images/` has a hub page named after it. Entities get their own page once they matter (appear in 2+ sessions, or are clearly important); until then they're a row in the hub.
- **Grow the structure as the campaign needs it.** If a new category emerges (e.g. `Ships/`, `Bestiary/`, `Relationships/`), create the folder and hub, add a `type` to the table below, add it to `index.md` and to `lint_wiki.py` (`TYPES_BY_FOLDER`), and log the change.
## Note Types and Properties
Every page in `wiki/` except `index.md` and `log.md` starts with YAML frontmatter. (`index.md` keeps only `title: Shattered Obelisk`, which sets the site homepage title / browser tab; preserve it.) `type` comes first, then the type's properties, then `aliases` / `tags`.

| `type` | Folder | Properties |
| --- | --- | --- |
| `session-note` | `Sessions/YYYY/` | `date` (`YYYY-MM-DD`), `session` (number: 0 for Session Zero, then 1, 2, ...), `sources` (list of raw file names) |
| `character` | `Characters/PC/`, `Characters/NPC/` | `name`, `character-type` (`PC`/`NPC`, matches folder), `species`, `class`, `player` (PCs only), `status` (`alive`/`dead`/`missing`/`unknown`) |
| `location` | `Locations/` | `location-type` (`region`/`settlement`/`dungeon`/`building`/`landmark`), `region` |
| `faction` | `Factions/` | `status` (`ally`/`enemy`/`neutral`/`unknown`) |
| `quest` | `Quests/` | `status` (`active`/`completed`/`failed`/`abandoned`), `giver` |
| `item` | `Items/` | `item-type`, `holder` |
| `lore` | `Lore/` | none |
| `reference` | `wiki/` root (none yet) | none |

- Hub pages carry their folder's `type` and no other properties.
- Quote string values. Leave a property empty rather than guess. `[[links]]` in properties are fine (`holder: "[[Character Name]]"`).
- Tags are PascalCase names of the characters, places and factions a page involves (`- Phandalin`, `- SildarHallwinter`).

Example:
```yaml
---
type: character
name: "Sildar Hallwinter"
character-type: "NPC"
species: "Human"
class: "Fighter"
player:
status: "alive"
aliases:
  - "Sildar"
tags:
  - SildarHallwinter
---
```

## Linking and Provenance
- **Link densely.** The first mention of any character, place, faction, quest, item or lore topic on a page links to its page (or hub row): `[[Sildar Hallwinter|Sildar]]`. Later mentions are plain text.
- Wiki session notes (`2026-11-01.md`) and raw notes (`2026-11-01_dictation.md`) have distinct names, so bare links work everywhere: `[[2026-11-01]]`, `[[2026-11-01_dictation]]`. Entity names should be unique across the vault; if a name collides, use the folder path (`[[Characters/NPC/Name|Name]]`).
- **Every claim traces to a source**:
  - Session notes cite `raw/` files (in `sources:` and a `## Sources` section).
  - Every other page cites **session notes**, never raw: inline `([[2026-11-01]])` after dated facts, plus a `## Sources` list of session notes in date order.
- Entity pages keep a dated `## Timeline` of bullets, oldest first: `- **[[2026-11-01]]** — Met the party at the Stonehill Inn.`

## Core Files
- **`wiki/index.md`** — Campaign overview at the top (party, current location, active quests, big open questions, table logistics; refresh on each ingest), then the content catalog: every wiki page, grouped by section, with a one-line summary. Sessions listed newest first. Update on every new page. Read it first when answering questions.
- **`wiki/log.md`** — Append-only, chronological. One heading per entry, so `grep "^## \[" wiki/log.md` lists history:
  ```
  ## [2026-11-02] ingest | Session 1 (2026-11-01)
  Sources: 2026-11-01_handwritten, 2026-11-01_dictation. Created: ... Updated: ...
  ```
  Kinds: `ingest`, `query`, `lint`, `schema` (changes to this file or the folder structure). Edit with the Edit tool so the file stays UTF-8.

## Workflows
0. **Transcribe** (`/transcribe`) — Transcribe photos of handwritten notes (pasted in chat, never saved to the vault) into a raw note, fixing common typos and flagging uncertain readings for the human to check. Written so a smaller model (Haiku/Sonnet) can run it.
0. **Dictate** (`/dictate`) — Clean up a speech-to-text recap pasted in chat into a raw note: punctuation, paragraphs, filler removed, misheard names matched, nothing added or reordered. Also written for Haiku/Sonnet.
1. **Ingest** (`/ingest`) — Turn new raw notes into a session note, then update every entity page they touch, the hubs, the overview, the index and the log.
2. **Query** (`/query`) — Answer from the wiki with session citations. File answers that synthesize many pages back into the wiki.
3. **Lint** (`/lint`) — Run `python .claude/skills/lint/lint_wiki.py`, then a judgment pass for contradictions, stale claims and gaps.
