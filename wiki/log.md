# Log

Append-only history of ingests, queries, lints and schema changes. Newest at the bottom. List entries with `grep "^## \[" wiki/log.md`.

## [2026-11-02] schema | Vault set up as an LLM wiki
Created `CLAUDE.md`, the `ingest` / `query` / `lint` skills (with `lint_wiki.py`), `raw/2026/`, and the wiki skeleton: `index.md`, `log.md`, `Overview.md`, and hubs for Sessions, Characters (PC/NPC), Locations, Factions, Quests, Items and Lore.

## [2026-11-02] schema | qmd search collection
Added the vault as qmd collection `shattered-obelisk` (whole vault, `**/*.md`) with a root context, and embedded it. `query` searches it; `ingest` refreshes it after each run.

## [2026-11-02] schema | transcribe skill
Added `.claude/skills/transcribe` (photo → `raw/YYYY/YYYY-MM-DD_handwritten.md`, with `word[?]` / `[illegible]` markers and Transcriber Notes), written for Haiku/Sonnet. `ingest` now hands photo transcription to it. Session numbering may start at 0 (Session Zero). Transcribed `2026-11-01_handwritten-1.jpg` (Session Zero); awaiting review before ingest.

## [2026-11-02] schema | transcription rules revised
Per user: photos stay out of the vault (deleted `raw/2026/2026-11-01_handwritten-1.jpg`, removed its embed); transcriptions fix common typos but keep proper nouns as written; raw notes carry `session:` in frontmatter, sessions identified by date. Lint now warns on any non-markdown file in `raw/`. User reviewed `2026-11-01_handwritten.md`.

## [2026-11-02] schema | dictate skill
Added `.claude/skills/dictate` (speech-to-text recap → `raw/YYYY/YYYY-MM-DD_dictation.md`: punctuation, paragraphs, filler removed, names matched to existing notes, hedges kept, Dictation Notes for review), written for Haiku/Sonnet. Noted in `CLAUDE.md` that the notes are David's (Varrik's player). Wrote `2026-11-01_dictation.md` (Session Zero); awaiting review before ingest.

## [2026-11-02] ingest | Session 0 (2026-11-01)
Sources: 2026-11-01_handwritten, 2026-11-01_dictation (consolidated into one note; ingest skill now states one session note per date). Created: Sessions/2026/2026-11-01, Characters/PC/{Gryv, Hakon, Jasper, Varrik}, Factions/Church of Mystra, Lore/Deities. Updated: Characters, Factions, Quests (new Character Goals section), Lore, Overview, index. Left for later: clan name, August's character's name (roster row only), Church of Mystra stance left empty.

## [2026-11-07] lint | Name fixes
Renamed Haken → Hakon everywhere (raw notes, wiki, skill examples; page `Characters/PC/Hakon`). August's character is Echo: created `Characters/PC/Echo`; updated raw handwritten/dictation notes (at user's request), Characters, Overview, session note, index.

## [2026-11-15] ingest | Session 1 (2026-11-15)
Sources: 2026-11-15_handwritten, 2026-11-15_dictation. Created: Sessions/2026/2026-11-15, Characters/NPC/Gundren Rockseeker, Quests/Escort the Wagon to Phandalin, Items/Guild Coin, Lore/Reborn. Updated: Echo (species Reborn), Gryv, Jasper, Varrik, Characters, Locations, Quests, Items, Factions, Lore, Overview, index. Names normalized to handwritten spellings: Gundren (handwritten "Gundrin", dictation "Gudrun"), Gryv ("Griv"/"Griff"), Varrik ("Varric"), Pyrite ("Pirate"). Hakon not mentioned in the notes. Sildar named as Gundren's partner by handwritten notes only; assumed to be the "partner" in the dictation.

## [2026-11-15] lint | Gundrin → Gundren
Per user, spelling corrected to the published "Gundren" (checked online) everywhere, including `raw/` notes. Renamed `Characters/NPC/Gundrin Rockseeker` → `Gundren Rockseeker`; "Gundrin" kept as an alias.

## [2026-11-15] ingest | Session 1 recap (2026-11-15_recap)
Source: 2026-11-15_recap, a written recap by August (Echo's player), added as a new raw note type `recap` (documented in `CLAUDE.md` and `raw/README.md`). Merged into Sessions/2026/2026-11-15. Updated: Gundren Rockseeker, Echo, Jasper (full name Jasper Underbough), Varrik (full name Varrik Cindermarl), Escort the Wagon to Phandalin, Quests, Items, Locations, Characters, Overview. New details: Gundren is Echo's old Dwarven friend and left ahead on horseback; 10 gp each; the map found was the one Gundren showed at the tavern; narrow-path drag clarified; cave stream and two lights; goblin bodies buried. No major conflicts.

## [2026-11-29] ingest | Session 2 (2026-11-29)
Sources: 2026-11-29_handwritten, 2026-11-29_dictation. Created: Sessions/2026/2026-11-29, Characters/NPC/{Sildar Hallwinter, Clarg, Elmina Barthen}, Locations/{Phandalin, Goblin Cave, Wave Echo Cave}, Factions/{Red Brands, Lords' Alliance}, Quests/Rescue Gundren, Items/Green-Hilted Dagger, Lore/Green-Glowing Goblins. Updated: Hakon, Jasper, Varrik, Echo, Gryv, Gundren Rockseeker, Guild Coin (holder Hakon), Escort the Wagon to Phandalin (completed), Characters, Locations, Factions, Quests, Items, Lore, Overview, index, Sessions/2026/2026-11-15. Corrected spellings across the wiki (not raw): Tribor → Triboar Trail, Elmira Barthin → Elmina Barthen, Barthin Provisions → Barthen's Provisions (aliases kept). "Hakon's uncle" resolved as Gundren. Left open: Hakon/Varrik share a clan but Varrik is "not of the same clan" as Gundren; 10 gp delivery pay each or total; Clarg "possibly" a bugbear (handwritten) vs bugbear (dictation); who holds the dagger and cloaks.

## [2026-11-29] schema | wiki/Images for maps and handouts
Added `wiki/Images/` (no hub, no frontmatter) for maps and handouts the human asks to keep; documented in `CLAUDE.md` (photos of notes still never go in the vault). First file: `Images/Phandalin Map.jpg`, embedded on Sessions/2026/2026-11-29 and Phandalin.

## [2026-11-29] ingest | Session 2 follow-up (user answers, Phandalin map)
Per user: Gundren is far removed from the clan, so not counted as clan despite being Hakon's uncle; delivery paid 10 gp each (50 gp total); Echo holds the Green-Hilted Dagger, Jasper and Hakon carry 1 healing potion each, the rest is party inventory; Sildar's 500 gp is a bounty for taking out Clarg, separate from the rescue (Rescue Gundren giver cleared). Map labels added to Phandalin and Locations (Shrine of Luck, Townmaster's Hall, Lionshield Coster, Woodworker, Miner's Exchange, Alderleaf Farm, Miners' Trail; Edermath Orchard). Updated: session note, Hakon, Jasper, Echo, Gundren Rockseeker, Sildar Hallwinter, Clarg, Elmina Barthen, Green-Hilted Dagger, Rescue Gundren, Escort the Wagon to Phandalin, Quests, Items, Factions, Locations, Phandalin, Overview, index.

## [2026-11-29] schema | Overview merged into index
Merged `Overview.md` into `index.md`: campaign overview (party, where we are, active quests, open questions, table) now sits above the catalog; `Overview.md` deleted. Updated `CLAUDE.md` and the ingest, query and lint skills to match.

## [2026-11-29] ingest | Session 2 correction (DM: Townmaster's Hall)
Per the DM: Sildar took the Red Brand prisoner to Townmaster's Hall, not Tresendar Manor. Fixed in raw/2026/2026-11-29_handwritten and _dictation (at user's request, with a correction note in each) and in Sessions/2026/2026-11-29, Sildar Hallwinter, Red Brands, Locations, Phandalin, Quests, index. Tresendar Manor stays in Locations as a map label only.

## [2026-11-29] ingest | Spellings fixed at the source
Per user: misspellings are now fixed in `raw/` instead of called out in the wiki. Raw: 2026-11-15_handwritten and _dictation (Tribor → Triboar, Barthin Provisions → Barthen's Provisions, Elmira Barthin → Elmina Barthen); 2026-11-29_handwritten (Griv → Gryv, Derrin → Daran). Wiki: removed the spelling-correction note from Sessions/2026/2026-11-29, the "Spelling" detail and "Elmira Barthin" alias from Elmina Barthen, and the "Derrin" note from Characters. The dictate skill's own cleanup record in 2026-11-15_dictation still lists the misheard names it fixed.

## [2026-11-29] schema | Name spellings fixed in raw
Misspelled names are now fixed in the raw files themselves, not called out in the wiki or kept as `aliases`; `aliases` hold only genuine other names. Corrections the human asks for (e.g. from the DM) may also be applied to raw, with a short note at the end of the file. Updated `CLAUDE.md`, `raw/README.md`, and the ingest and lint skills.

## [2026-11-29] schema | Character art in wiki/Images
Added `Images/Varrik Miniature.jpg` (the user's image of Varrik's miniature), embedded at the top of Characters/PC/Varrik. `CLAUDE.md` now allows character art in `wiki/Images/`, embedded on the character's page and not used as a source of facts.

## [2026-12-13] ingest | Session 3 (2026-12-13)
Sources: 2026-12-13_handwritten, 2026-12-13_dictation. Created: Sessions/2026/2026-12-13, Locations/Hearthglow, Characters/NPC/{Bjorn, Astrid, Father Winter}, Items/Astrid's Globe. Updated: Echo, Gryv, Hakon (absent; left in Phandalin), Jasper, Varrik (24 HP), Gundren Rockseeker, Clarg, Rescue Gundren, Phandalin, Characters (Tar, Clara, Mara, Mildred, Harold, skeptical elder, Elsie, frozen couple), Locations (Icewind Dale, giants' castle, icy patch), Items, Quests (a star for Hearthglow, completed), Lore (creatures met: ice mephits, yeti), index. Dictation review applied before ingest (Tar = Tactical Attack Rat, three vanished townsfolk, Echo found the window). Left open: "→ Clarg?" for the bugbear in the vision; Harold named only in the dictation; the globe's holder not stated; "the shop" they returned to assumed to be where the light struck.

## [2026-12-13] ingest | Session 3 follow-up (wooden star)
Per user: Elsie's wooden star also went to Bjorn; Echo didn't keep it. Updated: Sessions/2026/2026-12-13, Items, Echo, Bjorn.

## [2026-12-13] ingest | Session 3 follow-up (globe, return point)
Per user: Astrid's Globe is very large and stays in Astrid's workshop; the party returned to Barthen's Provisions. Updated: Sessions/2026/2026-12-13, Astrid's Globe, Items, Phandalin, index.
