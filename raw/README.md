# raw/

Your session notes go here, one folder per year. Claude reads these and edits them only to fix the spelling of names (so every note agrees) or to apply a correction you ask for.

Name files `YYYY-MM-DD_<type>.md`, dated by the **session** (not the day you wrote them):

- `2026/2026-11-01_handwritten.md` — transcription of photographed handwritten notes
- `2026/2026-11-01_dictation.md` — post-session dictation
- `2026/2026-11-15_recap.md` — written recap by another player (e.g. August)

For handwritten notes, paste the photo(s) in chat and run `/transcribe 2026-11-01`. Claude writes the transcription and asks you to check the unclear spots. Photos aren't saved in the vault.

For dictation, paste or dictate the recap in chat and run `/dictate` (say the session date in it). Claude cleans it up into `YYYY-MM-DD_dictation.md` and asks you to check names and doubtful spots.

Then run `/ingest` (or `/ingest 2026-11-01`).
