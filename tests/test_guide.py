"""Automated tests for the FAFSA Plain-English Guide."""
import os
import pathlib

import pytest

BASE_DIR = pathlib.Path(__file__).parent.parent.resolve()


def test_docs_exist():
    """All 6 required guide docs must exist."""
    expected = [
        "docs/index.md",
        "docs/01-dependency-determination.md",
        "docs/02-parent-student-sections.md",
        "docs/03-expected-family-contribution.md",
        "docs/04-deadline-tracking.md",
        "docs/05-appeal-process.md",
        "docs/06-renewal-tips.md",
    ]
    for doc in expected:
        p = BASE_DIR / doc
        assert p.exists(), f"Missing doc: {doc}"
        assert p.stat().st_size > 0, f"Empty doc: {doc}"


def test_3000_words_total():
    """Combined doc content must be 3000+ words."""
    total = 0
    for doc in [
        "docs/index.md",
        "docs/01-dependency-determination.md",
        "docs/02-parent-student-sections.md",
        "docs/03-expected-family-contribution.md",
        "docs/04-deadline-tracking.md",
        "docs/05-appeal-process.md",
        "docs/06-renewal-tips.md",
    ]:
        p = BASE_DIR / doc
        contents = p.read_text()
        words = len(contents.split())
        total += words
    assert total >= 3000, f"Only {total} words — need 3000+"


def test_no_placeholder_content():
    """Docs must not contain stubs like TODO, FIXME, or placeholder markers."""
    for doc in [
        "docs/index.md",
        "docs/01-dependency-determination.md",
        "docs/02-parent-student-sections.md",
        "docs/03-expected-family-contribution.md",
        "docs/04-deadline-tracking.md",
        "docs/05-appeal-process.md",
        "docs/06-renewal-tips.md",
    ]:
        p = BASE_DIR / doc
        contents = p.read_text()
        low = ["todo", "fixme", "placeholder", "lorem ipsum", "TBD", "TBC"]
        for low_word in low:
            assert low_word.lower() not in contents.lower(), (
                f"Placeholder found in {doc}: '{low_word}'"
            )


def test_html_site_exists():
    """Static HTML site must have all 6 pages plus index."""
    expected = ["site/index.html"] + [
        "site/01-dependency-determination.html",
        "site/02-parent-student-sections.html",
        "site/03-expected-family-contribution.html",
        "site/04-deadline-tracking.html",
        "site/05-appeal-process.html",
        "site/06-renewal-tips.html",
    ]
    for f in expected:
        p = BASE_DIR / f
        assert p.exists(), f"Missing HTML: {f}"


def test_readme_usage_section():
    """README must have a Usage section with copy-paste commands."""
    readme = BASE_DIR / "README.md"
    assert readme.exists(), "README.md missing"
    contents = readme.read_text()
    assert "Usage" in contents, "README missing 'Usage' section"
    assert "copy-paste" in contents.lower() or "command" in contents.lower(), (
        "README Usage section must include copy-paste commands"
    )


def test_license_exists():
    """LICENSE must exist with correct copyright line."""
    lic = BASE_DIR / "LICENSE"
    assert lic.exists(), "LICENSE.md missing"
    contents = lic.read_text()
    assert "Copyright (c) 2026 Asdale Dynamics, LLC" in contents, (
        "LICENSE must contain 'Copyright (c) 2026 Asdale Dynamics, LLC'"
    )


def test_readme_credit_asdale():
    """README must credit Asdale Dynamics, LLC."""
    readme = BASE_DIR / "README.md"
    assert readme.exists(), "README.md missing"
    contents = readme.read_text()
    assert "Asdale Dynamics, LLC" in contents, (
        "README must credit Asdale Dynamics, LLC"
    )


def test_no_github_workflows():
    """No .github/workflows directory should exist."""
    g = BASE_DIR / ".github" / "workflows"
    assert not g.exists(), "Found .github/workflows — not allowed"


def test_idea_md_present():
    """idea.md must exist with required labeled lines."""
    idea = BASE_DIR / "idea.md"
    assert idea.exists(), "idea.md missing"
    contents = idea.read_text()
    required_labels = [
        "Problem:",
        "Who:",
        "Today:",
        "Alternatives:",
        "Why this wins:",
    ]
    for label in required_labels:
        assert label in contents, f"idea.md missing required label: '{label}'"
    # VERDICT must be last line
    lines = [l.strip() for l in contents.strip().split("\n")]
    verdict_line = lines[-1]
    assert verdict_line.startswith("VERDICT:"), (
        f"idea.md last line must be VERDICT: BUILD or VERDICT: REJECT, got: {verdict_line}"
    )