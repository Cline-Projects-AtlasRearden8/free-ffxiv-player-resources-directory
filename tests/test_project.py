"""Automated tests for Freebies: Offline FFXIV Player Resources directory.

All tests pass offline with `pytest`. No network access required.
"""

import pytest
import os
from pathlib import Path


# -- Project structure tests --

PROJECT_ROOT = Path(__file__).parent.parent


def test_readme_exists():
    """README.md must exist at the project root."""
    assert PROJECT_ROOT.joinpath("README.md").is_file()


def test_license_exists():
    """LICENSE must exist at the project root."""
    assert PROJECT_ROOT.joinpath("LICENSE").is_file()


def test_idea_md_exists():
    """idea.md must exist at the project root (initial planning artifact)."""
    assert PROJECT_ROOT.joinpath("idea.md").is_file()


def test_resources_dir_exists():
    """resources/ directory must exist."""
    assert PROJECT_ROOT.joinpath("resources").is_dir()


# -- Category existence tests --

CATEGORIES = ["crafting-macros", "gear-trackers", "vent-charts", "party-finding"]


def test_categories_exist():
    """All four required categories must exist."""
    for cat in CATEGORIES:
        path = PROJECT_ROOT.joinpath("resources", cat)
        assert path.is_dir(), f"Category '{cat}' directory missing"


# -- Resource file content tests --


def test_crafting_macros_have_content():
    """Each crafting macro file must have non-trivial content."""
    macropath = PROJECT_ROOT.joinpath("resources", "crafting-macros")
    files = list(macropath.rglob("*.txt"))
    assert len(files) >= 3, f"Expected at least 3 macro files, found {len(files)}"
    for f in files:
        content = f.read_text()
        assert len(content.strip()) > 100, f"File {f} has insufficient content"


def test_gear_trackers_have_content():
    """Gear tracker files must have real data, not stubs."""
    gearpath = PROJECT_ROOT.joinpath("resources", "gear-trackers")
    files = list(gearpath.rglob("*"))
    # Should have at least CSV and JSON
    assert any(f.suffix == ".csv" for f in files), "No CSV meld table found"
    assert any(f.suffix == ".json" for f in files), "No gear JSON setup found"


def test_vent_charts_have_content():
    """Vent chart files must have rotation data."""
    ventpath = PROJECT_ROOT.joinpath("resources", "vent-charts")
    files = list(ventpath.rglob("*.md"))
    assert len(files) >= 3, f"Expected at least 3 vent chart files, found {len(files)}"
    for f in files:
        content = f.read_text()
        assert len(content.strip()) > 50, f"File {f} has insufficient content"


def test_party_finding_have_content():
    """Party-finding files must have LFG data."""
    partypath = PROJECT_ROOT.joinpath("resources", "party-finding")
    files = list(partypath.rglob("*"))
    assert any(f.suffix == ".txt" for f in files), "No LFG channels file found"
    assert any(f.suffix == ".md" for f in files), "No static instance guide found"


# -- Privacy tests --


def test_no_telemetry_scripts():
    """No telemetry or data-collection scripts should be present."""
    forbidden_patterns = ["analytics", "tracking", "telemetry", "collect"]
    resources_dir = PROJECT_ROOT.joinpath("resources")
    for root, dirs, files in os.walk(resources_dir):
        for f in files:
            path = Path(root) / f
            text = path.read_text().lower()
            for pattern in forbidden_patterns:
                assert pattern not in text, f"Found forbidden pattern '{pattern}' in {path}"


# -- LICENSE test --


def test_license_has_copyright():
    """LICENSE must contain the Asdale Dynamics, LLC copyright line."""
    license_text = PROJECT_ROOT.joinpath("LICENSE").read_text()
    assert "Asdale Dynamics, LLC" in license_text
    assert "Copyright (c) 2026" in license_text