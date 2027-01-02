# Calculus for electrical engineers

## [Open the interactive engineering workbook →](https://wa200508.github.io/Calculus_Workbook/for-engineers/practice.html)

[86 mixed problems](https://wa200508.github.io/Calculus_Workbook/for-engineers/practice.html#all-86-mixed-problems) ·
[24 reference exercises](https://wa200508.github.io/Calculus_Workbook/for-engineers/reference-exercises.html) ·
[Read the full book](https://wa200508.github.io/Calculus_Workbook/for-engineers/generated/book.html) ·
[Print the full set](https://wa200508.github.io/Calculus_Workbook/for-engineers/downloads.html#print-by-problem)

Start with [E2-001](https://wa200508.github.io/Calculus_Workbook/for-engineers/problems/e2-001.html)
or try the [interactive test stand](https://wa200508.github.io/Calculus_Workbook/for-engineers/test-stand.html).
Use **Edition** above the question to switch to the
[main workbook](https://wa200508.github.io/Calculus_Workbook/practice.html).
Shared problems keep their IDs. The 18 additional problems use functions and
integrals that occur in electrical engineering. No specialized training is required.

## Print and work by hand

On any problem, choose **Worksheet PDF** for a question with room to write
or **Book PDF with solution** for the original pages from this edition.
The [numbered ZIP](https://wa200508.github.io/Calculus_Workbook/for-engineers/downloads/print/workbook-in-order.zip)
contains all 110 problems and the three remaining sections. Sort the 113
files by name to assemble the book in order.

[Full workbook · 274 pages](https://wa200508.github.io/Calculus_Workbook/for-engineers/downloads/print/engineering-workbook.pdf) ·
[110 worksheets without solutions](https://wa200508.github.io/Calculus_Workbook/for-engineers/downloads/print/worksheets.pdf) ·
[18 engineering problems · 41 pages](docs/review-copies/626dc30/calculus-review.pdf)

## How the problems connect

| First problem | Change one assumption | Question to carry forward |
|---|---|---|
| [E2-001](https://wa200508.github.io/Calculus_Workbook/for-engineers/problems/e2-001.html) | [E2-002](https://wa200508.github.io/Calculus_Workbook/for-engineers/problems/e2-002.html) | Does a good local approximation settle a question about a whole interval? |
| [E2-003](https://wa200508.github.io/Calculus_Workbook/for-engineers/problems/e2-003.html) | [E2-004](https://wa200508.github.io/Calculus_Workbook/for-engineers/problems/e2-004.html) | When do two bounds stop overlapping? |
| [E2-005](https://wa200508.github.io/Calculus_Workbook/for-engineers/problems/e2-005.html) | [E2-006](https://wa200508.github.io/Calculus_Workbook/for-engineers/problems/e2-006.html) | Can a function vanish pointwise while its integral stays large? |
| [E2-007](https://wa200508.github.io/Calculus_Workbook/for-engineers/problems/e2-007.html) | [E2-008](https://wa200508.github.io/Calculus_Workbook/for-engineers/problems/e2-008.html) | Which sums of rotating vectors vanish? |
| [E2-009](https://wa200508.github.io/Calculus_Workbook/for-engineers/problems/e2-009.html) | [E2-010](https://wa200508.github.io/Calculus_Workbook/for-engineers/problems/e2-010.html) | When can a difference of averages remove a shared term? |
| [E2-011](https://wa200508.github.io/Calculus_Workbook/for-engineers/problems/e2-011.html) | [E2-012](https://wa200508.github.io/Calculus_Workbook/for-engineers/problems/e2-012.html) | Which limits survive a growing exponent? |
| [E1-001](https://wa200508.github.io/Calculus_Workbook/for-engineers/problems/e1-001.html) | [E1-002](https://wa200508.github.io/Calculus_Workbook/for-engineers/problems/e1-002.html) | How much can a maximum change with the integral held fixed? |
| [E1-003](https://wa200508.github.io/Calculus_Workbook/for-engineers/problems/e1-003.html) | [E1-004](https://wa200508.github.io/Calculus_Workbook/for-engineers/problems/e1-004.html) | Can two centered averages disagree? |
| [E1-005](https://wa200508.github.io/Calculus_Workbook/for-engineers/problems/e1-005.html) | [E1-006](https://wa200508.github.io/Calculus_Workbook/for-engineers/problems/e1-006.html) | Which combination of two coordinates is sensitive to a parameter? |

The optional [interactive test stand](https://wa200508.github.io/Calculus_Workbook/for-engineers/test-stand.html) shows applications of the last
three pairs to heating, force measurements and motion. All the problems
and solutions can be read independently of the demonstration.

## Original release · v0.4.0-beta.1

The [main workbook](https://wa200508.github.io/Calculus_Workbook/practice.html)
contains the 92 problems in the first beta. The engineering edition is a draft.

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
GitHub Actions installs these tools and republishes both editions when either branch changes.

```sh
python3 -m pip install -r requirements-print.txt
pnpm install --frozen-lockfile
pnpm dev
```

Open the printed local URL. The site includes rendered math, local search, reading
routes, individual hints, complete solutions, dark mode, and source downloads.
After a manuscript edit, run `pnpm content` to refresh the generated pages.
Run `python3 scripts/build_receiver_review.py --all` for the 18-problem
review, or omit `--all` for the opening twelve.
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

GitHub Actions builds both editions when either branch changes. The main
edition stays at the original URL and the engineering edition lives under
`/for-engineers/`. Pull requests provide separate site artifacts for review.
A separate workflow produces the book and four-page reference PDFs, checks their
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
