---
name: lint
description: Health-check the Shattered Obelisk wiki and fix what it finds — broken links, orphan pages, missing index entries, wrong frontmatter, badly named or un-ingested raw notes, media files that shouldn't be in the vault, contradictions between pages, stale claims, and entities that deserve a page. Use when the user says "lint", "check the wiki", "health check", "find broken links", or asks whether the wiki is consistent.
---

# Lint

The rules being checked live in `CLAUDE.md`. Lint has a mechanical pass (scripted) and a judgment pass (reading).

## 1. Mechanical pass
```bash
python .claude/skills/lint/lint_wiki.py
```
It checks:
- **raw/**: file names follow `YYYY-MM-DD_<type>.md` in the right year folder; no photos or other media (they stay out of the vault); every dated raw file has a wiki session note that cites it (catches a dictation added after the handwritten notes were ingested).
- **frontmatter**: `type` present, first, valid and matching the folder; required properties present; session `date` and H1 match the file name; `character-type` matches the PC/NPC folder; tags PascalCase.
- **links**: unresolved or ambiguous links, mangled `]]]`; non-session pages citing `raw/` instead of the session note.
- **coverage**: orphan pages, pages missing from `wiki/index.md`, session numbers out of sequence.

Fix every `ERROR`. Fix `WARN` unless there's a reason not to (say why in the log). `wiki/log.md` is skipped for link checks.

## 2. Judgment pass
Scope it: by default, sessions ingested since the last `lint` entry in `wiki/log.md` plus the pages they link to. Do a full sweep only when asked.
- **Accuracy:** spot-check claims against the raw notes.
- **Contradictions:** the same fact stated differently on two pages (names, who did what, alive/dead, who holds an item).
- **Stale claims:** the index overview, hub rows, quest status or properties (`status`, `holder`) that later sessions overtook.
- **Name drift:** one entity under two spellings (common with dictation). Merge into one page, fix links, and fix the spelling in the raw files that use the variant (no misspelling in `aliases`).
- **Promotion:** minor hub rows that now appear in 2+ sessions and deserve their own page.
- **Structure:** timelines out of date order, unsorted `## Sources`, a category growing large enough to deserve its own folder.
- **Questions:** open mysteries worth asking the DM or watching for next session.

## 3. Fix and report
- Fix clear-cut issues directly. If a fix would touch more than ~10 pages or changes meaning (merging two NPCs, say), list the plan and ask first.
- Re-run the script until it reports 0 errors.
- Append to `wiki/log.md`: `## [today] lint | <scope>` with what was fixed and what was flagged but left. Use the Edit tool.
- Tell the user what you fixed, what you flagged, and any raw notes waiting to be ingested.
