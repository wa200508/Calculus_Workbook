# About this workbook

A network analyzer shows a deep dip in reflected power at the center of
the band. Will the receiver pass? Before doing any algebra, sketch the
two edges of the dip. Which one will move farther when the capacitor
comes in at the low end of its tolerance?

This workbook is for electrical engineering graduates who have studied
calculus. The receiver problems use idealized subsystems with their own
test conditions. Each pair changes one assumption. Try to predict which
measurement will change, then find the calculation that can settle the question.

## Following a signal

- **RF.** Compare a [center match](ELECTRICAL_ENGINEERING.md#e2-001--a-perfect-match-on-the-bench)
  and a [production tolerance](ELECTRICAL_ENGINEERING.md#e2-002--one-capacitor-for-the-entire-band). What does the power reading hide?
- **Circuit design.** In [E2-003](ELECTRICAL_ENGINEERING.md#e2-003--a-tone-that-lands-in-the-passband) and [E2-004](ELECTRICAL_ENGINEERING.md#e2-004--the-missing-buffer), trace the path of the current
  that charges the second capacitor. What changes if the buffer goes away?
- **Fields.** In [E2-005](ELECTRICAL_ENGINEERING.md#e2-005--a-source-panel-under-the-probe) and [E2-006](ELECTRICAL_ENGINEERING.md#e2-006--a-mesh-that-loses-the-electric-field), draw the rings under a probe and mark
  the ones a field solver samples. Which rings dominate as the probe moves closer?
- **Signal processing.** In [E2-007](ELECTRICAL_ENGINEERING.md#e2-007--a-quieter-trace-and-a-weaker-tone) and [E2-008](ELECTRICAL_ENGINEERING.md#e2-008--a-strong-neighbor-in-the-spectrum), draw the rotating voltages.
  When would you want them to cancel?
- **Estimation.** In [E2-009](ELECTRICAL_ENGINEERING.md#e2-009--a-noisy-channel-worth-keeping) and [E2-010](ELECTRICAL_ENGINEERING.md#e2-010--a-calibration-that-drifts), separate shared interference
  from independent errors. Can changing the sampling order remove drift?
- **Detection.** In [E2-011](ELECTRICAL_ENGINEERING.md#e2-011--one-alarm-in-a-hundred-channels) and [E2-012](ELECTRICAL_ENGINEERING.md#e2-012--a-threshold-set-by-nearby-bins), specify what counts as one false
  alarm. What changes if you have to estimate the noise level too?

## Other experiments

- Check heat accumulation in [E1-001](ENGINEERING.md#e1-001--the-first-pulse-passes) and [E1-002](ENGINEERING.md#e1-002--keeping-the-production-rate). Compare the changing interval in [D4-006](DIFFERENTIATION_MIXED.md#d4-006--an-integral-with-two-moving-endpoints).
- Compare the force readings in [E1-003](ENGINEERING.md#e1-003--what-time-belongs-on-the-force-reading) and [E1-004](ENGINEERING.md#e1-004--two-readings-with-the-same-delay) with spatial averaging in [I3-004](INTEGRATION_DOMAINS.md#i3-004--a-finite-aperture-integral-at-phase-matching).
- Vary the load on two carriages in [E1-005](ENGINEERING.md#e1-005--a-smaller-gap-and-a-moving-tool) and [E1-006](ENGINEERING.md#e1-006--where-should-the-extra-springs-go). Try the coupled system in [D3-007](DIFFERENTIATION_FIELDS.md#d3-007--a-coupled-field-response).

## Working through a problem

Predict a sign, a symmetry or a limiting value. Name the quantity you can
control and what stays fixed. In print each solution follows its statement.
The separate hints appendix gives three ways back into the problem.
On the practice pages you can reveal one hint at a time.

A **CHOICE** explains why the calculation fits. **DOMAIN** marks where
it applies. **ALGEBRA** is blue and a supporting **TRICK** is purple.
Use the four-page quick reference for formulas. Finish with a **CHECK**
against the original measurement, its units and your prediction.
