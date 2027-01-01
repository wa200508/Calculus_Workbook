# Beta review ledger

Started October 18, 2026. Updated January 1, 2027.
See [the beta plan](BETA_PLAN.md) for the review criteria.

## Receiver problems

Codex authored this chapter on `for-engineers` from `828a5ad`. The
[numerical checks](../tests/test_receiver.py) supplement the derivations.
All data are illustrative. Independent analytical review, bench measurements
and trials with electrical engineering readers are pending.

| ID | Decision | Author derivation and numerical check |
|---|---|---|
| E2-001 | RF match | Expand complex voltage before taking power. A complex impedance calculation checks the slope and the detuned tone. |
| E2-002 | Component tolerance | Monotonicity locates both corners for positive capacitance. A frequency and tolerance grid checks the optimum and two neighboring values. |
| E2-003 | ADC input | Sample identity and stage monotonicity give two opposing time bounds. Direct voltage ratios check the limiting products. |
| E2-004 | Interstage loading | Two node balances give the loaded gain. Input admittance including the second branch checks both gains and brackets the crossings. |
| E2-005 | CEM potential | Integrate the radial kernel through its integrable surface limit. Midpoint rings check two point-model errors and the surface value. |
| E2-006 | CEM field | Integrating the inner rings exposes noncommuting limits. Coarse and refined midpoint sums, partial radii and potential differences check the field. |
| E2-007 | Digital averaging | Paired projections bound gain over a continuous frequency interval. Direct sums at integer offsets check amplitude, phase and a null. |
| E2-008 | Spectral leakage | A shifted sum gives the taper response. Time samples check two spacings, unit gain and squared weights. |
| E2-009 | Shared pickup | Minimize the noise variance under unit gain. Enumerating independent two-point sources checks constrained and free weights. |
| E2-010 | Calibration | Balance the marginal variance reductions and match mean times. All 63 counts and three drift examples check the schedule. |
| E2-011 | Scan alarms | Apply the quiet-scan probability to the normal tail. Numerical integration checks both thresholds, detection and the union bound design. |
| E2-012 | Fluctuating reference | Integrate the radial density and average conditional tails. Quadrature against the reference sum density checks both multipliers and signal detection. |

### Receiver presentation checks

- The PDF layout check covered 110 worked problems in 275 pages, with
  four quick-reference pages in the book and four in the companion.
  The 29-page excerpt passed the same problem, step and hint checks.
- All 54 internal excerpt links and 442 internal book links resolved.
  Each receiver problem was reachable from the excerpt cover and book
  introduction. Its hint link led to a page with a return link.
- Visual inspection covered the receiver spreads and hints, the six
  print diagrams and the excerpt cover. Numerical tests also check the
  samples plotted for reflected power and scan probability.
- In Chromium at widths of 320 and 1240 pixels, each of the twelve
  practice pages opened with all disclosures closed. The keyboard opened
  all three hints and the solution without page-level horizontal overflow.
  These are browser checks. Physical phone and reader trials remain open.
- Byte comparisons confirmed unchanged beta problem manuscripts and quick
  reference, and an unchanged test stand manuscript from `828a5ad`.

## Engineering draft

On December 31, 2026, Codex developed the following problems on
`for-engineers` from beta.1 (`ca9975e`). The evidence covers author
derivations and numerical checks in [the engineering tests](../tests/test_engineering.py).
Independent review and engineering reader trials are pending. The problems
use idealized models and illustrative data.

| ID | Question | Derivation and numerical evidence |
|---|---|---|
| E1-001 | The first pulse passes | Integrate one energy balance for the mean and propagate the two constant-power segments for the peak. The peak map contracts for every positive period. Time stepping from cold checks the first and settled peaks and brackets the threshold between 10.664 and 10.665 seconds. |
| E1-002 | Keeping the production rate | Sum retained energy by age, compare positive terms for conductance and differentiate the mean weight for duration. Time stepping checks all six widths at three conductances, both power constraints and the continuous-input limit. At the lowest conductance an eight-second pulse misses by about 0.018 K. |
| E1-003 | What time belongs on the force reading? | Pair equal offsets from the center to separate lag and phase. Midpoint quadrature checks ramp readings at three phases for 50 Hz and a counterexample at 49 Hz for both allowed widths. |
| E1-004 | Two readings with the same delay | A second average squares the ripple multiplier. Taylor's bound and the second moment of the triangular weight bound curvature bias by 1 mN. Nested quadrature checks a quadratic signal at four frequencies and two phases. The guarantee assumes continuous averages. |
| E1-005 | A smaller gap and a moving tool | Sum and difference balances separate common and relative motion. Direct elimination checks the displacements of the uncoupled, measured and adjusted systems. Central differences check both stiffness sensitivities. |
| E1-006 | Where should the extra springs go? | The worst split is at either endpoint. Strict convexity leaves two neighboring integer candidates. Elimination checks all eleven allocations at 101 splits each, including equal loading. The ideal travel margin excludes manufacturing tolerances. |

The heater pair first appeared in `a0395d8`. Revision `7103b29` adds the
force and fixture pairs and the follow-up links. The six engineering pages
were exercised with keyboard controls in Chromium at viewport widths of
320 and 1240 pixels. Each hint and solution opened from its closed state.
The [interactive models](../site/.vitepress/theme/stand.js) use the
equations from E1-002, E1-004 and E1-006. Their [regression tests](../tests/stand.test.js)
check the temperature trace at switches, the ripple bound on the frequency
grid and force balance at every selectable load and allocation. These are
model calculations. We have no measurements from a physical stand.

The local production build was checked in Chromium at 320 and 1280 pixels.
Keyboard changes to all five controls reproduced the worked examples,
including the change in verdict between eight and nine seconds under weak
cooling. At 375 pixels each of the six practice links led back to the
corresponding experiment. These are browser viewport checks. Physical
device use and reader feedback remain open.

For an engineering reader trial, ask for a prediction before the first
hint and record which observation motivated the calculation. Then ask what
changes if the energy is fixed, the ripple drifts or the tool changes sides.
The original beta review below applies only to the original 92.

## Published beta review

The [December editorial review](EDITORIAL_REVIEW_2026-12-29.md) covers all
92 problems in revision `9509912` and the resulting corrections. For the
calculation, domain checks and findings for any ID in the table, see the
corresponding December record.

| Chapters | Problems | December evidence |
|---|---:|---|
| D4 and D3 | 33 | [Differentiation](editorial-differentiation.md) |
| I4 and I3 | 35 | [Integration](editorial-integration.md) |
| D1, D2, I1 and I2 | 24 | [Reference exercises](editorial-exercises.md) |

These records document analytical and editorial work by agents. External
reader feedback remains pending. For future corrections, include the
revision, the reviewer, the derivation and domain checks, any independent
verification, the findings and the limitations.

## Earlier review history

[The November 5 report](REVIEW_2026-11-05.md) covers the original 52 problems
and the first 20 additions at `ca49cd0`. [The November 6 recheck](RECHECK_2026-11-06.md)
covers those 72 problems at `1d2632c`. [The second expansion](EXPANSION_2_2026-11-06.md)
added another 20 with separate author derivations and independent reviews.
The table retains these earlier evidence links alongside the current titles.

## Problem audit

| ID | Title | Beta audit | Evidence / unresolved findings | Fresh recheck, Nov 6 |
|---|---|---|---|---|
| D4-001 | A variable power near an excluded input | Analytical agent review complete | [Evidence](audit-d4.md) | [Rechecked](recheck-2026-11-06-d4.md) |
| D4-002 | An angle defined by a hyperbolic function | Analytical agent review complete | [Evidence](audit-d4.md) | [Rechecked](recheck-2026-11-06-d4.md) |
| D4-003 | A logarithmic ratio of radicals | Analytical agent review complete | [Evidence](audit-d4.md) | [Rechecked](recheck-2026-11-06-d4.md) |
| D4-004 | A coupled quadric and a constrained path | Analytical agent review complete | [Evidence](audit-d4.md) | [Rechecked](recheck-2026-11-06-d4.md) |
| D4-005 | A complex response with a delay parameter | Analytical agent review complete | [Evidence](audit-d4.md) | [Rechecked](recheck-2026-11-06-d4.md) |
| D4-006 | An integral with two moving endpoints | Analytical agent review complete | [Evidence](audit-d4.md) | [Rechecked](recheck-2026-11-06-d4.md) |
| D4-007 | A finite value with an oscillating slope | Author and independent analytical agent reviews complete | [Derivation](expansion-d4.md); [second review](expansion-differentiation-review.md) | [Rechecked](recheck-2026-11-06-d4.md) |
| D4-008 | A coupled exponential constraint | Author and independent analytical agent reviews complete | [Derivation](expansion-d4.md); [second review](expansion-differentiation-review.md) | [Rechecked](recheck-2026-11-06-d4.md) |
| D4-009 | A response selected by a bounded maximum | Author and independent analytical agent reviews complete | [Derivation](expansion-d4.md); [second review](expansion-differentiation-review.md) | [Rechecked](recheck-2026-11-06-d4.md) |
| D4-010 | A matrix exponential across a change of regime | Author and independent analytical agent reviews complete | [Derivation](expansion-d4.md); [second review](expansion-differentiation-review.md) | [Rechecked](recheck-2026-11-06-d4.md) |
| D4-011 | A scalar response on symmetric positive matrices | Author and independent analytical agent reviews complete | [Derivation](expansion-d4.md); [second review](expansion-differentiation-review.md) | [Rechecked](recheck-2026-11-06-d4.md) |
| D4-012 | A folded angle and its continuous lift | Author and independent analytical agent reviews complete | [Derivation](expansion-2-d4.md); [second review](expansion-2-differentiation-review.md) | Added after the 72-problem recheck. |
| D4-013 | A phase zero in a complex response | Author and independent analytical agent reviews complete | [Derivation](expansion-2-d4.md); [second review](expansion-2-differentiation-review.md) | Added after the 72-problem recheck. |
| D4-014 | Constant determinant along a changing matrix response | Author and independent analytical agent reviews complete | [Derivation](expansion-2-d4.md); [second review](expansion-2-differentiation-review.md) | Added after the 72-problem recheck. |
| D4-015 | A cubic constraint at the edge of a branch | Author and independent analytical agent reviews complete | [Derivation](expansion-2-d4.md); [second review](expansion-2-differentiation-review.md) | Added after the 72-problem recheck. |
| D4-016 | A smooth approximation to an absolute value | Author and independent analytical agent reviews complete | [Derivation](expansion-2-d4.md); [second review](expansion-2-differentiation-review.md) | Added after the 72-problem recheck. |
| D3-001 | Waveguide sensitivity at cutoff | Analytical agent review complete | [Evidence](audit-d3.md) | [Rechecked](recheck-2026-11-06-d3.md) |
| D3-002 | Spatial gradient of a complex Green kernel | Analytical agent review complete | [Evidence](audit-d3.md) | [Rechecked](recheck-2026-11-06-d3.md) |
| D3-003 | RF phase and the branch cut | Analytical agent review complete | [Evidence](audit-d3.md) | [Rechecked](recheck-2026-11-06-d3.md) |
| D3-004 | Ellipsoid height and surface normal | Analytical agent review complete | [Evidence](audit-d3.md) | [Rechecked](recheck-2026-11-06-d3.md) |
| D3-005 | A one-sheet hyperboloid | Analytical agent review complete | [Evidence](audit-d3.md) | [Rechecked](recheck-2026-11-06-d3.md) |
| D3-006 | A matrix-defined anisotropic scalar field | Analytical agent review complete | [Evidence](audit-d3.md) | [Rechecked](recheck-2026-11-06-d3.md) |
| D3-007 | A coupled field response | Analytical agent review complete | [Evidence](audit-d3.md) | [Rechecked](recheck-2026-11-06-d3.md) |
| D3-008 | A quadratic response near loss of invertibility | Author and independent analytical agent reviews complete | [Derivation](expansion-d3.md); [second review](expansion-differentiation-review.md) | [Rechecked](recheck-2026-11-06-d3.md) |
| D3-009 | Energy carried by coupled tensor components | Author and independent analytical agent reviews complete | [Derivation](expansion-d3.md); [second review](expansion-differentiation-review.md) | [Rechecked](recheck-2026-11-06-d3.md) |
| D3-010 | An anisotropic energy with turning principal directions | Author and independent analytical agent reviews complete | [Derivation](expansion-d3.md); [second review](expansion-differentiation-review.md) | [Rechecked](recheck-2026-11-06-d3.md) |
| D3-011 | A direction traced by three competing components | Author and independent analytical agent reviews complete | [Derivation](expansion-d3.md); [second review](expansion-differentiation-review.md) | [Rechecked](recheck-2026-11-06-d3.md) |
| D3-012 | A finite value left after a point-source subtraction | Author and independent analytical agent reviews complete | [Derivation](expansion-d3.md); [second review](expansion-differentiation-review.md) | [Rechecked](recheck-2026-11-06-d3.md) |
| D3-013 | Two fixed foci and a distance response | Author and independent analytical agent reviews complete | [Derivation](expansion-2-d3.md); [second review](expansion-2-differentiation-review.md) | Added after the 72-problem recheck. |
| D3-014 | A scalar response unchanged by rescaling | Author and independent analytical agent reviews complete | [Derivation](expansion-2-d3.md); [second review](expansion-2-differentiation-review.md) | Added after the 72-problem recheck. |
| D3-015 | A changing tensor measured in fixed coordinates | Author and independent analytical agent reviews complete | [Derivation](expansion-2-d3.md); [second review](expansion-2-differentiation-review.md) | Added after the 72-problem recheck. |
| D3-016 | A positive matrix branch with coupled entries | Author and independent analytical agent reviews complete | [Derivation](expansion-2-d3.md); [second review](expansion-2-differentiation-review.md) | Added after the 72-problem recheck. |
| D3-017 | A radial map with changing local scales | Author and independent analytical agent reviews complete | [Derivation](expansion-2-d3.md); [second review](expansion-2-differentiation-review.md) | Added after the 72-problem recheck. |
| I4-001 | A difference of exponential kernels | Analytical agent review complete | [Evidence](audit-i4.md) | [Rechecked](recheck-2026-11-06-i4.md) |
| I4-002 | A logarithmic kernel on a finite interval | Analytical agent review complete | [Evidence](audit-i4.md) | [Rechecked](recheck-2026-11-06-i4.md) |
| I4-003 | A damped difference of oscillatory kernels | Analytical agent review complete | [Evidence](audit-i4.md) | [Rechecked](recheck-2026-11-06-i4.md) |
| I4-004 | A weighted logarithm with limiting parameter values | Analytical agent review complete | [Evidence](audit-i4.md) | [Rechecked](recheck-2026-11-06-i4.md) |
| I4-005 | Flux through a translated ellipsoid | Analytical agent review complete | [Evidence](audit-i4.md) | [Rechecked](recheck-2026-11-06-i4.md) |
| I4-006 | A panel kernel at positive observation distance | Analytical agent review complete | [Evidence](audit-i4.md) | [Rechecked](recheck-2026-11-06-i4.md) |
| I4-007 | An oblique ellipsoidal cap | Author and independent analytical agent reviews complete | [Derivation](expansion-i4.md); [second review](expansion-integration-review.md) | [Rechecked](recheck-2026-11-06-i4.md) |
| I4-008 | Two pairs of poles off the real axis | Author and independent analytical agent reviews complete | [Derivation](expansion-i4.md); [second review](expansion-integration-review.md) | [Rechecked](recheck-2026-11-06-i4.md) |
| I4-009 | An accumulated matrix response | Author and independent analytical agent reviews complete | [Derivation](expansion-i4.md); [second review](expansion-integration-review.md) | [Rechecked](recheck-2026-11-06-i4.md) |
| I4-010 | A Gaussian with a moving truncation | Author and independent analytical agent reviews complete | [Derivation](expansion-i4.md); [second review](expansion-integration-review.md) | [Rechecked](recheck-2026-11-06-i4.md) |
| I4-011 | A circular aperture transform | Author and independent analytical agent reviews complete | [Derivation](expansion-i4.md); [second review](expansion-integration-review.md) | [Rechecked](recheck-2026-11-06-i4.md) |
| I4-012 | A Gaussian on a rotated ellipsoid | Author and independent analytical agent reviews complete | [Derivation](expansion-2-i4.md); [second review](expansion-2-integration-review.md) | Added after the 72-problem recheck. |
| I4-013 | A hyperboloidal shell | Author and independent analytical agent reviews complete | [Derivation](expansion-2-i4.md); [second review](expansion-2-integration-review.md) | Added after the 72-problem recheck. |
| I4-014 | An ellipse with a nonuniform line weight | Author and independent analytical agent reviews complete | [Derivation](expansion-2-i4.md); [second review](expansion-2-integration-review.md) | Added after the 72-problem recheck. |
| I4-015 | A Gaussian matrix moment | Author and independent analytical agent reviews complete | [Derivation](expansion-2-i4.md); [second review](expansion-2-integration-review.md) | Added after the 72-problem recheck. |
| I4-016 | A difference divided by a logarithm | Author and independent analytical agent reviews complete | [Derivation](expansion-2-i4.md); [second review](expansion-2-integration-review.md) | Added after the 72-problem recheck. |
| I3-001 | Sine over a half-period | Analytical agent review complete | [Evidence](audit-i3.md) | [Rechecked](recheck-2026-11-06-i3.md) |
| I3-002 | An oscillatory ratio on a finite interval | Analytical agent review complete | [Evidence](audit-i3.md) | [Rechecked](recheck-2026-11-06-i3.md) |
| I3-003 | A sine kernel with vanishing damping | Analytical agent review complete | [Evidence](audit-i3.md) | [Rechecked](recheck-2026-11-06-i3.md) |
| I3-004 | A finite aperture integral at phase matching | Analytical agent review complete | [Evidence](audit-i3.md) | [Rechecked](recheck-2026-11-06-i3.md) |
| I3-005 | A reciprocal kernel with an interior pole | Analytical agent review complete | [Evidence](audit-i3.md) | [Rechecked](recheck-2026-11-06-i3.md) |
| I3-006 | The potential near a finite line source | Analytical agent review complete | [Evidence](audit-i3.md) | [Rechecked](recheck-2026-11-06-i3.md) |
| I3-007 | A weakly singular CEM panel integral | Analytical agent review complete | [Evidence](audit-i3.md) | [Rechecked](recheck-2026-11-06-i3.md) |
| I3-008 | An ellipsoidal weighted volume | Analytical agent review complete | [Evidence](audit-i3.md) | [Rechecked](recheck-2026-11-06-i3.md) |
| I3-009 | A band on a one-sheet hyperboloid | Analytical agent review complete | [Evidence](audit-i3.md) | [Rechecked](recheck-2026-11-06-i3.md) |
| I3-010 | A squared aperture kernel | Author and independent analytical agent reviews complete | [Derivation](expansion-i3.md); [second review](expansion-integration-review.md) | [Rechecked](recheck-2026-11-06-i3.md) |
| I3-011 | A logarithmic moment at an endpoint | Author and independent analytical agent reviews complete | [Derivation](expansion-i3.md); [second review](expansion-integration-review.md) | [Rechecked](recheck-2026-11-06-i3.md) |
| I3-012 | A shrinking layer and its parameter derivative | Author and independent analytical agent reviews complete | [Derivation](expansion-i3.md); [second review](expansion-integration-review.md) | [Rechecked](recheck-2026-11-06-i3.md) |
| I3-013 | Two closed paths around an excluded axis | Author and independent analytical agent reviews complete | [Derivation](expansion-i3.md); [second review](expansion-integration-review.md) | [Rechecked](recheck-2026-11-06-i3.md) |
| I3-014 | A source inside a triangular panel | Author and independent analytical agent reviews complete | [Derivation](expansion-i3.md); [second review](expansion-integration-review.md) | [Rechecked](recheck-2026-11-06-i3.md) |
| I3-015 | A logarithmic kernel with a moving interior pole | Author and independent analytical agent reviews complete | [Derivation](expansion-2-i3.md); [second review](expansion-2-integration-review.md) | Added after the 72-problem recheck. |
| I3-016 | Surface area with three unequal semiaxes | Author and independent analytical agent reviews complete | [Derivation](expansion-2-i3.md); [second review](expansion-2-integration-review.md) | Added after the 72-problem recheck. |
| I3-017 | A circular source observed away from its axis | Author and independent analytical agent reviews complete | [Derivation](expansion-2-i3.md); [second review](expansion-2-integration-review.md) | Added after the 72-problem recheck. |
| I3-018 | A panel with a linearly varying weight | Author and independent analytical agent reviews complete | [Derivation](expansion-2-i3.md); [second review](expansion-2-integration-review.md) | Added after the 72-problem recheck. |
| I3-019 | A finite aperture with quadratic phase | Author and independent analytical agent reviews complete | [Derivation](expansion-2-i3.md); [second review](expansion-2-integration-review.md) | Added after the 72-problem recheck. |
| D1-001 | Polynomial differentiation by linearity | Analytical agent review complete | [Evidence](audit-reference-exercises.md) | [Rechecked](recheck-2026-11-06-d1-d2.md) |
| D1-002 | Radicals and negative powers | Analytical agent review complete | [Evidence](audit-reference-exercises.md) | [Rechecked](recheck-2026-11-06-d1-d2.md) |
| D1-003 | Differentiation with fixed parameters | Analytical agent review complete | [Evidence](audit-reference-exercises.md) | [Rechecked](recheck-2026-11-06-d1-d2.md) |
| D1-004 | Cancellation and a removable singularity | Analytical agent review complete | [Evidence](audit-reference-exercises.md) | [Rechecked](recheck-2026-11-06-d1-d2.md) |
| D1-005 | Difference-quotient derivation | Analytical agent review complete | [Evidence](audit-reference-exercises.md) | [Rechecked](recheck-2026-11-06-d1-d2.md) |
| D1-006 | Algebraic reduction before differentiation | Analytical agent review complete | [Evidence](audit-reference-exercises.md) | [Rechecked](recheck-2026-11-06-d1-d2.md) |
| D2-001 | Differentiate a composition | Analytical agent review complete | [Evidence](audit-reference-exercises.md) | [Rechecked](recheck-2026-11-06-d1-d2.md) |
| D2-002 | A polynomial times a sine | Analytical agent review complete | [Evidence](audit-reference-exercises.md) | [Rechecked](recheck-2026-11-06-d1-d2.md) |
| D2-003 | A quotient with an excluded input | Analytical agent review complete | [Evidence](audit-reference-exercises.md) | [Rechecked](recheck-2026-11-06-d1-d2.md) |
| D2-004 | An exponential of a quadratic | Analytical agent review complete | [Evidence](audit-reference-exercises.md) | [Rechecked](recheck-2026-11-06-d1-d2.md) |
| D2-005 | Logarithmic composition | Analytical agent review complete | [Evidence](audit-reference-exercises.md) | [Rechecked](recheck-2026-11-06-d1-d2.md) |
| D2-006 | Square-root composition | Analytical agent review complete | [Evidence](audit-reference-exercises.md) | [Rechecked](recheck-2026-11-06-d1-d2.md) |
| D2-007 | Nested trigonometric composition | Analytical agent review complete | [Evidence](audit-reference-exercises.md) | [Rechecked](recheck-2026-11-06-d1-d2.md) |
| I1-001 | Polynomial antiderivatives by linearity | Analytical agent review complete | [Evidence](audit-reference-exercises.md) | [Rechecked](recheck-2026-11-06-i1-i2.md) |
| I1-002 | The reciprocal rule and two separate intervals | Analytical agent review complete | [Evidence](audit-reference-exercises.md) | [Rechecked](recheck-2026-11-06-i1-i2.md) |
| I1-003 | Evaluate at both endpoints | Analytical agent review complete | [Evidence](audit-reference-exercises.md) | [Rechecked](recheck-2026-11-06-i1-i2.md) |
| I1-004 | Reverse an exponential chain rule | Analytical agent review complete | [Evidence](audit-reference-exercises.md) | [Rechecked](recheck-2026-11-06-i1-i2.md) |
| I1-005 | Integrate a trigonometric sum | Analytical agent review complete | [Evidence](audit-reference-exercises.md) | [Rechecked](recheck-2026-11-06-i1-i2.md) |
| I1-006 | Signed accumulation versus area | Analytical agent review complete | [Evidence](audit-reference-exercises.md) | [Rechecked](recheck-2026-11-06-i1-i2.md) |
| I2-001 | Evaluate a definite integral | Analytical agent review complete | [Evidence](audit-reference-exercises.md) | [Rechecked](recheck-2026-11-06-i1-i2.md) |
| I2-002 | A derivative match needing a fixed multiplier | Analytical agent review complete | [Evidence](audit-reference-exercises.md) | [Rechecked](recheck-2026-11-06-i1-i2.md) |
| I2-003 | A cubic inside an exponential | Analytical agent review complete | [Evidence](audit-reference-exercises.md) | [Rechecked](recheck-2026-11-06-i1-i2.md) |
| I2-004 | A trigonometric input inside a reciprocal | Analytical agent review complete | [Evidence](audit-reference-exercises.md) | [Rechecked](recheck-2026-11-06-i1-i2.md) |
| I2-005 | Transforming reversed endpoints | Analytical agent review complete | [Evidence](audit-reference-exercises.md) | [Rechecked](recheck-2026-11-06-i1-i2.md) |

## Reference and reader reviews

| Area | Status | Evidence and remaining work |
|---|---|---|
| Notation and methods | Reviewed | [Initial audit](audit-references.md) and [December corrections](EDITORIAL_REVIEW_2026-12-29.md#notation-and-reference-material) |
| Standalone and embedded quick reference | Reviewed | [Four pages in both editions](EDITORIAL_REVIEW_2026-12-29.md#print-edition) |
| Supporting tricks and identities | Reviewed | [Initial audit](audit-references.md) and [worked examples](EDITORIAL_REVIEW_2026-12-29.md#notation-and-reference-material) |
| Editorial review and pagination | Agent review complete | [Page survey and PDF checks](EDITORIAL_REVIEW_2026-12-29.md#print-edition) |
| Mobile layout and keyboard use | Browser tests | [Web checks](EDITORIAL_REVIEW_2026-12-29.md#reading-site). Physical device trials remain open. |
| Grayscale printing and reference use | Grayscale renderings reviewed | [Pages inspected](EDITORIAL_REVIEW_2026-12-29.md#print-edition). A physical print trial remains open. |
| Representative external reader trials | Pending | No independent reader feedback has been recorded. |
