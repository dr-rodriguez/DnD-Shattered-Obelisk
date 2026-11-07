---
name: dictate
description: Turn a spoken (speech-to-text) recap of a Shattered Obelisk session into a clean raw note (`raw/YYYY/YYYY-MM-DD_dictation.md`) — punctuated and paragraphed, filler removed, misheard words and names fixed against existing notes — keeping the speaker's words, order and uncertainty, and flagging anything doubtful for the user to check. Use when the user dictates or pastes session notes in chat, says "dictation", "let me dictate", or "/dictate 2026-11-15". Cleanup only — it does not touch the wiki (that's `/ingest`).
---

# Dictate

The user speaks a recap after a session; speech-to-text turns it into a run-on block with no paragraphs, filler words and misheard names. Your job is to make it **readable without changing what was said**. You are a careful copy editor, not a summarizer. The `/ingest` skill interprets later; the user checks your work first.

The speaker is David, who plays **Varrik**. "I", "me" and "my character" mean Varrik's player; keep that first-person voice.

## 1. Work out the date, session and file
1. **Session date** `YYYY-MM-DD`: the date the user states in the dictation or message ("this is for the November 15th session"), else ask. Dictation is often recorded the day after, so never assume today's date is the session date.
2. **Session number**: from the dictation ("session zero" → `0`, "session three" → `3`), else the `session:` of other raw notes with the same date, else the previous session's number + 1. If unsure, leave it empty and mention it in Dictation Notes.
3. **File**: `raw/YYYY/YYYY-MM-DD_dictation.md`. If it already exists, this is a second dictation for that session: write `YYYY-MM-DD_dictation-2.md` (then `-3`, ...). Never edit an existing dictation file except to apply the user's review corrections.

## 2. Gather name references
Before editing, read what the vault already knows, so misheard names can be matched:
- Other raw notes for the same date (`raw/YYYY/YYYY-MM-DD_*.md`), especially handwritten ones: they have the written spellings.
- `wiki/Characters/Characters.md`, `wiki/Locations/Locations.md`, `wiki/Factions/Factions.md`, and `aliases:` in wiki pages, if they exist.

## 3. Clean up the text
Work through the dictation in order. Allowed edits:

| Edit | Example |
| --- | --- |
| Add punctuation, capitals and paragraph breaks (new paragraph when the topic changes) | — |
| Remove verbal filler: um, uh, like, you know, I mean, repeated words, false starts, "sort of"/"kind of" used as filler | "that sort of a transactional sort of business type relationship" → "a transactional, business-type relationship" |
| Fix small grammar slips that speech produces | "August character" → "August's character" |
| Fix misheard common words and game terms | "DND" → "D&D", "hit die" misheard as "hit dye" → "hit die" |
| Fix a misheard name **when it clearly matches a known name** (step 2) | "Barrack" → "Varrik" (only if context makes it certain) |
| Drop talk addressed to you, not about the game | "Let me dictate here...", "So let's start the dictation." |
| Move the stated date/session into frontmatter and drop that sentence | "This is for session zero, which happened November 1st." |

Keep:
- **Every fact, in the speaker's order.** Don't regroup, reorder, merge or summarize.
- **Uncertainty and hedges that carry meaning**: "probably", "I believe", "it is possible", "we shall see", "not yet revealed". These tell `/ingest` what's settled and what isn't.
- The speaker's voice and word choice, including first person.
- Names you can't match: spell them the way they most likely sound, mark them `Name[?]`, and list them in Dictation Notes. Never invent a spelling as if it were confirmed.

Never:
- Add information that wasn't said, including facts from the published adventure.
- Add headings inside the body, bullet the prose, or link names with `[[...]]`.
- Edit other files in `raw/` or anything in `wiki/`.

## 4. Write the file
```markdown
---
date: YYYY-MM-DD
session: <number, or empty>
type: dictation
recorded: <today's date, YYYY-MM-DD>
---

# YYYY-MM-DD — Dictation

<cleaned-up paragraphs>

## Dictation Notes
- <things the user should check; see below>
```

### Dictation Notes
One bullet per item. Include:
- Every name you changed or matched: `"Barrack" → "Varrik" (matched handwritten notes)`. Names that came through already matching a known spelling don't need a bullet; summarize them in one line (`Names match the handwritten notes: Hakon, Varrik, ...`).
- Every `Name[?]` and any word you couldn't make sense of, quoted with your best guess.
- Misheard words you fixed that change meaning (not routine filler or punctuation).
- Anything that contradicts other raw notes for the same date, quoting both. Don't resolve it.
- Things the speaker said are still undecided, if they'll matter at ingest (e.g. "clan name not chosen yet").
- Unknown session number or date.
If there's genuinely nothing, write `- None.`

## 5. Check
1. Read the original dictation once more beside your version. Every fact, hedge and name in the original must appear in yours, in the same order. Only filler, meta talk and the date/session sentence may be missing.
2. Run `python .claude/skills/lint/lint_wiki.py`. It's fine for it to report `not ingested` or `not cited` for this date. It must not report the file as wrongly named.

## 6. Hand off to the user
Show the user the Dictation Notes as a short list and ask them to confirm or correct those spots. **Stop there.**

When they answer (or edit the file themselves; re-read it first):
- Apply their corrections and remove `[?]` markers they've resolved.
- Remove resolved Dictation Notes bullets. If every bullet is resolved, remove the whole section.
- Don't ingest unless they ask; suggest `/ingest YYYY-MM-DD` as the next step.
