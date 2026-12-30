# Editorial and mathematical review of the 35 main integration problems

The integration agent reviewed the prompts, hints, derivations, domain arguments
and checks in I4 and I3 at baseline `9509912`. This review included recalculating
the results and editing both manuscripts. The final answers held up. Several
intermediate claims and hints needed corrections, particularly the sign in
I4-009, the endpoint argument in I4-006, the vanishing quantity in I4-014 and
the primitive in I3-015. This is an agent review. External reader trials and
evaluation of the final page layout are separate activities.

## Parameter integrals and geometric accumulation

| ID | Calculation and finding |
|---|---|
| I4-001 | Integrating in the rate first gives $\ln(b/a)$ with the correct orientation for either order of $a,b$. The new bound $\exp(-b_0x/2)$ justifies the derivative check. At $a=0$ Tonelli still applies with infinite value. |
| I4-002 | Differentiating and extending at zero gives slope one. The convergent series gives $J(-1)=-\pi^2/6$. The mean value theorem now connects divergence of interior derivatives to the endpoint difference quotient. |
| I4-003 | Differentiation in $c$ gives $c/(a^2+c^2)$, including zero by smooth extension. Integration from $b$ fixes the logarithm’s sign. The uniform tail $2/(qR)$ requires $q>0$, explaining the separate zero frequencies. |
| I4-004 | The half-angle substitution gives $\pi/\sqrt{1-\lambda^2}$ for the reciprocal integral. Step 5 now removes the apparent singularity in the derivative at zero before fixing the primitive. Both endpoint values are $-\pi\ln2$, with nonintegrable second-order poles in the derivative kernels. |
| I4-005 | The punctured-volume normal on the inner sphere is negative radial. The sphere contributes $-4\pi$, giving outer flux $4\pi$ inside and zero outside. The normal conventions are now explicit. |
| I4-006 | The original remainder is bounded by $h^2/(2\sqrt2)$. This proves the right derivative. Step 7 separately bounds the positive-distance derivative plus $\pi/4$ between zero and $h/\sqrt2$, which establishes the derivative limit required by the question. |
| I4-007 | Scaling gives transformed normal $\mathbf D\mathbf n$. The cap height enters quadratically at tangency. The section relation now includes the zero-area cases at and beyond tangency, with the original normal length retained. |
| I4-008 | The two quadratic factors give two conjugate pairs, coalescing into two double poles at equality. The revised title and setup reflect that count. At equality the fixed-$b$ derivative is $-3\pi/(8a^4)$, half the derivative along the diagonal. |
| I4-009 | Corrected Step 2 to give the negative resolvent derivative. Integrating the two ordered terms gives $-\mathbf A_0^{-1}\mathbf H\mathbf A_0^{-1}$. The scalar check now differentiates $1/A(t)$ before evaluation. |
| I4-010 | The shifted bounds preserve the sign even below $-L$. Both derivative calculations give $\exp(-(t+L)^2)$, and the tail estimate works on both sides for $t+L\ne0$. |
| I4-011 | The area measure contributes $r$ separately from the unit-modulus exponential. An explicit integration by parts now gives the angular recurrence. The disk second and fourth moments give the coefficients $-\pi a^4/8$ and $\pi a^6/192$ in the approximation and its error bound. |
| I4-012 | The positive square root preserves orientation. Transforming before differentiation yields the trace factor and includes the moving boundary. The test path has eigenvalues $3+t,1-t,4$ and relative slope $1/3$ at zero. |
| I4-013 | The lateral normal is horizontal only at the waist. The axial term cancels the extra $z^2$ term elsewhere. Both caps contribute positively and all three contributions add to three times the volume. |
| I4-014 | The auxiliary function vanishes at the endpoints, while its derivative generally does not. Step 2 now states the correct reason for a zero integral. The weighted sine moments reproduce the two expansion coefficients and the remainder factor $35/1024$. |
| I4-015 | The determinant and inverse perturbations give both terms in the derivative of the moment. The isotropic fourth moment is now evaluated independently as $15Z_0/(4\alpha^2)$. The covariance slope is $-7/50$ in entries $(1,2)$ and $(2,1)$, with other off-diagonal slopes zero. |
| I4-016 | Integrating the exponent from $b$ to $a$ gives $\ln((a+1)/(b+1))$ and both partials with their correct signs. Unequal exponents require a separate zero-endpoint analysis. The diagonal and fixed-ratio paths have different limits. |

## Oscillatory and singular integrals

| ID | Calculation and finding |
|---|---|
| I3-001 | Reflection now explains why the two inverse branches add. Both give one. The direct chain-rule comparison with an extra cosine gives zero. |
| I3-002 | The sign of $k$ is carried by the oriented upper endpoint. Integrating the fifth-order sine error after dividing by $x$ gives the coefficient $1/600$. |
| I3-003 | The decreasing-tail estimate $2/(kA)$ proves convergence to $\pi/2$ at zero damping. The right slope there is $-1/k$, while integrating the formal derivative produces an oscillating endpoint term. |
| I3-004 | Factoring about the center gives length times a phase and a real sinc. The solution now names every amplitude zero, $\Delta=2\pi n/L$ for nonzero integer $n$, and distinguishes the phase at sign changes. |
| I3-005 | Unequal cutoffs leave $\ln(\delta_-/\delta_+)$. The revised hint no longer suggests that only exactly equal exclusions can cancel the divergence. Endpoint divergences have opposite signs. |
| I3-006 | The transformed primitive and the integral of the derivative both give $-2L/(\rho\sqrt{\rho^2+L^2})$. Endpoint evaluation now follows the book’s vertical-bar convention. |
| I3-007 | The determinant cancels the radial singularity only to first order. The weak kernel gives $\operatorname{arsinh}(1)$ and the stronger kernel retains the divergent integral of $1/u$. |
| I3-008 | Scaling gives $abc$ and spherical coordinates give $r^2\sin\theta$. The coefficient $2.3809797\ldots$ agrees with I4-012 for a diagonal form and lies between the weighted volume bounds. |
| I3-009 | The cross product and odd primitive give a zero-width limit of zero and leading large-band growth $2\sqrt2\pi\ell^2\sinh^2 U$. The title now leaves the convergence question open. |
| I3-010 | Rescaling and integration by parts give $\pi\lvert a\rvert/2$. The differentiated tails converge uniformly near each nonzero $a$. The revised proof handles the almost-everywhere qualification when ruling out common domination near zero. |
| I3-011 | With $x=\exp(-t)$ the moment becomes $3\zeta(3)/2$. The finite geometric remainder keeps its sign. The independent positive tail bound falls below $10^{-10}$ at $T=30$. |
| I3-012 | The shrinking interval retains $\arctan c$ and the rest of any fixed interval away from zero loses its mass. The derivative tends to $-1$ although the integral of its pointwise limit diverges. The signed fifth-order error confirms the cubic overestimate. |
| I3-013 | Direct tangents give the centered circulation $2\pi$ and a single-valued angle gives zero on the displaced path. The orientation of both components of the punctured surface now follows explicitly from the upward normal. |
| I3-014 | The three determinants are $y_0,1-x_0,x_0-y_0$. The new Cartesian check spells out both substitutions and both Jacobian factors at the logarithmically divergent slice. |
| I3-015 | Corrected the second hint to $-\operatorname{Li}_2(1-t)$. The derivatives of the two constant combinations are now displayed. They yield $\pi^2/3-\operatorname{Li}_2(a)-\ln^2(a)/2$ and the midpoint value $\pi^2/4$. |
| I3-016 | The cross product gives the three area scales $bc,ac,ab$. The original first-order bound is retained. A second-derivative estimate now gives a practical second-order bound, including the effects of axis ratio and both grid sizes. |
| I3-017 | Halving the angle and reflecting gives $4K(m)/d$. The reverse triangle inequality and mean value theorem now control the replacement of $d$ by $2a$ in the logarithm and its prefactor. The additive error tends to zero at fixed $a$. |
| I3-018 | The three moments are $\operatorname{arsinh}(1)$, half that value, and $(\sqrt2-1)/2$. The derivative is $-\pi\alpha/4$. The linear weights admit an integrable $C/R$ derivative bound. The radial primitive and the factor $\pi/4$ are now explicit. |
| I3-019 | The damped square-root product is constant, fixing the branch. Subtracting the two tails gives the sign $1/\mathrm i$ and the second integration by parts gives error at most $1/(k^2a^3)$. The new small-parameter check compares both Fresnel coefficients directly. |

## Supplementary checks

These one-off calculations supplement the proofs and are separate from the maintained test count.

- For I4-006, integrating the original derivative in $y$ and setting $x=hu$ gives the kernel $-u/((1+u^2)\sqrt{1+2u^2})$ on $[0,1/h]$. SciPy quadrature respected the derivative bound for $h=10^{-5},0.003,0.08,0.5,2,100$.
- For I3-016, 24 midpoint sums were compared with the triaxial ellipsoid area in terms of incomplete elliptic integrals, using the exact sphere formula at equality. The four triples were $(3,2,1)$, $(40,1,0.2)$, $(5,4.999,4.998)$ and $(1,1,1)$. Six grids from $1$ by $1$ to $367$ by $367$ satisfied both error bounds. For $(3,2,1)$ on the finest grid the observed error was about $0.0000576$, below the new bound $0.000995$ rounded upward.
- With 36-digit mpmath arithmetic, the derivative of the corrected primitive and the two constant combinations in I3-015 agreed with their expected values at five arguments, including $10^{-12}$ and $0.999999999$. Radial Gaussian quadrature reproduced the isotropic trace in I4-015 for $\alpha=0.1,0.7,3,125$.
- The manuscript parser found 16 I4 and 19 I3 problems. All have three hints, consecutive solution steps and matched display and delimiter pairs.
