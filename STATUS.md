# STATUS.md

## What was built

FAFSA Plain-English Guide — a beginner-friendly, step-by-step manual to navigating the Free Application for Federal Student Aid (FAFSA).

### Project structure

```
fafsa-plain-english-guide/
├── idea.md                 # Idea proposal with VERDICT: BUILD
├── README.md               # Project documentation with Usage section
├── LICENSE                 # MIT License (Copyright (c) 2026 Asdale Dynamics, LLC)
├── STATUS.md               # This file
├── docs/                   # Markdown source docs
│   ├── index.md            # Guide overview + table of contents
│   ├── 01-dependency-determination.md
│   ├── 02-parent-student-sections.md
│   ├── 03-expected-family-contribution.md
│   ├── 04-deadline-tracking.md
│   ├── 05-appeal-process.md
│   └── 06-renewal-tips.md
├── site/                   # Static HTML site
│   ├── index.html
│   ├── 01-dependency-determination.html
│   ├── 02-parent-student-sections.html
│   ├── 03-expected-family-contribution.html
│   ├── 04-deadline-tracking.html
│   ├── 05-appeal-process.html
│   ├── 06-renewal-tips.html
│   └── styles.css
└── tests/
    └── test_guide.py       # Pytest test suite
```

### Topics covered

1. **Dependency determination** — Dependent vs independent student classification
2. **Parent and student sections** — Who completes each section, IRS Direct Data Exchange, divorced/separated parents
3. **Expected Family Contribution** — SAI calculation, income/asset protection allowances, common misconceptions
4. **Deadline tracking** — Federal, state, and college deadlines, calendar setup, common pitfalls
5. **Appeal process** — Professional judgment appeals, documentation requirements, dependency overrides
6. **Renewal tips** — Filing FAFSA annually, prior-prior year tax rule, common renewal mistakes

## How to run it

### Read Markdown docs

```bash
cat docs/index.md
cat docs/01-dependency-determination.md
# ... etc for all 6 docs
```

### Open static HTML site

```bash
open site/index.html
# Or on Linux:
xdg-open site/index.html
```

### Serve locally

```bash
python3 -m http.server 8000 --directory site
# Then open http://localhost:8000
```

### Run automated tests

```bash
pytest tests/
```

## Verification results

All 9 tests pass:

| Test | Status |
|------|--------|
| test_docs_exist | PASSED |
| test_3000_words_total | PASSED |
| test_no_placeholder_content | PASSED |
| test_html_site_exists | PASSED |
| test_readme_usage_section | PASSED |
| test_license_exists | PASSED |
| test_readme_credit_asdale | PASSED |
| test_no_github_workflows | PASSED |
| test_idea_md_present | PASSED |

- **Word count**: 3000+ words across 6 docs
- **No stubs/TODOs/placeholder content**: Confirmed
- **LICENSE**: Contains exact line "Copyright (c) 2026 Asdale Dynamics, LLC"
- **README credits Asdale Dynamics, LLC**: Confirmed
- **No .github/workflows**: Confirmed

## Known gaps

- No live financial aid office contact database (users must contact their own college)
- State deadlines may change annually — users should verify on studentaid.gov
- No dynamic FAFSA estimator built in — links to official studentaid.gov estimator instead
- HTML pages are static (no search, no dark mode)

## About

Published by **Asdale Dynamics, LLC** (Indiana, formed October 2026).
MIT License. Copyright (c) 2026 Asdale Dynamics, LLC.