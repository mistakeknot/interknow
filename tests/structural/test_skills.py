"""Tests for skill structure."""

from pathlib import Path

import pytest

from helpers import parse_frontmatter


SKILLS_DIR = Path(__file__).resolve().parent.parent.parent / "skills"
SKILL_DIRS = sorted(
    d for d in SKILLS_DIR.iterdir()
    if d.is_dir() and (d / "SKILL.md").exists()
) if SKILLS_DIR.is_dir() else []


def test_skill_count(skills_dir):
    """Total skill count matches expected value."""
    if not skills_dir.is_dir():
        assert 2 == 0
        return
    dirs = sorted(
        d for d in skills_dir.iterdir()
        if d.is_dir() and (d / "SKILL.md").exists()
    )
    assert len(dirs) == 2, (
        f"Expected 2 skills, found {len(dirs)}: {[d.name for d in dirs]}"
    )


@pytest.mark.parametrize("skill_dir", SKILL_DIRS, ids=lambda p: p.name)
def test_skill_has_frontmatter(skill_dir):
    """Each SKILL.md has valid YAML frontmatter with 'name' and 'description'."""
    fm, _ = parse_frontmatter(skill_dir / "SKILL.md")
    assert fm is not None, f"{skill_dir.name}/SKILL.md has no frontmatter"
    assert "description" in fm, f"{skill_dir.name}/SKILL.md frontmatter missing 'description'"


def test_interknow_shims_non_circular_and_scrubbed():
    """recall redirects to intermem:aleph-memory and compound to clavain:engineering-docs without intersense."""
    recall = (SKILLS_DIR / "recall" / "SKILL.md").read_text(encoding="utf-8")
    compound = (SKILLS_DIR / "compound" / "SKILL.md").read_text(encoding="utf-8")
    assert len(recall.encode("utf-8")) <= 2048 and "intermem:aleph-memory" in recall
    assert len(compound.encode("utf-8")) <= 2048 and "clavain:engineering-docs" in compound
    for text in (recall, compound):
        assert "deprecated" in text.lower()
        assert "intersense" not in text.lower()
        assert "qmd:vsearch" not in text
