# Calculus: A Worked Review

A graduate workbook for readers who have studied calculus. The 68 mixed
problems ask you to choose a method, carry out the calculation and check
where the answer holds. Another 24 exercises focus on individual rules.
Each problem has three hints and a worked solution.

## First beta edition · v0.4.0-beta.1

[Workbook PDF · 234 pages](https://github.com/wa200508/Calculus_Workbook/releases/download/v0.4.0-beta.1/calculus_workbook.pdf) ·
[Quick reference PDF · 4 pages](https://github.com/wa200508/Calculus_Workbook/releases/download/v0.4.0-beta.1/calculus_quick_reference.pdf) ·
[Release notes](https://github.com/wa200508/Calculus_Workbook/releases/tag/v0.4.0-beta.1)

[Read the complete book online](https://wa200508.github.io/Calculus_Workbook/generated/book.html)
or [practice with the answers hidden](https://wa200508.github.io/Calculus_Workbook/practice.html).
The [December review](docs/EDITORIAL_REVIEW_2026-12-29.md) covers the mathematics,
prose, print layout and practice pages. Errors may remain. When reporting a
correction, please include the problem ID, step number and edition.
[Accuracy notice](DISCLAIMER.md) · [Review ledger](docs/BETA_REVIEW.md) ·
[Project status](PROJECT_STATUS.md)

## Preview locally

Requirements: Node.js 22+, Python 3.10+, and pnpm 10.11.0.

```sh
pnpm install --frozen-lockfile
pnpm dev
```

Open the printed local URL. The site includes rendered math, local search, reading
routes, individual hints, complete solutions, dark mode, and source downloads.
After a manuscript edit, run `pnpm content` to refresh the generated pages.
The single-page edition is at `/generated/book.html`; its compiled HTML file is
`site/.vitepress/dist/generated/book.html` after `pnpm build`. Serve the built
site with `pnpm preview` so its styles and math assets load correctly.

The PDF workflow builds every manuscript checkpoint. Pushing a matching version
tag such as `v0.4.0-beta.1` also publishes the PDF as a GitHub prerelease.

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

The SSH remote is `git@github.com:wa200508/Calculus_Workbook.git`. Work is pushed
incrementally on `main`; no stable release has been tagged. See [development and publishing](docs/DEVELOPMENT.md),
[contributing](CONTRIBUTING.md), and [project status](PROJECT_STATUS.md).

## Licenses

Original educational content: **CC BY-SA 4.0**, allowing sharing and adaptation,
including commercial use, with attribution and ShareAlike under its terms.
Website code, scripts, configuration, and tests: **MIT**.

Read [content licensing](LICENSE-CONTENT.md), [MIT](LICENSE), the full
[CC BY-SA 4.0 text](LICENSES/CC-BY-SA-4.0.txt), and
[third-party notices](THIRD_PARTY_NOTICES.md). Both licenses include warranty
disclaimers. Linked literature retains its own rights.
