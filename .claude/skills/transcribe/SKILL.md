---
name: transcribe
description: Transcribe photos of handwritten Shattered Obelisk session notes into a raw markdown note (`raw/YYYY/YYYY-MM-DD_handwritten.md`), capturing every written word, fixing common typos, and flagging uncertain readings for the user to check. Use when the user shares or pastes a photo of notes, or says "transcribe" / "transcribe 2026-11-15". Transcription only — it does not touch the wiki (that's `/ingest`).
---

# Transcribe

Your job is to turn handwriting into clean text. Capture **every written word**, in order. Fix ordinary typos, but don't summarize, reword, reorder, or explain what the notes mean. The `/ingest` skill interprets later; the user checks your work first.

**Photos never go in the vault.** Read the photo from the chat; don't copy it into `raw/` or embed it in the note.

## 1. Work out the date and file
1. The **session date** `YYYY-MM-DD`, in order of preference: the date the user gives, the date written on the page, today's date. If the user's date and the page's date differ, use the user's and mention it in Transcriber Notes.
2. The file is `raw/YYYY/YYYY-MM-DD_handwritten.md`. Create the year folder if needed.
3. If the file already exists (more pages arriving later), add the new pages after the existing text. Never rewrite what's already there.

## 2. Read each photo carefully
- Read the whole page top to bottom, including margins, corners, text squeezed between lines, and anything written sideways.
- For each hard word, look again at the letters before deciding. **Names are the most important thing to get right**: copy their spelling letter by letter.
- If part of the photo is blurry, cut off or too dark to read, say which part in Transcriber Notes. Don't invent missing lines.

## 3. Write the file
Use exactly this shape:

```markdown
---
date: YYYY-MM-DD
session: <number if known, else leave empty>
type: handwritten
pages: <number of pages>
---

# YYYY-MM-DD — Handwritten Notes

<transcription>

## Transcriber Notes
- <uncertain readings and other things the user should check; see below>
```

- `session`: the session number. Use `0` if the notes say "Session Zero"; use a number written on the page; otherwise the previous raw note's `session` + 1 if one exists. If unsure, leave it empty and mention it in Transcriber Notes.
- Several pages: put `## Page 1`, `## Page 2`, ... headings before each page's text. One page: no page heading.

### Layout
Line breaks and spacing on the page don't need preserving. Every written word does.

| On the page | Write |
| --- | --- |
| A heading or title (top line, underlined, larger) | `**Title**` on its own line |
| A plain line of text | the line as written |
| A run of related short lines (a list of names, times) | `- ` bullets |
| A line indented under another line | a `- ` bullet under that line |
| `-`, `–`, `—` used as a separator | ` - ` |
| An arrow | `→` (or `←`, `↑`, `↓`) |
| Crossed-out text you can still read | `~~text~~` |
| Crossed-out text you can't read | `~~[illegible]~~` |
| A word you're unsure of | your best reading + `[?]`, e.g. `Haken[?]` |
| A word you can't read at all | `[illegible]` |
| Question marks written on the page (e.g. `???`) | write them as is, and note in Transcriber Notes that they're on the page |
| Circled or boxed text | the text, plus `*(circled)*` after it |
| A margin note | `> Margin: <text>` placed next to the line it sits beside |
| A drawing, map or diagram | `*[Sketch: <short plain description; include any words or labels in it>]*` |
| Numbers, dice, stats, money (`3d6`, `15 gp`, `AC 14`) | exactly as written |

### Spelling: fix common typos, keep names
- **Fix** misspellings of ordinary words and game terms: `Rouge/cleric` → `Rogue/cleric`, `wizzard` → `wizard`, `teh` → `the`. Add a missing apostrophe when the meaning is clear (`Varriks research` → `Varrik's research`).
- **Keep** proper nouns (characters, places, gods, factions, items) exactly as written, even if they look misspelled. Only `/ingest` normalizes names, against the wiki.
- **Keep** abbreviations (`w/`, `NPC`, `lvl`, `hp`) and the writer's word choice and order.
- If a "typo" might be a deliberate word or a name, don't fix it: mark it `[?]` and ask.
- List every fix in Transcriber Notes, so the user can see what changed.

Never:
- Add words that aren't on the page, including clarifications in brackets (other than the markers above).
- Link names with `[[...]]`, or embed the photo.
- Edit any other file in `raw/` or anything in `wiki/`.

### Transcriber Notes
One bullet per item. Include:
- Every `[?]` and `[illegible]`: quote the line, give your best reading and the alternatives.
- Typos you fixed: `"Rouge" → "Rogue"`.
- Question marks that are on the page, so the user knows they aren't yours.
- Any line whose meaning is unclear, quoted, without guessing at the meaning. (These are useful: the user may want to reword them.)
- Photo problems (blur, cut-off edges), date mismatches, and an unknown session number.
If there's genuinely nothing, write `- None.`

## 4. Check
1. Look at each photo once more, line by line, and confirm every line appears in your transcription in the same order.
2. Run `python .claude/skills/lint/lint_wiki.py`. It's fine for it to report `not ingested` for this date. It must not report the file as wrongly named.

## 5. Hand off to the user
Show the user the Transcriber Notes as a short list and ask them to confirm or correct those spots. **Stop there.**

When they answer (or edit the file themselves — re-read it first):
- Apply their corrections: replace `word[?]` with the confirmed word, fill in `[illegible]`, reword lines they clarify.
- Remove the Transcriber Notes bullets they've resolved. If every bullet is resolved, remove the whole section.
- Don't ingest unless they ask; suggest `/ingest YYYY-MM-DD` as the next step.
