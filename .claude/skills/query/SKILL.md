---
name: query
description: Answer questions about the Shattered Obelisk campaign (party members, NPCs, places, factions, quests, items, lore, what happened when) from the wiki, citing the sessions the answer comes from, and file answers that pull many pages together back into the wiki. Use when the user asks things like "who is the dwarf we met in Phandalin", "what quests are open", "what do we know about the obelisk", "when did we get the sword", or "recap the last three sessions".
---

# Query

## 1. Search
- Start with `wiki/index.md` (campaign overview plus catalog), then the page that should own the answer (character, location, faction, quest, item or lore page, or a hub's table for minor entries).
- Use frontmatter to narrow: `type: character` + `character-type: "PC"` for the party, `status: "active"` for open quests, session `date:` for time spans.
- For "when" and "what happened" questions, follow the entity's `## Timeline` into the session notes.
- Search for aliases too: names may be spelled several ways (check `aliases:`).
- For fuzzy questions ("the guy with the weird tattoo"), use the qmd MCP tools scoped to the `shattered-obelisk` collection (keyword + semantic search). Grep and Glob are fine if qmd isn't available.
- Fall back to `raw/` only when the wiki is silent or looks wrong. If raw disagrees with the wiki, say so and suggest `/lint`.

## 2. Answer
- Use only what the wiki and raw notes say. If something is unknown or the notes conflict, say so. Never fill gaps from the published adventure (spoilers, and our table diverges).
- Cite the session dates the answer rests on, e.g. "(2026-11-01)".
- In chat, write names in plain or bold text, not `[[links]]`.
- Match the format to the question: a sentence, a list, a table, a timeline.

## 3. Compound the knowledge
If the answer synthesizes several pages into something no single page holds (a timeline, a relationship history, a theory about a mystery, a comparison), offer to save it, or save it if the user asked:
- Create the page with the right `type`, folder and frontmatter (`CLAUDE.md`). Cross-cutting syntheses usually fit `Lore/` (list it in `Lore.md`); quest histories go on the quest page. Link entities and cite session notes.
- Add it to `wiki/index.md`.
- Append to `wiki/log.md`: `## [today] query | <question>` with the page created. Use the Edit tool.

Ordinary questions answered from existing pages need no page and no log entry.
