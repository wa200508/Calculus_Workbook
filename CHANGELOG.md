# Development log

## Interactive editions · January 2, 2027

Use the edition menu to switch between [Main](https://wa200508.github.io/Calculus_Workbook/practice.html)
and [For engineers](https://wa200508.github.io/Calculus_Workbook/for-engineers/practice.html).
The 92 shared problems keep their IDs. The engineering draft adds 18 problems
and an interactive test stand. Each edition has its own search index and
print downloads. The original beta release remains unchanged.

## Calculus revision · January 1, 2027

- Rewrite E2-001 through E2-012 as mathematical problems, with three
  hints, full solutions and six diagrams. Preserve the engineering
  sources of the examples in the numerical regression tests.
- Recast E1-001 through E1-006 as questions about periodic integrals,
  averages and coupled equations. Retain the physical examples on the
  optional test stand page and add a combined review of all 18 revisions.

## Unreleased · January 1, 2027

- Link the practice index at the top of the README and provide two PDF downloads for every problem. The worksheet leaves space to work by hand. The original pages include the worked solution.
- Add a combined worksheet PDF and a ZIP with all workbook pages in print order. Generate and check the files in the GitHub Pages build.
- Include all 18 engineering problems in the draft print set. The draft
  downloads use the same page numbers as the full engineering workbook.

## Electrical engineering draft · January 1, 2027

- Open the workbook with receiver problems on impedance matching, tolerance
  limits, ADC input filtering, buffer loading and near-field CEM quadrature.
  Preserve all six earlier test stand problems for additional practice.
- Follow the digitized signal through coherent averaging, leakage from
  nearby tones, combining two noisy channels, calibration drift, scan
  thresholds and detection with a measured noise reference.
- Add six print diagrams and a standalone receiver review with a linked
  contents page. Link the full book introduction to each receiver problem.

## Unreleased engineering draft · December 31, 2026

- Open the mixed sets with two problems on a heated fixture. Compare peak
  and average temperature, then choose a pulse width at fixed throughput
  under uncertain cooling.
- Include the engineering chapter in the print and practice editions, with
  a separate numerical check of repeated heating from a cold start.
- Compare force readings with equal delay and design a spring fixture for
  uncertain load sharing. Link all three pairs to related beta problems in
  the printed and online editions.
- Add an interactive test stand to the reading site with a temperature
  trace, ripple measurements and carriage travel under a variable load.

## 0.4.0-beta.1 — December 30, 2026

The first beta collects all 92 worked problems and the corrections below.
The release includes a 234-page workbook and a separate four-page quick
reference. External reader and print trials remain open.

### December 29, 2026

- Review all 92 problems and the reference chapters. Correct intermediate signs, endpoint arguments, domain qualifications and hints. Add a second-order error bound for ellipsoid surface area.
- Introduce paired problems and worked examples of path derivatives and symmetric increments. Revise the prose and method explanations across the book.
- Keep all three hints together in print, repair their clickable destinations and improve page breaks. The workbook now has 234 pages. The quick reference remains four pages.
- Restore missing formulas in the online methods table and improve practice navigation, search and narrow-screen reading.
- Add tests for missing equations, incorrect hint and solution controls, misplaced headings and errors in the printed sequence. Record [the review and its limits](docs/EDITORIAL_REVIEW_2026-12-29.md).

### November 6, 2026

- Add another 20 complete mixed problems (92 total: 68 main problems and 24 reference exercises), completing the original proposal backlog and adding eight new subjects.
- Add independent analytical reviews and maintained numerical checks for the second expansion, including matrix square roots, tensor transport, elliptic kernels, Gaussian moments, principal values, and Fresnel asymptotics.
- Correct a new dilogarithm derivative endpoint qualification during review, align elliptic parameter conventions, and display the ellipse speed formula to preserve printable margins.

- Recheck all 72 problems analytically with fresh chapter assignments; no new mathematical error found. Record per-problem derivations, exceptional cases, and supplementary checks.
- Reject nonfinite values and invalid tolerances in numerical verification, and check reciprocal printed hint links for every chapter. Add a focused regression for the comparison helpers.


### November 5, 2026

- Add 20 fully worked mixed problems, bringing the collection to 48 main problems plus 24 reference exercises, with matrix/tensor, geometric, oscillatory, and singular-integral coverage.
- Add maintained independent numerical checks and preserve all existing problem IDs.
- Analytically audit all 52 existing exercises and the introductory/supporting references, with per-problem evidence linked from the beta review ledger.
- Correct Tonelli's applicability at an infinite endpoint, add missing sufficient hypotheses beside reference formulas, and distinguish angular seam identifications from Jacobian degeneracies.
- Expand the uniform oscillatory-tail argument and make the panel observation parameter's units explicit.


## 0.4.0-alpha.4

- Place each hint-page reference beside the problem heading so it cannot become a nearly empty continuation page after the solution.

## 0.4.0-alpha.3

- Move the fully specified RF logarithmic derivative to display math to prevent printed margin overflow.
- Remove the duplicate development notice from the introduction and clarify its navigation label.

## 0.4.0-alpha.2

- Rewrite the introduction and reference prose around sustained mathematical practice.
- Pair all 52 printed statements immediately with their worked solutions, add problem identifiers to continuation headers, and collect hints in a page-referenced appendix.
- Expand compressed derivative, substitution, series, and endpoint arguments; define remainder notation and correct ambiguous terminology.
- Generate the introduction from one manuscript source and derive the full-book PDF link from the package version.
- Record 32 concrete proposals for future problems in the development backlog.

## 0.4.0-alpha.1

- Consolidate calculus formulas and applicability conditions into an introductory reference.
- Replace method-led main chapters with four mixed problem sets; retain simpler exercises in optional appendices and preserve existing IDs.
- Add twelve complete nonlinear, parameter-integral, and geometric problems, including moving endpoints, phase branches, weighted logarithms, source-enclosing flux, and a near-source panel.
- Preserve full algebra, three graduated hints, and domain arguments.

## 0.3.0-alpha.3

- Revise introductions, problem titles, and method-choice commentary for graduate review.
- Replace informal terminology with fixed parameters, functional dependencies, and domain restrictions.
- Highlight method selection and domain analysis in the site and PDF, retaining explicit algebra and stable problem IDs.

## 0.3.0-alpha.2

- Replace coordinate-derivative shorthand with explicit operators and function inputs.
- Keep the line-source derivative notation consistent about its fixed length parameter.

## 0.3.0-alpha.1

- Add 16 original, fully worked graduate-review problems with three hints each.
- Add field, phase, geometry, and matrix-sensitivity differentiation examples.
- Add oscillatory, improper, principal-value, singular-panel, and curved-domain integrals.
- State branch choices, excluded points, convergence, and interchange conditions explicitly.
- Include primary application references from MIT, NIST DLMF, and CEM research.

## 0.2.0-alpha.4

- Correct the notation chapter’s numbered list in the compiled PDF.
- Align the PDF chapter title with “Notational conventions” on the site.

## 0.2.0-alpha.3

- Recast the notation chapter in descriptive academic prose.
- Removed reader commands, the tutor contract, and editorial acceptance checklist from the chapter.
- Preserved authoring guidance in internal notes and retained the mathematical conventions.


## 0.2.0-alpha.2

- Removed the editorial outline chapter and its reader-facing links.
- Expanded to 24 fully worked problems across scalar differentiation, derivative rules, antiderivatives, and substitution.
- Moved the original two examples into their subject chapters.
- Published the expanded single-page book and compiled alpha PDF.


## 0.2.0-alpha.1

No stable release or major-version release has been published. Version
`0.2.0-alpha.1` identifies the first compiled-book prerelease.
The manuscript, notation explanations, and site are expected to change.

- Added a single-page HTML edition of the complete current manuscript.
- Added automatic alpha PDF prereleases on version tags.

- Established notation standard 0.2 with a source-linked literature review.
- Added the reading site, pilot problem pages, open licenses, and build workflows.
- Added explicit alpha notices to the reading interface and manuscript.

- Added D1 scalar differentiation foundations with six fully worked problems.
- Grouped navigation and the practice index automatically by chapter.
- Added a purple tricks appendix: Euler identities, Taylor expansions and errors,
  binomial expansion, completing the square, rationalization, and logarithm identities.

Work is saved and pushed in small commits to `wa200508/Calculus_Workbook` on
`main`. No stable or major-version release has been tagged.
