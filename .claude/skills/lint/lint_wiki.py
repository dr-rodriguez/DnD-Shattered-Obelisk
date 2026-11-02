#!/usr/bin/env python3
"""Mechanical health checks for the Shattered Obelisk LLM Wiki.

Usage: python .claude/skills/lint/lint_wiki.py

Checks raw/ naming and coverage, frontmatter types and properties, link
resolution, orphans and index coverage. Judgment checks (contradictions,
stale claims, name drift) stay manual. Exits 1 if any ERROR is found.
"""
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
WIKI = ROOT / "wiki"
RAW = ROOT / "raw"

# Top-level wiki folder -> note type. Add new categories here (see CLAUDE.md).
TYPES_BY_FOLDER = {
    "Sessions": "session-note",
    "Characters": "character",
    "Locations": "location",
    "Factions": "faction",
    "Quests": "quest",
    "Items": "item",
    "Lore": "lore",
}
VALID_TYPES = set(TYPES_BY_FOLDER.values()) | {"reference"}
REQUIRED_PROPS = {
    "session-note": ["date", "session", "sources"],
    "character": ["name", "character-type", "species", "class", "player", "status"],
    "location": ["location-type", "region"],
    "faction": ["status"],
    "quest": ["status", "giver"],
    "item": ["item-type", "holder"],
}
EXEMPT = {"index.md", "log.md"}  # no frontmatter required

RAW_RE = re.compile(r"^(\d{4}-\d{2}-\d{2})_([a-z0-9]+(?:-[a-z0-9]+)*)\.md$")
LINK_RE = re.compile(r"(!?)\[\[([^\[\]]+?)\]\]")
TAG_RE = re.compile(r"^[A-Z][A-Za-z0-9]*$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")

errors, warnings = [], []


def rel(p):
    return p.relative_to(ROOT).as_posix()


def read(p):
    return p.read_text(encoding="utf-8", errors="replace")


def parse_frontmatter(text):
    """Minimal YAML reader: scalar keys and simple '- item' lists."""
    if not text.startswith("---"):
        return None
    end = text.find("\n---", 3)
    if end == -1:
        return None
    fm, key = {}, None
    for line in text[3:end].splitlines():
        if not line.strip():
            continue
        m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if m:
            key, val = m.group(1), m.group(2).strip()
            if val.startswith("[") and val.endswith("]"):  # inline list
                fm[key] = [v.strip().strip('"').strip("'") for v in val[1:-1].split(",") if v.strip()]
            else:
                fm[key] = val.strip('"').strip("'")
        elif key and line.strip().startswith("- "):
            if not isinstance(fm.get(key), list):
                fm[key] = []
            fm[key].append(line.strip()[2:].strip().strip('"'))
    return fm


def is_hub(path):
    return path.stem == path.parent.name


def expected_type(path):
    parts = path.relative_to(WIKI).parts
    if len(parts) == 1:
        return "reference"
    return TYPES_BY_FOLDER.get(parts[0])


def link_targets(text):
    for m in LINK_RE.finditer(text):
        body = m.group(2).replace("\\|", "|")
        target = body.split("|", 1)[0].partition("#")[0]
        yield body, target


# ---- collect files -------------------------------------------------------
def visible(p):
    return not any(s.startswith(".") for s in p.relative_to(ROOT).parts)


vault_files = [p for p in ROOT.rglob("*") if p.is_file() and visible(p)]
wiki_notes = sorted(p for p in WIKI.rglob("*.md") if visible(p))

by_name = defaultdict(list)  # "basename" and "basename.ext" -> files
for f in vault_files:
    by_name[f.name.lower()].append(f)
    if f.suffix == ".md":
        by_name[f.stem.lower()].append(f)


def resolve(target):
    """Resolve an Obsidian link target (shortest-path style, or a path suffix)."""
    t = target.strip().replace("\\", "/")
    cands = by_name.get(t.rsplit("/", 1)[-1].lower(), [])
    if "/" in t:
        tl = t.lower()
        cands = [c for c in cands
                 if rel(c).lower().endswith(tl) or rel(c).lower().endswith(tl + ".md")]
    return list(dict.fromkeys(cands))


# ---- raw/ checks ---------------------------------------------------------
raw_by_date = defaultdict(list)  # date -> raw .md files
for f in sorted(p for p in RAW.rglob("*") if p.is_file() and visible(p)):
    parts = f.relative_to(RAW).parts
    if f.suffix.lower() != ".md":
        warnings.append(f"{rel(f)}: not a markdown note (photos and other media stay out of the vault)")
        continue
    if len(parts) == 1:  # loose notes in raw/ (e.g. the README) are not session notes
        continue
    m = RAW_RE.match(f.name)
    if len(parts) != 2 or not re.match(r"^\d{4}$", parts[0]) or not m:
        warnings.append(f"{rel(f)}: not named raw/YYYY/YYYY-MM-DD_<type>.md")
        continue
    date = m.group(1)
    if parts[0] != date[:4]:
        errors.append(f"{rel(f)}: in folder {parts[0]}/ but dated {date}")
    raw_by_date[date].append(f)

session_notes = {}  # date -> wiki session note
for date, raws in sorted(raw_by_date.items()):
    note = WIKI / "Sessions" / date[:4] / f"{date}.md"
    if not note.exists():
        errors.append(f"raw {date}: not ingested (no {rel(note)})")
        continue
    cited = {t.rsplit("/", 1)[-1].lower().removesuffix(".md") for _, t in link_targets(read(note))}
    for r in raws:
        if r.stem.lower() not in cited:
            errors.append(f"{rel(r)}: not cited by {rel(note)} (ingest it into that note)")

# ---- per-note checks -----------------------------------------------------
incoming = defaultdict(set)
index_links = set()

for note in wiki_notes:
    r = rel(note)
    text = read(note)

    if "�" in text or re.search(r"â€|Ã¢", text):
        warnings.append(f"{r}: encoding mojibake")

    if note.name not in EXEMPT:
        fm = parse_frontmatter(text)
        if fm is None:
            errors.append(f"{r}: missing frontmatter")
            fm = {}
        t = fm.get("type")
        exp = expected_type(note)
        if not t:
            errors.append(f"{r}: missing `type`")
        elif t not in VALID_TYPES:
            errors.append(f"{r}: invalid type `{t}`")
        elif exp and t != exp:
            errors.append(f"{r}: type `{t}` but folder expects `{exp}`")
        elif list(fm)[0] != "type":
            warnings.append(f"{r}: `type` is not the first property")

        if t in REQUIRED_PROPS and not is_hub(note):
            missing = [k for k in REQUIRED_PROPS[t] if k not in fm]
            if missing:
                errors.append(f"{r}: missing properties {missing}")

        if t == "session-note":
            parts = note.relative_to(WIKI).parts
            if len(parts) != 3 or not DATE_RE.match(note.stem) or parts[1] != note.stem[:4]:
                errors.append(f"{r}: session notes belong at Sessions/YYYY/YYYY-MM-DD.md")
            elif fm.get("date") != note.stem:
                errors.append(f"{r}: date `{fm.get('date')}` does not match file name")
            if not re.search(rf"^# Session: {re.escape(note.stem)}\s*$", text, re.M):
                warnings.append(f"{r}: H1 is not `# Session: {note.stem}`")
            if note.stem not in raw_by_date:
                errors.append(f"{r}: no raw/{note.stem[:4]}/{note.stem}_*.md source")
            session_notes[note.stem] = (note, fm.get("session"))

        if t == "character" and not is_hub(note):
            parts = note.relative_to(WIKI).parts
            folder = parts[1] if len(parts) > 2 else None
            ct = fm.get("character-type")
            if folder not in ("PC", "NPC"):
                errors.append(f"{r}: characters belong in Characters/PC/ or Characters/NPC/")
            elif ct != folder:
                errors.append(f"{r}: character-type `{ct}` but in {folder}/ folder")
            if ct == "NPC" and fm.get("player"):
                warnings.append(f"{r}: NPC has a `player`")

        for tag in fm.get("tags") or []:
            if not TAG_RE.match(tag):
                warnings.append(f"{r}: tag `{tag}` is not PascalCase")

    if note.name == "log.md":  # history entries quote old and example links
        continue

    if "]]]" in text:
        errors.append(f"{r}: mangled link `]]]`")

    note_type = (parse_frontmatter(text) or {}).get("type")
    for body, target in link_targets(text):
        if not target:  # same-page anchor
            continue
        hits = resolve(target)
        if not hits:
            errors.append(f"{r}: unresolved link [[{body}]]")
            continue
        if len(hits) > 1:
            errors.append(f"{r}: ambiguous link [[{body}]] -> {[rel(h) for h in hits]}")
        dest = hits[0]
        if dest != note:
            incoming[dest].add(note)
        if note == WIKI / "index.md":
            index_links.add(dest)
        if rel(dest).startswith("raw/") and dest.suffix == ".md" and note_type != "session-note":
            warnings.append(f"{r}: links raw note [[{body}]]; cite the wiki session note instead")

# ---- vault-wide checks ---------------------------------------------------
for note in wiki_notes:
    if note.name in EXEMPT:
        continue
    r = rel(note)
    if not incoming[note]:
        errors.append(f"{r}: orphan (no incoming links)")
    if note not in index_links:
        warnings.append(f"{r}: not listed in wiki/index.md")

prev = None  # the first session is 0 (Session Zero) or 1
for date, (note, num) in sorted(session_notes.items()):
    if not str(num).isdigit():
        errors.append(f"{rel(note)}: `session` should be a number, got `{num}`")
        continue
    if (prev is None and int(num) not in (0, 1)) or (prev is not None and int(num) != prev + 1):
        warnings.append(f"{rel(note)}: session {num} follows session {prev if prev is not None else '(none)'}")
    prev = int(num)

# ---- report --------------------------------------------------------------
raw_count = sum(len(v) for v in raw_by_date.values())
print(f"Checked {len(wiki_notes)} wiki notes, {raw_count} raw notes.\n")
for label, items in (("ERROR", errors), ("WARN", warnings)):
    for item in items:
        print(f"{label}  {item}")
print(f"\n{len(errors)} errors, {len(warnings)} warnings.")
sys.exit(1 if errors else 0)
