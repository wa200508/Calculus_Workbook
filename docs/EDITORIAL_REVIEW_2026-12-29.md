# Workbook review · December 29, 2026

Starting manuscript [9509912](https://github.com/wa200508/Calculus_Workbook/commit/9509912e3ed4eeab66c3b2ec18e1b058ac0277c6)
contains 68 mixed problems and 24 shorter exercises. The review covered all 92
statements, 276 hints and 92 worked solutions, along with the introduction,
notation, methods, quick reference, supporting identities and literature review.
All problem IDs and final answers were retained. Some steps supporting those
answers required corrections.

## Mathematical review

Three agent reviews recorded the calculations and editorial changes by ID.

| Chapters | Evidence |
|---|---|
| D4 and D3 | [33 differentiation problems](editorial-differentiation.md), including 113 additional numerical comparisons |
| I4 and I3 | [35 integration problems](editorial-integration.md), including checks by quadrature and special functions |
| D1, D2, I1 and I2 | [24 reference exercises](editorial-exercises.md), including symbolic checks against the original expressions |

A separate follow-up review examined the revised arguments for D4-006, D4-010,
D4-011, D4-016, D3-007, D3-012, D3-014, D3-016, I4-006, I4-009, I4-014,
I3-015 and I3-016. These include moving boundaries, noncommuting matrix factors,
singular limits, constrained extrema and numerical error estimates. The
distinction between the singular equation and the limiting solution in D3-007
was made explicit.

Several corrections illustrate what a final-answer check can miss.

- **D4-011.** Evaluating a function at zero removes the parameter from the
  expression. The corrected check uses evenness of the differentiable function
  before evaluating the derivative.
- **I4-006.** The difference quotient at the boundary establishes a right
  derivative. The limit of nearby derivatives needs its own argument. The new
  estimate bounds their deviation from $-\pi/4$ by $h/\sqrt{2}$.
- **I4-009.** The square of the resolvent is the negative of its derivative
  with respect to the integration coordinate. The sign in the explanation now
  agrees with the endpoint calculation.
- **I4-014.** The auxiliary function vanishes at the endpoints. Its derivative
  can be nonzero there. This distinction explains why integrating the derivative
  gives zero.
- **I3-015.** The second hint now gives $-\operatorname{Li}_2(1-t)$ for the
  primitive. Differentiation checks the sign. The solution also checks the
  principal value at $a=1/2$.
- **I3-016.** A bound using the second derivatives gives a usable grid size
  for a prescribed tolerance. For semiaxes 3, 2 and 1, a 367 by 367 midpoint
  sum gave 48.8822038543. Independent quadrature gave 48.8821463026. The
  difference of about 0.0000576 square units is below the new upper bound
  of 0.000995 square units, rounded upward.

The maintained suites passed 1,445 comparisons across the five scripts
(141, 245, 106, 756 and 197). The additional calculations in the chapter
reports are separate spot checks. The analytical arguments supply the
justification for the domains and limits.

## Notation and reference material

The opening example asks why identical transformed endpoints can conceal a
positive integral. The reader can follow related problems through a change of
hypothesis, such as moving a point away from the vertex of a triangular panel.
The notation chapter now computes a partial derivative and a path derivative
of the same function and shows how one symmetric matrix parameter changes
two entries.

The reference sections clarify the hypotheses for real powers, inverse
branches, substitution, regular level sets, improper integrals, differentiation
under the integral and series operations. The supporting examples distinguish
Taylor order from polynomial degree, include the constant binomial case and
give the domain and limiting value of the rationalized root difference.

The 25 distinct external manuscript links were checked. A broken MIT lecture
PDF link was replaced by the course resource page. Seven NIST Digital Library
of Mathematical Functions links required a separate web check because direct
requests returned HTTP 403. These checks concern the linked destinations.
The review of the mathematics is recorded above.

## Print edition

The book compiled to 234 US Letter pages, down from 244. The two editions
share the same four-page reference body. Every problem starts on a fresh
page with its first solution step. Each set of three hints stays together.
Page reservations keep displays with their introductions and reduce isolated
closing lines. The final logs contain no overfull boxes.

- Poppler checks compared all 92 titles, statement and hint sequences,
  609 numbered solution steps, running headers, printed page references,
  notation groups and printable margins with the manuscript.
- A separate inspection of the compiled PDF checked 135 bookmarks and
  351 internal links. These comprise 135 contents links, 32 cross-references
  and 184 links between problems and hints. The first layout revision sent
  some links to the preceding hint despite correct printed page numbers.
  Dedicated destinations within the hint blocks fixed that error. In the
  revised file every round trip reached the correct heading and page.
- A thumbnail survey covered every page, followed by enlarged views of
  selected pages. Grayscale inspection covered all four standalone reference
  pages and physical PDF pages 30, 65, 123, 144, 160, 190 and 192. Text labels
  distinguish algebra, identities, method choices and domain qualifications
  when the colors are removed. These checks used screen renderings.

## Reading site

The production build passed checks on 114 HTML pages with 13,812 rendered
formulas, including 4,849 in the continuous book. The total includes repetitions
on the chapter and practice pages. The methods table previously lost four
expressions when Markdown interpreted absolute-value bars as column separators.
All 44 formulas in the table now render. The checker compares the number of
formulas on each generated page with the source and checks for rendering
errors, missing assets, broken links and misnested headings.

In Chromium 156 at a simulated 320 by 740 pixels, all 14 chapters and 92
practice pages retained the viewport width with all 368 hint and solution
panels opened. The sweep checked 8,963 rendered expressions, including
scrolling to the ends of wide equations. A separate visual check caught a
notation table that wrapped text one letter at a time on a narrow screen.
Minimum column widths and horizontal scrolling restored whole words in all
five tables.

Search previously returned chapter lists or open solutions before the question.
The revised index ranks the individual practice page first for all 92 IDs.
Keyboard searches for D4-010 at 360 and 1280 pixels opened the correct page.

Keyboard trials covered D4-010 and D2-003 at 360 pixels, I4-009 and I2-001
in dark mode at 320, I3-016 and D3-016 at 390, and I4-006 and D4-011 at 1280.
The tests followed links from both collections, navigated with Tab, opened
each hint and solution with Enter or Space, moved along wide formulas with
the arrow key, closed the solution and returned to the correct collection.

## Limits and next review

No external reader study, physical print trial or physical mobile device test
has been conducted in this pass. For the next trial, ask readers to attempt
D4-010, D3-016, I4-006 and I3-015 with the reference sheet available. Record
the first point at which each reader needs help, which hint they use, and
whether they can justify the domain or limit after reading the solution.
See the [review ledger](BETA_REVIEW.md) and [beta plan](BETA_PLAN.md).
