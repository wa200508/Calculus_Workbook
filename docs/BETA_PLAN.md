# Path to beta.1

Recorded October 18, 2026. Updated December 29, 2026.
The next milestone is beta.1. The development edition remains alpha.

## Baseline and progress

The planning baseline was 0.4.0-alpha.7 with 28 challenging mixed problems
and 24 reference exercises in 135 pages. Two batches added 20 problems each
on November 5 and 6. The [earlier recheck](RECHECK_2026-11-06.md) covered the
first 72. The [December review](EDITORIAL_REVIEW_2026-12-29.md) covers all 92
problems, the reference chapters and both reading formats.

The revised book has 234 pages. Analytical and editorial agent reviews,
a full pagination survey, grayscale renderings and browser-based checks are
recorded in the [ledger](BETA_REVIEW.md). Representative external reader
trials and release preparation remain open.

## 1. Expand the challenging problem collection

The original target was approximately 40 main problems. The collection now
contains 68, plus the 24 reference exercises. The [proposal list](PROBLEM_BACKLOG.md)
maps all 32 original proposals and eight additional subjects to problems.

The beta collection should provide substantive practice in:

- Matrix functions and systems, multiplication order, singular limits, and
  constrained matrix variations; matrix-valued integration as well as derivatives.
- Tensor contractions, component dependencies, symmetries, and changing bases.
- Difficult geometry and electromagnetic/CEM settings, including coordinate
  charts, surface measures, near-source kernels, and excluded sources.
- Oscillation, improper convergence, parameter limits, branches, and exceptional
  cases where a tempting operation fails or unexpectedly becomes useful.

Each new problem requires a direct statement, declared types and dependencies,
three graduated hints, a full worked solution with explicit algebra, domain
analysis, a reasoned method choice, and an independent check. Mix the problems
among appropriate settings and retain stable published IDs.

## 2. Audit every included solution and reference

Maintain [BETA_REVIEW.md](BETA_REVIEW.md) as the audit record. Review all 52
original problems and every new addition. Previous targeted repairs are useful
evidence, but are not a completed whole-manuscript audit.

For each problem, verify:

- Statement, types, dimensions, dependencies, fixed quantities, and requested output.
- Every derivative, primitive, algebraic transformation, sign, and matrix order.
- Domain exclusions, connected components, branch choices, orientations, endpoints,
  and removable versus genuine singularities.
- Hypotheses for limit, derivative, sum, and integral interchanges; convergence and
  remainder arguments, including exceptional parameter values.
- An independent derivation, identity, geometric argument, or numerical check
  suited to the result. Numerical checks supplement analytical arguments.
- Agreement among the statement, hints, result, complete solution, and check.

Also audit the notation chapter, methods reference, quick reference, and tricks
appendix for formula accuracy, sufficient hypotheses, and consistent conventions.
Record concrete findings, fixes, evidence, reviewer/agent, and revision. Mark an
item complete only after its recorded review is actually performed. Leave any
unavailable independent human review or reader feedback explicitly pending.

## 3. Validate the reader's working path

Conduct an end-to-end editorial and layout pass through the book. Representative
reader trials should include several difficult problems across the main settings,
using the PDF or site and the quick reference. Record where a reader cannot
follow a dependency, an algebra step, a hint, or a domain qualification.

Reader/usability checks include:

- The printed statement immediately precedes its worked solution; references and
  continuation headers are correct throughout the expanded edition.
- Definitions, equations and their conditions, and tables remain usable across
  page breaks. Both quick-reference editions remain four pages and share their body.
- The reference sheet requires no surrounding book context. Text labels retain
  their meaning in grayscale; mathematical typography remains legible in print.
- Website navigation, search, mobile reading, keyboard operation of hint/solution
  disclosures, and mathematics rendering work on representative pages.
- Problems remain understandable without author intervention, with enough
  intermediate calculation to recover from getting stuck. External reader
  feedback, when obtained, is documented rather than inferred from automated tests.

## Beta release checklist

- [x] Roughly 40 substantial mixed problems plus the 24 reference exercises, with
  representative matrix/tensor, geometry, and oscillatory/singular coverage.
- [x] Every included problem has a completed analytical agent audit record;
  external human review is not claimed.
- [x] Introductory references and supporting identities have analytical agent audits.
- [x] Record the editorial review, full-book layout survey, grayscale checks
  and browser trials with the limitations of each check.
- [ ] Record representative external reader trials, resolve blocking findings
  and document remaining limitations.
- [ ] Content tests, independent mathematical checks, production site checks,
  and standalone/embedded PDF layout checks pass for the release revision.
- [ ] Generated sources match the manuscript; links, citations, and attribution
  have been checked, and both final PDFs have been visually inspected.
- [ ] Publication supports beta tags and prerelease metadata. The current PDF
  workflow accepts only `v*-alpha.*`; its tag filter, release title/notes, and
  hardcoded alpha labels in site and PDF sources need a consistent beta treatment.
- [ ] The tagged release publishes the complete book and standalone quick
  reference, and the deployed site's download links point to the verified edition.

Beta is a prerelease for broader use and feedback. The licensing and accuracy
notice remain applicable. No stable major release is authorized by this plan.
Choose the beta version when the release criteria are met; keep development
editions labelled alpha until then.

## Working rhythm and handoff

Develop a small complete batch, check it, commit it, and push it before moving
on. Update the problem inventory/count assertions and meaningful validation when
adding problems; retain checks that detect missing statements, hints, or solutions.
Update the review ledger and PROJECT_STATUS.md at substantive checkpoints.

At handoff, state the latest pushed revision, problems added or audited, checks
actually run, unresolved findings, and the next concrete task. Begin reader
trials with D4-010, D3-016, I4-006 and I3-015. Include a printed reference
sheet and a physical mobile device. Record which steps or hints help readers
resume a calculation and where they still need help.
