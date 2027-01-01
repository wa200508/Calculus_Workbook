# Calculus for electrical engineers

**PDF downloads** · [Receiver review, 29 pages](docs/review-copies/3f38917/electrical-review.pdf)
· [All 110 worksheets, questions only](docs/review-copies/a97ac88/electrical-worksheets.pdf)
· [Full draft, 275 pages](docs/review-copies/3f38917/electrical-workbook.pdf)

[Open the published practice index](https://wa200508.github.io/Calculus_Workbook/practice.html) ·
[24 reference exercises](https://wa200508.github.io/Calculus_Workbook/reference-exercises.html) ·
[Print the published set](https://wa200508.github.io/Calculus_Workbook/downloads.html#print-by-problem)

The published site tracks `main` and covers the original 92 problems.
The [local preview](#preview-locally) on this branch includes 86 mixed
problems and 24 reference exercises, including the receiver and test stand.

Choose **Worksheet PDF** on any practice page to print the question with
space for your work. **Book PDF with solution** gives the corresponding
pages from the same edition. The engineering downloads page includes all
110 worksheets in one PDF and a ZIP of 113 numbered files. Sort those
files by name to assemble the full draft in print order.

## About the workbook

Begin with [the receiver](ELECTRICAL_ENGINEERING.md). A network analyzer
shows a perfect center match. Will every manufactured input pass across
the band? Each pair asks how a familiar calculation changes when the
equipment or the measurement changes.

Follow six pairs from RF matching, analog circuit design and computational
electromagnetics through digital signal processing, statistical estimation
and detection. For a short route through the measurements, try
[selecting a record length](ELECTRICAL_ENGINEERING.md#e2-007--a-quieter-trace-and-a-weaker-tone),
[calibrating a drifting readout](ELECTRICAL_ENGINEERING.md#e2-010--a-calibration-that-drifts)
and [setting a threshold for a scan](ELECTRICAL_ENGINEERING.md#e2-011--one-alarm-in-a-hundred-channels).

The [test stand](ENGINEERING.md) adds thermal, force and motion examples.
The [earlier review packet](docs/review-copies/5962098/engineering-review.pdf)
covers those six problems. Run the local
preview below to try them with three hints and each solution hidden. The
[introduction](INTRODUCTION.md) connects the physical questions to the
other chapters. Open **Interactive test stand** in the practice sidebar
to change the heating schedule, ripple frequency or spring arrangement.
The interactive controls run in the reading site. Each problem is also
self-contained on paper.

With the [print tools](docs/DEVELOPMENT.md#printable-problems) installed,
run `pnpm content` to build the book and the print set in
`site/public/downloads/print/`.
Run `python3 scripts/build_receiver_review.py` for the receiver excerpt.

| Start with an observation | Change the constraint | Carry the idea further |
|---|---|---|
| [Match the RF input](ELECTRICAL_ENGINEERING.md#e2-001--a-perfect-match-on-the-bench) | [Allow for capacitor spread](ELECTRICAL_ENGINEERING.md#e2-002--one-capacitor-for-the-entire-band) | Compare [RF phase at a branch cut](DIFFERENTIATION_FIELDS.md#d3-003--rf-phase-and-the-branch-cut) and [phase at a zero](DIFFERENTIATION_MIXED.md#d4-013--a-phase-zero-in-a-complex-response). |
| [Find the alias](ELECTRICAL_ENGINEERING.md#e2-003--a-tone-that-lands-in-the-passband) | [Remove the buffer](ELECTRICAL_ENGINEERING.md#e2-004--the-missing-buffer) | Identify the extra current that changes the passband. |
| [Approximate a source panel](ELECTRICAL_ENGINEERING.md#e2-005--a-source-panel-under-the-probe) | [Move the probe closer](ELECTRICAL_ENGINEERING.md#e2-006--a-mesh-that-loses-the-electric-field) | Compare [a triangular panel](INTEGRATION_MIXED.md#i4-006--a-panel-kernel-at-positive-observation-distance). |
| [Choose a record length](ELECTRICAL_ENGINEERING.md#e2-007--a-quieter-trace-and-a-weaker-tone) | [Reject a neighbor](ELECTRICAL_ENGINEERING.md#e2-008--a-strong-neighbor-in-the-spectrum) | Look for cancellation in [a circular aperture](INTEGRATION_MIXED.md#i4-011--a-circular-aperture-transform). |
| [Combine noisy channels](ELECTRICAL_ENGINEERING.md#e2-009--a-noisy-channel-worth-keeping) | [Calibrate against drift](ELECTRICAL_ENGINEERING.md#e2-010--a-calibration-that-drifts) | Compare how the two designs reject an unknown constant. |
| [Limit scan alarms](ELECTRICAL_ENGINEERING.md#e2-011--one-alarm-in-a-hundred-channels) | [Measure the noise level](ELECTRICAL_ENGINEERING.md#e2-012--a-threshold-set-by-nearby-bins) | Which independence assumptions survive windowing? |
| [The first pulse passes](ENGINEERING.md#e1-001--the-first-pulse-passes) | [Keep the production rate](ENGINEERING.md#e1-002--keeping-the-production-rate) | [A changing interval and weight](DIFFERENTIATION_MIXED.md#d4-006--an-integral-with-two-moving-endpoints) |
| [The force reading lags](ENGINEERING.md#e1-003--what-time-belongs-on-the-force-reading) | [Compare filters at equal delay](ENGINEERING.md#e1-004--two-readings-with-the-same-delay) | [Cancellation across an aperture](INTEGRATION_DOMAINS.md#i3-004--a-finite-aperture-integral-at-phase-matching) |
| [The gap closes but the tool moves](ENGINEERING.md#e1-005--a-smaller-gap-and-a-moving-tool) | [Allocate a fixed stock of springs](ENGINEERING.md#e1-006--where-should-the-extra-springs-go) | [A coupled field response](DIFFERENTIATION_FIELDS.md#d3-007--a-coupled-field-response) |

## Original release · v0.4.0-beta.1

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
- [Electrical engineering decisions in a receiver](ELECTRICAL_ENGINEERING.md)
- [Engineering decisions on a test stand](ENGINEERING.md)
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
