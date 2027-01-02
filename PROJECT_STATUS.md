# Project status

## Interactive editions · January 2, 2027

Use the edition menu to switch between [Main](https://wa200508.github.io/Calculus_Workbook/practice.html)
and [For engineers](https://wa200508.github.io/Calculus_Workbook/for-engineers/practice.html).
The 92 shared problems keep their IDs. The engineering draft adds 18 problems
and an interactive test stand. Each edition has its own search index and
print downloads. The original beta release remains unchanged.

## Calculus revision on `for-engineers` · January 1, 2027

All 18 added problems now open with their mathematical definitions and
questions. The [first twelve](ELECTRICAL_ENGINEERING.md) concern zeros,
bounds, sums and integrals. The [other six](ENGINEERING.md) concern
periodic functions, averages and coupled equations. No engineering
background is required for their statements, hints or solutions.
The test stand remains an optional illustration on the reading site.

[PDFs of revision `626dc30`](docs/review-copies/626dc30/) include the full book,
the 18-problem review and all 110 worksheets. The engineering edition
has 86 mixed problems and 24 reference exercises.
The 274-page full book, 41-page review of the 18 revisions and 28-page
review of the first twelve passed the problem and hint checks. The four-page
reference and the original 92 problem manuscripts still match the beta.
See the [revision ledger](docs/BETA_REVIEW.md#calculus-revision) for the
scope of the checks. Independent mathematical review and reader trials
remain open.

## Earlier application-based draft · revision `1d88788`

The receiver chapter opened the mixed sets.
E2-001 through E2-012 cover RF design, anti-alias filtering, numerical
field calculations, digital signal processing, measurement, estimation
and detection. The draft contains 86 mixed problems and 24 reference
exercises. The [review ledger](docs/BETA_REVIEW.md#receiver-problems)
separates these new derivations from the earlier reviews. The engineering
branch preserves the original beta tag and the four-page quick reference.

[PDFs of revision `3f38917`](docs/review-copies/3f38917/) include a 29-page
receiver review with a linked contents page and the 275-page full draft.
The workbook and excerpt share six diagrams. The 44 Python and three
JavaScript tests passed along with the numerical suites and production
site check of 135 pages. Independent analytical and reader reviews of
this chapter are pending. These files are for feedback on the branch.

### Printing from the engineering practice pages

The print tools from `main` at `01a2b1b` now cover all 110 problems.
Each practice page offers a one-page worksheet and an extract of the
engineering book with its solution. The downloads page also provides a
combined worksheet PDF, the complete draft and a ZIP of 113 numbered
PDFs in book order. All 49 Python and three JavaScript tests, the
numerical suites, the 135-page site check and the PDF layout checks
passed. See [print verification](docs/BETA_REVIEW.md#engineering-print-downloads--january-1-2027)
for the rendering comparisons and keyboard downloads.

## Earlier test stand draft · revision `5962098`

The test stand chapter opened the mixed sets with E1-001 through
E1-006. The draft has 74 mixed problems and 24 reference exercises. The
original 92 problems and the quick reference are unchanged. The
[branch review](docs/BETA_REVIEW.md#engineering-draft) records the evidence
separately from the published beta. No engineering release has been tagged.

The 247-page print draft passed the layout checks. The cover, introduction,
twelve engineering pages and two pages of hints were visually inspected.
The six round trips to the hints and the six follow-up links were checked
in the PDF. The original exercise sources and the four-page reference were
compared with the tag. The six new numerical tests use time stepping,
quadrature, finite differences and static balance equations. These checks
supplement the author's derivations. Engineering reader trials remain open.

The interactive test stand lets readers compare the model with their
predictions for each pair. The branch passed 30 Python tests, three
JavaScript tests, the 1,445 existing numerical comparisons and production
checks on 122 HTML pages with 14,760 rendered expressions. Browser tests
covered the six practice pages and the interactive controls. The published
site continues to track main. [PDFs of revision 5962098](docs/review-copies/5962098/)
include the full draft and a 16-page excerpt with its own pagination, hints
and offline comparisons of the three models.

## Original edition · December 30, 2026

The remainder of this record describes [v0.4.0-beta.1](https://github.com/wa200508/Calculus_Workbook/releases/tag/v0.4.0-beta.1).

### Printing from the published practice pages

The [practice index](https://wa200508.github.io/Calculus_Workbook/practice.html)
and [reference exercises](https://wa200508.github.io/Calculus_Workbook/reference-exercises.html)
on GitHub Pages track `main`. Its [print downloads](https://wa200508.github.io/Calculus_Workbook/downloads.html#print-by-problem)
include 92 worksheets and 95 numbered PDFs. The rendering comparison on
`main` matched all 234 assembled pages to the original book. The tagged
release assets are unchanged.

## Beta manuscript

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
