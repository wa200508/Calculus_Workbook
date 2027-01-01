# Calculus for electrical engineers

A graduate calculus workbook with 86 mixed problems and 24 reference
exercises. The opening problems use functions and integrals that occur
in electrical engineering. No specialized engineering training is required.

**PDF downloads** · [18 revised problems, 41 pages](docs/review-copies/626dc30/calculus-review.pdf)
· [Full workbook, 274 pages](docs/review-copies/626dc30/calculus-workbook.pdf)
· [110 worksheets without solutions](docs/review-copies/626dc30/calculus-worksheets.pdf)

## Practice on this branch

Start with [a common zero](ELECTRICAL_ENGINEERING.md#e2-001--behavior-near-a-common-zero)
or choose a pair from the [introduction](INTRODUCTION.md). Each problem
has three hints and a worked solution. The [local preview](#preview-locally)
keeps the hints and solutions closed until you choose to reveal them.

Choose **Worksheet PDF** to print the question with space for your work.
**Book PDF with solution** gives the corresponding pages from the same
edition. The downloads page includes all 110 worksheets in one PDF and
a ZIP of 113 numbered files. Sort those files by name to assemble the book.

Run `pnpm content` with the [print tools](docs/DEVELOPMENT.md#printable-problems)
installed to build the book and print set in `site/public/downloads/print/`.
Run `python3 scripts/build_receiver_review.py --all` for the 18 revised problems.
Omit `--all` for the opening twelve.

## How the problems connect

| First problem | Change one assumption | Question to carry forward |
|---|---|---|
| [E2-001](ELECTRICAL_ENGINEERING.md#e2-001--behavior-near-a-common-zero) | [E2-002](ELECTRICAL_ENGINEERING.md#e2-002--a-movable-zero-on-a-fixed-interval) | Does a good local approximation settle a question about a whole interval? |
| [E2-003](ELECTRICAL_ENGINEERING.md#e2-003--two-bounds-on-one-product) | [E2-004](ELECTRICAL_ENGINEERING.md#e2-004--a-coefficient-that-changes-the-feasible-interval) | When do two bounds stop overlapping? |
| [E2-005](ELECTRICAL_ENGINEERING.md#e2-005--a-small-difference-at-large-arguments) | [E2-006](ELECTRICAL_ENGINEERING.md#e2-006--an-integral-and-two-orders-of-limits) | Can a function vanish pointwise while its integral stays large? |
| [E2-007](ELECTRICAL_ENGINEERING.md#e2-007--the-length-of-an-average) | [E2-008](ELECTRICAL_ENGINEERING.md#e2-008--unequal-weights-on-a-circle) | Which sums of rotating vectors vanish? |
| [E2-009](ELECTRICAL_ENGINEERING.md#e2-009--two-approximations-to-a-constant) | [E2-010](ELECTRICAL_ENGINEERING.md#e2-010--the-same-points-in-a-different-order) | When can a difference of averages remove a shared term? |
| [E2-011](ELECTRICAL_ENGINEERING.md#e2-011--one-bound-and-a-changing-exponent) | [E2-012](ELECTRICAL_ENGINEERING.md#e2-012--a-moving-lower-limit-in-a-repeated-integral) | Which limits survive a growing exponent? |
| [E1-001](ENGINEERING.md#e1-001--a-first-maximum-and-a-limiting-maximum) | [E1-002](ENGINEERING.md#e1-002--equal-areas-over-unequal-intervals) | How much can a maximum change with the integral held fixed? |
| [E1-003](ENGINEERING.md#e1-003--where-an-average-belongs) | [E1-004](ENGINEERING.md#e1-004--two-averages-with-the-same-midpoint) | Can two centered averages disagree? |
| [E1-005](ENGINEERING.md#e1-005--a-difference-that-tends-to-zero) | [E1-006](ENGINEERING.md#e1-006--the-larger-of-two-coordinates) | Which combination of two coordinates is sensitive to a parameter? |

The optional **Interactive test stand** shows applications of the last
three pairs to heating, force measurements and motion. All the problems
and solutions can be read independently of the demonstration.

## Original release · v0.4.0-beta.1

[Published practice index](https://wa200508.github.io/Calculus_Workbook/practice.html) ·
[Reference exercises](https://wa200508.github.io/Calculus_Workbook/reference-exercises.html) ·
[Print the published set](https://wa200508.github.io/Calculus_Workbook/downloads.html#print-by-problem)

These published links cover the original 92 problems. The engineering
chapters are available on this branch.

[Workbook PDF · 234 pages](https://github.com/wa200508/Calculus_Workbook/releases/download/v0.4.0-beta.1/calculus_workbook.pdf) ·
[Quick reference PDF · 4 pages](https://github.com/wa200508/Calculus_Workbook/releases/download/v0.4.0-beta.1/calculus_quick_reference.pdf) ·
[Release notes](https://github.com/wa200508/Calculus_Workbook/releases/tag/v0.4.0-beta.1)

The [December review](docs/EDITORIAL_REVIEW_2026-12-29.md) covers the mathematics,
prose, print layout and practice pages. Errors may remain. When reporting a
correction, please include the problem ID, step number and edition.
[Accuracy notice](DISCLAIMER.md) · [Review ledger](docs/BETA_REVIEW.md) ·
[Project status](PROJECT_STATUS.md)

## Preview locally

Local builds use Node.js 22+, Python 3.10+, pnpm 10.11.0 and
[LaTeX with latexmk](docs/DEVELOPMENT.md#printable-problems).
GitHub Actions installs the tools and publishes the site on pushes to main.

```sh
python3 -m pip install -r requirements-print.txt
pnpm install --frozen-lockfile
pnpm dev
```

Open the printed local URL. The site includes rendered math, local search, reading
routes, individual hints, complete solutions, dark mode, and source downloads.
After a manuscript edit, run `pnpm content` to refresh the generated pages.
The single-page edition is at `/generated/book.html`; its compiled HTML file is
`site/.vitepress/dist/generated/book.html` after `pnpm build`. Serve the built
site with `pnpm preview` so its styles and math assets load correctly.

The PDF workflow builds on main and on relevant pull requests. The
engineering draft has no release tag.

```sh
pnpm check     # tests, production build, and internal-link/math checks
python3 scripts/check_advanced_math.py  # independent numeric spot checks
pnpm preview   # serve the production output
```

## Manuscript

- [Introduction](INTRODUCTION.md)
- [Notation standard](NOTATION_STANDARD.md)
- [Four-page quick reference](CHEAT_SHEET.md)
- [Introductory calculus methods reference](METHODS_REFERENCE.md)
- [Zeros, bounds and oscillatory integrals](ELECTRICAL_ENGINEERING.md)
- [Averages and coupled equations](ENGINEERING.md)
- [Nonlinear scalar and parameter problems](DIFFERENTIATION_MIXED.md)
- [Fields and geometric constraints](DIFFERENTIATION_FIELDS.md)
- [Parameter integrals and geometric accumulation](INTEGRATION_MIXED.md)
- [Oscillatory and singular integrals](INTEGRATION_DOMAINS.md)
- [Tricks and identities appendix](TRICKS_APPENDIX.md)
- Optional reference exercises: [scalar derivatives](DIFFERENTIATION_SCALARS.md),
  [compositions](DIFFERENTIATION_RULES.md), [antiderivatives](INTEGRATION_SCALARS.md),
  and [coordinate changes](INTEGRATION_SUBSTITUTION.md)
- [Literature review](NOTATION_REVIEW.md)

These Markdown files are authoritative. The build generates site pages, downloads,
and the [standalone LaTeX book](calculus_workbook.tex). Regenerate that file instead
of editing it independently. [book-preamble.tex](scripts/book-preamble.tex) controls
its layout.

## Publishing and contribution

GitHub Actions checks pushes and pull requests. Successful `main` builds publish
to GitHub Pages after its source is set to GitHub Actions. Pull requests provide a
site artifact for review. A separate workflow produces the book and four-page reference PDFs, checks their
printable margins and reference-sheet length, and attaches both to prereleases. The
repository name determines the Pages base path automatically.

The SSH remote is `git@github.com:wa200508/Calculus_Workbook.git`. Engineering draft
changes belong on `for-engineers`. See [development and publishing](docs/DEVELOPMENT.md),
[contributing](CONTRIBUTING.md), and [project status](PROJECT_STATUS.md).

## Licenses

Original educational content: **CC BY-SA 4.0**, allowing sharing and adaptation,
including commercial use, with attribution and ShareAlike under its terms.
Website code, scripts, configuration, and tests: **MIT**.

Read [content licensing](LICENSE-CONTENT.md), [MIT](LICENSE), the full
[CC BY-SA 4.0 text](LICENSES/CC-BY-SA-4.0.txt), and
[third-party notices](THIRD_PARTY_NOTICES.md). Both licenses include warranty
disclaimers. Linked literature retains its own rights.
