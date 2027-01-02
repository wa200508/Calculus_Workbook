# Project status

## Interactive editions · January 2, 2027

Use the edition menu to switch between [Main](https://wa200508.github.io/Calculus_Workbook/practice.html)
and [For engineers](https://wa200508.github.io/Calculus_Workbook/for-engineers/practice.html).
The 92 shared problems keep their IDs. The engineering draft adds 18 problems
and an interactive test stand. Each edition has its own search index and
print downloads. The original beta release remains unchanged.

The first beta is [v0.4.0-beta.1](https://github.com/wa200508/Calculus_Workbook/releases/tag/v0.4.0-beta.1).

## Printing from the practice pages

The [practice index](https://wa200508.github.io/Calculus_Workbook/practice.html)
and [reference exercises](https://wa200508.github.io/Calculus_Workbook/reference-exercises.html)
offer a statement-only worksheet and the corresponding typeset book pages
for every problem. [Print downloads](https://wa200508.github.io/Calculus_Workbook/downloads.html#print-by-problem)
include all worksheets and the complete book as 95 numbered PDFs. A local
rendering comparison matched all 234 assembled pages to the compiled book.
The beta tag and its release assets are unchanged.

## Current manuscript

The 234-page book contains **68 mixed problems and 24 reference exercises**.
Each of the 92 has a statement, three hints and a worked solution. The same
four-page reference appears before the problems and as a standalone PDF.

The [December review](docs/EDITORIAL_REVIEW_2026-12-29.md) covers the full
manuscript at baseline `9509912` and the corrections made during review. The
opening guide now pairs problems by mathematical question. New examples show
how the choice of fixed variables changes a derivative and how a symmetric
increment changes two matrix entries.

## Mathematical review

The December agent reviews cover [all 33 main differentiation problems](docs/editorial-differentiation.md),
[all 35 main integration problems](docs/editorial-integration.md) and
[all 24 reference exercises](docs/editorial-exercises.md). All final answers
were retained. Corrections include the sign of the resolvent derivative,
the primitive in a principal-value hint, a boundary derivative proof and
the endpoint argument for an elliptic-integral expansion. A separate
follow-up examined 13 revised arguments. The ellipsoid example now gives
a second-order quadrature error bound and a worked grid-size choice.

The [review ledger](docs/BETA_REVIEW.md) also preserves the earlier evidence.
The [November recheck](docs/RECHECK_2026-11-06.md) covered the first 72
problems. The [second expansion](docs/EXPANSION_2_2026-11-06.md) added
20 more. The [proposal record](docs/PROBLEM_BACKLOG.md) maps all 40 additions
since alpha.7 to their published IDs.

## Verification

- All 27 automated tests and 1,445 maintained numerical comparisons passed.
  The comparisons supplement the mathematical arguments.
- Both PDFs compiled. The print checks matched the 609 numbered solution
  steps and all 276 hints to the manuscript, verified the running headers
  and page references, and checked margins and four-page reference layouts.
  A separate check verified all 351 internal PDF links and 135 bookmarks.
- Page thumbnails were surveyed throughout the book. Selected pages and
  the entire standalone reference were also inspected in grayscale.
- The production site checker verified 114 HTML pages and 13,812 rendered
  expressions at the GitHub Pages base path, including 4,849 in the full book.
  It checks the expected formula counts, internal links and assets, heading
  placement and the four closed panels on each individual practice page.
- Browser tests covered the 14 chapters and 92 practice pages at 320 pixels.
  Additional keyboard trials used both collections, light and dark themes,
  search, hints, solutions and scrolling through wide formulas.

## Publication and next milestone

[Read the current book](https://wa200508.github.io/Calculus_Workbook/generated/book.html)
or [download the two beta PDFs](https://github.com/wa200508/Calculus_Workbook/releases/tag/v0.4.0-beta.1).
The first beta packages the reviewed text at `eb1e53a`. It changes edition
labels, release links and publication tooling. The 92 problems, their hints
and their solutions are unchanged.

The author requested this beta for the current manuscript. The external reader
trials in the [beta plan](docs/BETA_PLAN.md) carry forward into the beta
period. Test the two-sided reference on paper and the practice pages on
physical mobile devices. Record reader feedback and corrections by ID before
the next edition. No stable release has been designated.

## Established decisions

- Graduate workbook with complete calculations; prior calculus study is assumed.
- Explicit Leibniz operators with round operands, full arguments, object types,
  dependencies, and quantities held fixed.
- Difficulty arises from method selection, reasoning, and calculation.
- CHOICE blocks are neutral, DOMAIN blocks amber, algebra blue, and supporting
  tricks purple; text labels retain meaning without color.
- The quick reference is independently readable and shares its body between
  the standalone and embedded four-page editions.
- Educational content: CC BY-SA 4.0. Software: MIT.
- Incremental tested commits and pushes on main; the first beta is a prerelease.

See [development](docs/DEVELOPMENT.md) and [contributing](CONTRIBUTING.md).
