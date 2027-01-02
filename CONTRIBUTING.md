# Contributing

Corrections, clearer explanations, accessibility improvements, and new worked
examples are welcome. Keep the explicit notation in NOTATION_STANDARD.md.

## Content changes

The root Markdown manuscript files are the source of truth. Generated site pages
and calculus_workbook.tex must be regenerated with `pnpm content`; do not edit
those generated outputs independently. Keep stable problem IDs. A problem needs
its prompt, declared types and dependencies, graduated hints, full solution,
algebra steps, assumptions, and a check.

For mathematical corrections, include the affected problem ID and step, explain
the error, and show the corrected reasoning. Cite primary references when needed.
Do not copy a published problem set or illustration without permission compatible
with the content license and a recorded attribution.

The audience is assumed to have studied calculus. Mathematical terminology is
used precisely: independent variables, dependent quantities, fixed parameters,
coefficients, connected components, and coordinate branches. The introductory methods reference collects formulas and hypotheses. Main
chapters begin with mixed problem sets, without preliminary lessons or a prescribed
technique. Problem setups are direct; difficulty belongs in method selection,
domain management, and sustained calculation. Titles do not disclose the method.
Simpler isolated exercises belong in the optional reference appendices.
The prose explains why a step advances the calculation, using connected sentences
rather than instructions to an author or a tutor. Commands remain appropriate in
problem statements and optional hints; worked solutions describe the calculation
as it is carried out. Algebra remains explicit as a calculation checkpoint. CHOICE and DOMAIN steps
state the structure and hypotheses relevant to the actual problem.

## Development

Use Node.js 22 or later, Python 3.10 or later, and pnpm 10.11.0.
[Install the print tools](docs/DEVELOPMENT.md#printable-problems). Run `pnpm install
--frozen-lockfile`, then `pnpm dev`. Before submitting, run `pnpm check` and
`git diff --exit-code -- calculus_workbook.tex` to check generated-source freshness.
Preview the changed equations and interactions. A successful build is not a
certificate of mathematical correctness.

Pull requests build both editions. Pushes to either `main` or `for-engineers`
refresh the combined site through the protected `main` deployment. See
[the deployment guide](docs/DEVELOPMENT.md#two-editions-on-github-pages).

By submitting work you own and intend to contribute, you agree it can be distributed
under CC BY-SA 4.0 for educational content and MIT for software, as specified in
LICENSE-CONTENT.md and LICENSE. You retain your copyright. No contributor license
agreement or copyright assignment is required.

Printed chapters pair each statement with its complete solution. Hints are
generated into a separate appendix with page references. The grouped Markdown
source sections support the website disclosure controls and are not the print
reading order. Proposed future problems are recorded in
[the development backlog](docs/PROBLEM_BACKLOG.md); they are not published as solved
problems until their derivations and checks are complete.
