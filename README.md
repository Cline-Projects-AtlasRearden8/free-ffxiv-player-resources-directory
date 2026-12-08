# Freebies: Offline FFXIV Player Resources

**Curated directory of free offline tools for Final Fantasy XIV players.**  
All resources listed here work without internet access after initial download, collect no user data, and are privacy-conscious alternatives to third-party sites.

---

## Table of Contents

1. [Installation](#installation)
2. [Usage](#usage)
3. [Categories](#categories)
4. [Privacy](#privacy)
5. [Contributing](#contributing)

---

## Installation

Copy-paste these commands to get the project running locally:

```bash
# Clone the repository
git clone https://github.com/AsdaleDynamics/free-ffxiv-player-resources-directory.git

# Change into the directory
cd free-ffxiv-player-resources-directory

# Install dependencies
pip install -r requirements.txt

# Run the resource linter to verify all offline resources
python -m resources lint

# Run automated tests
pytest
```

---

## Usage

After installation, explore the curated resources:

```bash
# List all available resource categories
python -m resources list-categories

# View crafting macros offline
python -m resources show macros

# Access gear tracker data locally
python -m resources show gear-trackers

# Export vent chart references
python -m resources show vent-charts

# Find party-finding tools and guides
python -m resources show party-finding
```

---

## Categories

The directory is split into four curated categories, all designed for offline, privacy-first use:

| Category | Description | Offline Capable |
|---|---|---|
| **crafting-macros** | User-contributed and vetted crafting macros for all 8 FFXIV professions: alchemy, blacksmithing, carpentry, goldsmith, leatherworking, bonecraft, cooking, and weaving. No web dependencies. | ✅ |
| **gear-trackers** | Materia meld tables, stat spreadsheets, and gear optimization files that work completely locally. | ✅ |
| **vent-charts** | DPS, healer, and tank rotation charts as static Markdown files. | ✅ |
| **party-finding** | Pre-made group finder listings, static LFG channels, and static instance guides without external API calls. | ✅ |

Each category lives in its own subdirectory with resource files and a `lint` script to validate file integrity.

---

## Privacy

- **No analytics, no tracking, no telemetry.** Zero data is sent to any third party.
- All resources are static files (Markdown, CSV, JSON) that work immediately after download.
- No accounts, no logins, no cloud sync required.
- The project is MIT-licensed so the community can fork, audit, and host independently.

---

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines. All contributions must be fully offline, privacy-first, and free of data-collection frameworks.

---

**Copyright (c) 2026 Asdale Dynamics, LLC**

This project is MIT-licensed. See [LICENSE](LICENSE) for details.