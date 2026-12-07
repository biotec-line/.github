# Changelog - biotec-line/.github

All notable changes to the `biotec-line` organization profile and shared community files will be documented in this file.

## [1.1.0] - 2026-12-07

<!-- last-checked: 2026-12-07 -->

### Redirect Shell Migration to `research-line`
- **Moved to `research-line`:** Transferred `genotype-to-vcf` (`https://github.com/research-line/genotype-to-vcf`) and `VFDistiller` (`https://github.com/research-line/VFDistiller`) to [`research-line`](https://github.com/research-line).
- **Redirect Profile:** Converted `profile/README.md` (EN + DE), `profile/README_de.md`, `README.md`, and `llms.txt` into a concise redirect shell reflecting `0` active domain repositories remaining in `biotec-line`.
- **Parity Tests:** Updated `tests/test_profile_parity.py` to enforce the redirect-shell contract and guard against stale `biotec-line/genotype-to-vcf` or `biotec-line/VFDistiller` links.

## [Unreleased] - 2026-10-31

### Maintenance, Discoverability, Design & Index Sync
- **Repository Index Refresh:** Re-verified public repository catalog for `biotec-line` via GitHub API on 2026-10-31. The organization holds exactly 3 repositories in total and all 3 are public (`.github`, `genotype-to-vcf`, `VFDistiller`); all 3 appear in `profile/README.md`, `profile/README_de.md`, root `README.md`, and `llms.txt`. No public repository is missing from the index and no private repository exists that could leak.
- **Push Metadata & Activity Updated:** Synchronized latest public push timestamps from live GitHub metadata: `.github` (`2026-10-31`), `genotype-to-vcf` (`2026-10-25`), `VFDistiller` (`2026-10-15`). Activity tables are now ordered by recency in all four index surfaces.
- **Design & Layout Enhancements:** Refined the Tool Showcase layout in both `profile/README.md` and `profile/README_de.md` with explicit spacing and responsive banner cards (width 700px, 16px bottom separation) for a clean, professional aesthetic on GitHub.
- **Discoverability & Search Expansion:** Expanded curated search phrases across `profile/README.md`, `profile/README_de.md`, and `llms.txt` with targeted DTC genetics and bioinformatics queries (AncestryDNA conversion, offline ClinVar pathogenicity review, privacy-preserving variant analysis, BCFtools alternative, offline whole exome filtering).
- **genotype-to-vcf Highlights:** Documented latest updates including v1.0.3 release, privacy disclosures (dbSNP network transparency, omitted inferred sex in progress logs), native Windows CI, PySide6 GUI, and headless CLI.
- **VFDistiller Security & SBOM Updates:** Documented latest project updates including Level 1 SBOM text-companion, multi-host lock defense, CI lifecycle workflows, clipboard TSV export alignment fix, defensive db checks, and accessibility dialog improvements.
- **Badges & Bilingual Parity:** Verified 1:1 badge parity between English (`Verified 2026-10-31`) and German (`Geprüft 2026-10-31`) profiles.
- **Last-Checked Timestamps:** Synchronized `<!-- last-checked: 2026-10-31 -->` across `profile/README.md`, `profile/README_de.md`, root `README.md`, and `llms.txt`.

## [1.0.8] - 2026-09-29

### Maintenance, Discoverability & Index Sync
- **Repository Index Refresh:** Re-verified public repository catalog for `biotec-line` via GitHub API on 2026-09-29. The organization holds exactly 3 repositories in total and all 3 are public (`.github`, `genotype-to-vcf`, `VFDistiller`); all 3 appear in `profile/README.md`, `profile/README_de.md`, root `README.md`, and `llms.txt`. No public repository is missing from the index and no private repository exists that could leak.
- **Push Metadata & Activity Updated:** Synchronized latest public push timestamps from live GitHub metadata: `VFDistiller` (`2026-09-29`), `.github` (`2026-09-29`), `genotype-to-vcf` (`2026-09-26`). Activity tables are now ordered by recency in all four index surfaces.
- **VFDistiller Hardening & Feature Highlights:** Synchronized latest project updates including Level 1 SBOM text-companion, multi-host lock defense, CI lifecycle workflows, clipboard TSV export alignment fix, defensive db checks, and accessibility dialog improvements.
- **genotype-to-vcf Highlights:** Documented latest updates including PEP 621 metadata alignment, CI workflows, SBOM and contract tests, and verified banner asset integration.
- **Badges & Bilingual Parity:** Verified 1:1 badge parity between English (`Verified 2026-09-29`) and German (`Geprüft 2026-09-29`) profiles.
- **Last-Checked Timestamps:** Synchronized `<!-- last-checked: 2026-09-29 -->` across `profile/README.md`, `profile/README_de.md`, root `README.md`, and `llms.txt`.
- **Automated Profile Parity Testing:** Full contract suite in `tests/test_profile_parity.py` re-run green (24 passed).

## [1.0.7] - 2026-09-23

### Maintenance, Discoverability & Index Sync
- **Repository Index Refresh:** Re-verified public repository catalog for `biotec-line` via GitHub API on 2026-09-23. The organization holds exactly 3 repositories in total and all 3 are public (`.github`, `genotype-to-vcf`, `VFDistiller`); all 3 appear in `profile/README.md`, `profile/README_de.md`, root `README.md`, and `llms.txt`. No public repository is missing from the index and no private repository exists that could leak.
- **Push Metadata & Activity Updated:** Synchronized latest public push timestamps from live GitHub metadata: `genotype-to-vcf` (`2026-09-22`), `VFDistiller` (`2026-09-21`), `.github` (`2026-09-20`). Activity tables are now ordered by recency in all four index surfaces.
- **Completeness Statement:** Added an explicit "total = public, index complete" statement to the English profile, the German profile, the root README, and `llms.txt`, so that the register claim is verifiable rather than implicit.
- **Badges & Bilingual Parity:** Added `Security SLA 48h Response` and `Verified 2026-09-23` badges to the English profile and their German counterparts (`Sicherheits-SLA 48h Reaktion`, `Geprüft 2026-09-23`) to `profile/README_de.md`, preserving 1:1 badge parity between both language versions.
- **Discoverability / SEO:** Extended GitHub topics on `biotec-line/VFDistiller` from 16 to 20 to close the topic gap against `genotype-to-vcf` and `.github` (both already at 20/20).
- **Last-Checked Timestamps:** Synchronized `<!-- last-checked: 2026-09-23 -->` across `profile/README.md`, `profile/README_de.md`, root `README.md`, and `llms.txt`.
- **Automated Profile Parity Testing:** Full contract suite in `tests/test_profile_parity.py` re-run green (24 passed).

## [1.0.6] - 2026-09-19

### Maintenance, Discoverability & Index Sync
- **Repository Index Refresh:** Re-verified public repository catalog for `biotec-line` via GitHub API on 2026-09-19. All 3 public repositories (`.github`, `genotype-to-vcf`, `VFDistiller`) are 100% accounted for and mapped; no unlisted or private repos exist in this organization.
- **Push Metadata & Activity Updated:** Updated latest public push timestamp for `.github` (`2026-09-19`), confirming `VFDistiller` (`2026-09-18`) and `genotype-to-vcf` (`2026-08-05`).
- **VFDistiller Feature Highlights:** Documented latest `VFDistiller` advances including keyboard accessibility (a11y shortcuts dialog `?`/`F1`, table `Enter` activation), multi-resolution branding suite (1024x1024 master, 7-layer ICOs, PWA suite, Store tiles), runtime icon bindings, and 18-point bilingual navigation parity.
- **Bilingual Language Switcher:** Added prominent language bars (`[🇬🇧 English](README.md) | [🇩🇪 Deutsche Version](README_de.md)`) to both English and German profile headers.
- **Last-Checked Timestamps:** Synchronized `<!-- last-checked: 2026-09-19 -->` across `profile/README.md`, `profile/README_de.md`, root `README.md`, and `llms.txt`.
- **Automated Profile Parity Testing:** Validated full test suite in `tests/test_profile_parity.py` with 24 passing contract tests.

## [1.0.5] - 2026-09-09

### Maintenance, Discoverability & Index Sync
- **Repository Index Refresh:** Re-verified public repository catalog for `biotec-line` via GitHub API on 2026-09-09. All 3 public repositories (`.github`, `genotype-to-vcf`, `VFDistiller`) are 100% accounted for and mapped; no unlisted or private repos exist in this organization.
- **Push Metadata & Activity Updated:** Updated latest public push timestamp for `.github` (`2026-09-09`), confirming `VFDistiller` (`2026-08-14`) and `genotype-to-vcf` (`2026-08-05`).
- **Ecosystem Parity & Cross-Linking:** Synchronized sister organization tables across English/German profile READMEs and `llms.txt` to include `um-bruch` alongside `open-bricks`, `research-line`, `ellmos-ai`, `doc-bricks`, `dev-bricks`, `file-bricks`, `entertain-and-more`, `assistassets-ai`, and `lukisch`.
- **Mermaid Syntax Hardening:** Quoted node and edge labels containing slashes, brackets, and parentheses strictly according to `HOOK-BANNER-ASSET-01` to ensure robust GitHub rendering.
- **Badges & Visual Identity:** Added cross-platform support badge (`Platform: Windows | macOS | Linux`) to English and German profile headers.
- **Search & SEO Optimization:** Added high-relevance search phrases (`DTC genomics local-first`, `23andMe VCF converter python`, `gnomAD offline variant filtering`, `local FASTA reference matching`) across READMEs and `llms.txt`.
- **Last-Checked Timestamps:** Synchronized `<!-- last-checked: 2026-09-09 -->` across `profile/README.md`, `profile/README_de.md`, root `README.md`, and `llms.txt`.
- **Automated Profile Parity Testing:** Enhanced `tests/test_profile_parity.py` with distinct root/profile file keys, updated 2026-09-09 date assertions, and verified 10-org ecosystem cross-linking.

## [1.0.4] - 2026-08-21

### Maintenance, Discoverability & Index Sync
- **Repository Index Refresh:** Re-verified public repository catalog for `biotec-line` via GitHub API on 2026-08-21. All 3 public repositories (`.github`, `genotype-to-vcf`, `VFDistiller`) are 100% accounted for and mapped; no unlisted or private repos exist in this organization.
- **Push Metadata & Activity Updated:** Updated latest public push timestamps: `VFDistiller` (`2026-08-14`), `genotype-to-vcf` (`2026-08-05`), and `.github` (`2026-08-21`).
- **Ecosystem Matrix & Cross-Linking:** Expanded ecosystem matrix across English and German profile READMEs and `llms.txt` to include `entertain-and-more` and `assistassets-ai` alongside `open-bricks`, `research-line`, `ellmos-ai`, `doc-bricks`, `dev-bricks`, `file-bricks`, and `lukisch`.
- **Search & SEO Optimization:** Added high-relevance search keywords (`GRCh37 GRCh38 auto-detection Python`, `bioinformatics local-first open-source`) across READMEs and `llms.txt`.
- **Last-Checked Timestamps:** Synchronized `<!-- last-checked: 2026-08-21 -->` across `profile/README.md`, `profile/README_de.md`, root `README.md`, and `llms.txt`.
- **Automated Profile Parity Testing:** Added automated test suite `tests/test_profile_parity.py` validating UTF-8 encoding, fence balance, timestamp parity, repository mapping, and cross-linking invariants.

## [1.0.3] - 2026-08-06

### Maintenance & Index Sync
- **Repository Index Refresh:** Re-verified public repository catalog for `biotec-line` via GitHub API on 2026-08-06. All 3 public repositories (`.github`, `genotype-to-vcf`, `VFDistiller`) are 100% accounted for; no private repositories exist in this organization.
- **Push Metadata Updated:** Updated latest public push timestamps: `VFDistiller` (`2026-08-05`), `genotype-to-vcf` (`2026-08-05`), and `.github` (`2026-08-06`).
- **Tool Showcase:** Added a banner-link showcase (`## Tool Showcase` / `## Tool-Vitrine`) for `genotype-to-vcf` and `VFDistiller` to `profile/README.md` and `profile/README_de.md`, using each repository's `assets/banner.svg`.
- **Last-Checked Timestamps:** Synchronized `<!-- last-checked: 2026-08-06 -->` across `profile/README.md`, `profile/README_de.md`, root `README.md`, and `llms.txt`.

## [1.0.2] - 2026-08-02

### Maintenance, SEO & Profile Enhancement
- **Repository Index Refresh:** Re-verified public repository catalog for `biotec-line` via GitHub API on 2026-08-02. All 3 public repositories (`.github`, `genotype-to-vcf`, `VFDistiller`) are 100% accounted for and mapped.
- **Push Metadata Updated:** Updated latest public push timestamps: `VFDistiller` (`2026-07-31`), `genotype-to-vcf` (`2026-07-30`), and `.github` (`2026-08-02`).
- **Design & Badge Enhancements:** Added Standards badges (`VCF 4.2 | gVCF`) and Genome Build badges (`GRCh37 | GRCh38`) to English and German profile READMEs. Enhanced Mermaid diagram styling and discovery search terms.
- **Last-Checked Timestamps:** Synchronized `<!-- last-checked: 2026-08-02 -->` across `profile/README.md`, `profile/README_de.md`, root `README.md`, and `llms.txt`.

## [1.0.1] - 2026-07-30

### Maintenance & Index Sync
- **Repository Index Refresh:** Re-verified public repository catalog for `biotec-line` via GitHub API on 2026-07-30. All 3 public repositories (`.github`, `genotype-to-vcf`, `VFDistiller`) are fully mapped and accounted for.
- **Push Metadata & Ecosystem Branding:** Updated latest public push timestamp for `.github` (`2026-07-30`). Added `open-bricks` umbrella ecosystem shields badges to English and German profile READMEs.
- **Last-Checked Timestamps:** Synchronized `<!-- last-checked: 2026-07-30 -->` across `profile/README.md`, `profile/README_de.md`, root `README.md`, and `llms.txt`.

## [1.0.0] - 2026-07-27

### Maintenance & Index Sync
- **Repository Index Refresh:** Verified public repository catalog for `biotec-line` via GitHub API on 2026-07-27. Total 3 public repositories (`.github`, `genotype-to-vcf`, `VFDistiller`).
- **Push Metadata Updated:** Updated latest public push timestamp for `genotype-to-vcf` (`2026-07-26`) and `.github` (`2026-07-27`).
- **Last-Checked Timestamps:** Synchronized `<!-- last-checked: 2026-08-02 -->` across `profile/README.md`, `profile/README_de.md`, root `README.md`, and `llms.txt`.
