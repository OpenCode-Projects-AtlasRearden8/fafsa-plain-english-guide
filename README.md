# FAFSA Plain-English Guide

A beginner-friendly, step-by-step manual to navigating the Free Application for Federal Student Aid (FAFSA) — covering dependency determination, parent/student sections, expected family contribution, deadline tracking, the appeal process, and renewal tips.

Written in plain English by **Asdale Dynamics, LLC** (Indiana, formed October 2026).

## Overview

This guide helps parents and students who pay $100+ consultants or miss aid deadlines. Today they cope by hiring pros, guessing, or leaving money on the table each year. This manual is free, local-first, and jargon-free.

## Guide Structure

| Document | Topic |
|----------|-------|
| `docs/index.md` | Guide overview and table of contents |
| `docs/01-dependency-determination.md` | Who counts as dependent vs independent |
| `docs/02-parent-student-sections.md` | Student and parent sections, divorced parents, IRS data exchange |
| `docs/03-expected-family-contribution.md` | EFC/SAI calculation and financial need |
| `docs/04-deadline-tracking.md` | Federal, state, and college deadlines |
| `docs/05-appeal-process.md` | Professional judgment appeals and dependency overrides |
| `docs/06-renewal-tips.md` | Filing a new FAFSA every year |

## Usage

Read the Markdown docs or open the static HTML site locally. All commands below are copy-paste ready.

### Option 1: Read Markdown docs directly

```bash
# View the guide index
cat docs/index.md

# Read any section
cat docs/01-dependency-determination.md
cat docs/02-parent-student-sections.md
cat docs/03-expected-family-contribution.md
cat docs/04-deadline-tracking.md
cat docs/05-appeal-process.md
cat docs/06-renewal-tips.md
```

### Option 2: Open the static HTML site in your browser

```bash
# Open the guide index
open site/index.html

# Open any HTML page
open site/01-dependency-determination.html
open site/02-parent-student-sections.html
open site/03-expected-family-contribution.html
open site/04-deadline-tracking.html
open site/05-appeal-process.html
open site/06-renewal-tips.html
```

On Linux, replace `open` with `xdg-open`:

```bash
xdg-open site/index.html
```

### Option 3: Serve the site locally

```bash
# Python 3
python3 -m http.server 8000 --directory site

# Then open http://localhost:8000 in your browser
```

### Option 4: Run automated tests

```bash
pytest tests/
```

## About

**Asdale Dynamics, LLC** is an Indiana-based author and education company founded by Dylan Asdale, a registered nurse turned AI author. We create beginner-friendly education materials, books, and practical tools written in plain English — "like a friend would." Learn more at dylanasdale.github.io.

This guide focuses on accessible life-admin helpers: paperwork organizers, budgeting, and low-energy productivity resources.

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC.