"""Parity and redirect-shell contract tests for biotec-line/.github."""

import re
from datetime import date, timedelta
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent

SOURCE_PATHS = {
    "root_readme": REPO_ROOT / "README.md",
    "profile_readme_en": REPO_ROOT / "profile" / "README.md",
    "profile_readme_de": REPO_ROOT / "profile" / "README_de.md",
    "llms": REPO_ROOT / "llms.txt",
    "changelog": REPO_ROOT / "CHANGELOG.md",
}
SOURCE_IDS = tuple(SOURCE_PATHS)
MOVED_REPOS = ("genotype-to-vcf", "VFDistiller")
ISO_DATE = r"\d{4}-\d{2}-\d{2}"
LAST_CHECK_PATTERNS = {
    "root_readme": rf"<!-- public-index-last-checked:\s*({ISO_DATE})\s*-->",
    "profile_readme_en": rf"<!-- last-checked:\s*({ISO_DATE})\s*-->",
    "profile_readme_de": rf"<!-- last-checked:\s*({ISO_DATE})\s*-->",
    "llms": rf"^## Last-checked:\s*({ISO_DATE})\s*$",
    "changelog": rf"<!-- last-checked:\s*({ISO_DATE})\s*-->",
}


def latest_changelog_section(text):
    """Return only the newest version section, excluding historical snapshots."""
    headings = list(re.finditer(rf"^## \[[^]]+\] - {ISO_DATE}\s*$", text, re.MULTILINE))
    assert headings, "No versioned changelog section found"
    end = headings[1].start() if len(headings) > 1 else len(text)
    return text[headings[0].start() : end]


def current_text(source_id, text):
    """Limit snapshot-like parsing to the current declaration."""
    return latest_changelog_section(text) if source_id == "changelog" else text


def extract_last_checked(source_id, text):
    matches = re.findall(
        LAST_CHECK_PATTERNS[source_id],
        current_text(source_id, text),
        flags=re.MULTILINE,
    )
    assert len(matches) == 1, f"Expected one last-checked marker in {source_id}, found {matches}"
    return matches[0]


def assert_last_checked_parity(contents):
    declared_dates = {
        source_id: extract_last_checked(source_id, contents[source_id])
        for source_id in SOURCE_IDS
    }
    assert len(set(declared_dates.values())) == 1, f"Last-checked mismatch: {declared_dates}"


@pytest.fixture(scope="module")
def file_contents():
    contents = {}
    for source_id, path in SOURCE_PATHS.items():
        assert path.is_file(), f"Required file missing: {path}"
        data = path.read_bytes()
        text = data.decode("utf-8")
        assert "\ufffd" not in text, f"Invalid UTF-8 character in {path}"
        contents[source_id] = text
    return contents


def test_sources_have_unique_addresses():
    relative_paths = [path.relative_to(REPO_ROOT).as_posix() for path in SOURCE_PATHS.values()]
    assert len(relative_paths) == 5
    assert len(set(relative_paths)) == len(relative_paths)
    assert SOURCE_PATHS["root_readme"] != SOURCE_PATHS["profile_readme_en"]


def test_markdown_fence_balance(file_contents):
    """Verify that all markdown files have balanced triple backticks."""
    for filename, text in file_contents.items():
        if SOURCE_PATHS[filename].suffix in (".md", ".txt"):
            matches = re.findall(r"^```", text, flags=re.MULTILINE)
            assert len(matches) % 2 == 0, f"Unbalanced code fences in {filename}: {len(matches)} count"


def test_check_timestamp_parity(file_contents):
    """Compare the last-checked values declared by all five sources."""
    assert_last_checked_parity(file_contents)


@pytest.mark.parametrize("source_id", SOURCE_IDS)
def test_check_timestamp_regression_isolated_per_source(file_contents, source_id):
    """Prove that an isolated marker drift is detected in every source."""
    current = extract_last_checked(source_id, file_contents[source_id])
    replacement = (date.fromisoformat(current) + timedelta(days=1)).isoformat()
    mutated_text, replacements = re.subn(
        LAST_CHECK_PATTERNS[source_id],
        lambda match: match.group(0).replace(match.group(1), replacement),
        file_contents[source_id],
        count=1,
        flags=re.MULTILINE,
    )
    assert replacements == 1
    mutated_contents = {**file_contents, source_id: mutated_text}
    with pytest.raises(AssertionError, match="Last-checked mismatch"):
        assert_last_checked_parity(mutated_contents)


@pytest.mark.parametrize("source_id", ("root_readme", "profile_readme_en", "profile_readme_de", "llms"))
def test_redirect_links_to_research_line(file_contents, source_id):
    """Verify canonical redirect links to research-line and moved tools."""
    text = file_contents[source_id]
    assert "https://github.com/research-line" in text
    for repo in MOVED_REPOS:
        assert f"https://github.com/research-line/{repo}" in text
        assert f"https://github.com/biotec-line/{repo}" not in text


def test_profile_language_cross_links(file_contents):
    assert 'href="README_de.md"' in file_contents["profile_readme_en"]
    assert 'href="README.md"' in file_contents["profile_readme_de"]


def test_research_use_boundary_disclaimer(file_contents):
    """Verify that Research Use Only boundary is stated."""
    assert "Research Use Only" in file_contents["profile_readme_en"]
    assert "Forschungszwecke" in file_contents["profile_readme_de"]
    assert "Not for clinical or diagnostic use" in file_contents["llms"]


def test_umlauts_in_german_sections(file_contents):
    """Verify genuine German umlauts and sharp s in German surfaces."""
    for source_id in ("profile_readme_en", "profile_readme_de"):
        text = file_contents[source_id]
        assert "Forschungszwecke" in text
        assert "ausschließlich" in text
