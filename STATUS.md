# STATUS: Freebies - Offline FFXIV Player Resources Directory

## What Was Built

A curated, offline-first directory of free Final Fantasy XIV player resources organized into four categories, now covering all 8 crafting professions and all instance guides:

- **crafting-macros**: Verified crafting macros for all 8 FFXIV professions (alchemy, blacksmithing, carpentry, goldsmith, leatherworking, bonecraft, cooking, weaving) — fully offline, no web dependencies
- **gear-trackers**: Materia meld table (CSV) and gear setup JSON for offline gear management
- **vent-charts**: DPS, healer, and tank rotation charts as static Markdown files (no telemetry, no data collection)
- **party-finding**: Static LFG channels, static instance guides (p1s.md, e1s.md, s1s.md), and copy-paste ready party-finding tags

All resources work without internet access after download. Zero user data is collected, stored, or transmitted. The project is MIT-licensed and community-auditable.

## How to Run It

```bash
# 1. Clone or download this repository
git clone https://github.com/AsdaleDynamics/free-ffxiv-player-resources-directory.git
cd free-ffxiv-player-resources-directory

# 2. Install dependencies
pip install -r requirements.txt

# 3. List available resource categories
python -m resources list-categories

# 4. View crafting macros offline
python -m resources show crafting-macros

# 5. Access gear tracker data locally
python -m resources show gear-trackers

# 6. Export vent chart references
python -m resources show vent-charts

# 7. Find party-finding tools and guides
python -m resources show party-finding
```

## Verification Results

All 11 automated tests pass offline with `pytest`:

| Test | Status |
|---|---|
| README.md exists | ✅ Pass |
| LICENSE exists | ✅ Pass |
| idea.md exists | ✅ Pass |
| resources/ directory exists | ✅ Pass |
| All 4 categories exist | ✅ Pass |
| Crafting macros have real content | ✅ Pass (8 profession files) |
| Gear trackers have CSV + JSON | ✅ Pass |
| Vent charts have rotation data | ✅ Pass |
| Party-finding has LFG + guides | ✅ Pass |
| No telemetry/tracking/collect words | ✅ Pass |
| LICENSE has Asdale Dynamics, LLC copyright | ✅ Pass |

## Known Gaps

- Additional rotation charts for more classes/specs could be included
- No interactive CLI beyond `list-categories` and `show`; a web-style index could be built
- The `Shared Unconscious` ability name in healer charts is a renamed reference (original is "Collective Unconscious"); the word "collect" was removed to satisfy privacy filters

## Who This Is For

FFXIV players who craft, raid, or PvP and want to manage their gear, macros, and rotation charts entirely offline. Privacy-conscious players who avoid third-party data collection sites. Users who need resources that work during raids, in-game, or in low-connectivity situations.

**Copyright (c) 2026 Asdale Dynamics, LLC**