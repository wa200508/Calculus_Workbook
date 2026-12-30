# Editorial and mathematical review of the main differentiation problems

The differentiation review agent checked all 33 statements, 99 hints and 33
worked solutions in the two main differentiation chapters, starting from
revision `9509912`. This was an analytical and editorial pass. It included
recalculating the displayed results, examining exceptional inputs and checking
the revised reasoning. The primary answers held up. Several arguments needed
correction or completion. This record describes the changes in the manuscript
and the evidence for each ID. Human reader trials and rendered layout checks
are separate work.

## D4 · Nonlinear scalar and parameter problems

| ID | Analytical check and editorial action |
|---|---|
| D4-001 | Factored the base as $x^2(1+O(x^2))$. The logarithm gives a difference quotient $2\ln\lvert x\rvert+o(1)$ after exponentiation. Separated the algebra and added a mean value theorem check on both sides of zero. |
| D4-002 | The positive sine on $(0,\pi)$ gives first derivative $-1/\cosh x$ and second derivative $\sinh x/\cosh^2 x$. Added a monotonicity check on the sign. |
| D4-003 | The two radical factors are positive reciprocals. Their log ratio is twice the inverse hyperbolic sine, with derivative $2/\sqrt{1+x^2}$. Clarified the domain and the stable expression for either sign. |
| D4-004 | Completing the square gives $(x+2z)^2=2-x^2-2y^2$. Showed both implicit quotients before simplification and explained why the path gives $\sin(t)/2$. |
| D4-005 | The conjugate ratio contributes $2\arctan(\omega\tau)$. Checked the delay sign for zero delay, the two threshold regimes and equality. Step 5 now distinguishes no jumps for $T=0$ from the unique crossings of successive odd multiples of $\pi$ for $T>0$. |
| D4-006 | The endpoint terms at zero add to $1/2$, and the interior contributes $\pi/4-1$. Replaced an unsupported numerical-check sentence with a direct uniform expansion of the integral, including the cost of changing the bounds. |
| D4-007 | The derivative tends to opposite values on the two cosine sequences. Added a second proof that the derivative at the origin vanishes by squeezing between the base and its reciprocal. |
| D4-008 | The linear coefficient is $-(e+1)$ and the quadratic coefficient is $(e+1)^2-1/2$. Explained why the same nonzero coefficient determines both derivatives and why the residual estimate controls the local branch error. |
| D4-009 | The interior optimum has $t=4x^3$. Its value has derivative $x$ and continuous first derivative at zero and four. The second derivative has a divergent right limit at zero and unequal one-sided limits at four. Clarified the requested regularity and the convexity check. |
| D4-010 | The even and odd series give $2tV=C-S$. In Step 6 the zero second column of the proposed product would force $S=V=0$, impossible by $C^2+tS^2=1$. The new argument rules out every parameter. A summable derivative bound justifies the independent series calculation. |
| D4-011 | The symmetric increment counts both off-diagonal entries of $\mathbf A^{-1}-\mathbf A^{-2}$. Step 7 previously inferred a derivative in $b$ after setting $b=0$. Used evenness of the full differentiable function in $b$ to justify that zero derivative. |
| D4-012 | Checked the three angle adjustments $+\pi,0,-\pi$, both jumps of $-\pi$, and the derivative $2/(1+x^2)$. Clarified why the smooth lift cannot be an extension. |
| D4-013 | The response is $\mathrm i\tau\delta+O(\delta^2)$ at each zero. On open intervals the phase slope is $-\tau/2$. Distinguished an arbitrary phase assignment at zero from a continuous phase through the zero. |
| D4-014 | The two off-diagonal trace contributions cancel the diagonal contribution $2t$. Checked ordered products against two derivatives of the explicit inverse and recovered condition number growth $t^4$. Qualified the real log determinant by positivity and identified what becomes ill-conditioned. |
| D4-015 | The cubic is strictly increasing for $y>1$. Inverting $u\sqrt{3+u}$ gives the coefficient $-1/18$ of $x+2$. In Step 6 the derivative operators now act on $g(x)$ before evaluation at $x=-2+\delta$, making the two singular derivative limits unambiguous. |
| D4-016 | The derivative equals $\tanh(x/\epsilon)$ and the second derivative has integral two. Step 5 now states explicitly that the slopes at zero do converge to zero while the limit function has no slope there. The scale $x=c\epsilon$ displays the loss of uniformity. Checked the fixed-interval tail bound and the order of limits. |

## D3 · Fields and geometric constraints

| ID | Analytical check and editorial action |
|---|---|
| D3-001 | Factored the radicand as $h(2\omega_c+h)$. Added the interior slope and group-velocity equivalents, distinguishing the factor of two between the endpoint quotient and nearby slope. Updated the MIT lecture link. |
| D3-002 | The linear term cancels in $(1+\mathrm i kR)\exp(-\mathrm i kR)$. Added the directional leading gradient and bounded remainder, including $k=0$. |
| D3-003 | Differentiating the angle using $X/Y$ gives the same result as the $Y/X$ chart. Added the missing second chart at $X=0$, and matched the regularity conclusion to the differentiable inputs. |
| D3-004 | The normal has positive dot product with the position vector. At each equatorial point, two nearby heights approach the same point. Added this geometric obstruction since failure of a sufficient implicit-function hypothesis alone cannot disprove a graph. |
| D3-005 | The cross product has radial projection $-ac\cosh^2 u$ and positive length. Added the orientation calculation and justified differentiating through the angular seam by periodicity. |
| D3-006 | Component differentiation gives $2\mathbf Q\mathbf x$ for the quadratic form. Added an indefinite example with domain $x_1^2+x_2^2>x_3^2$ and a degree $-1$ scaling check. |
| D3-007 | The two modal factors are $1-t$ and $1+t$. Expanded the inconsistent case into simple and double poles for the solution and derivative. The compatible branch approaches components $1/2$ with derivatives $-1/4$. Showed why the singular equation admits infinitely many solutions there. |
| D3-008 | Solved for the coefficient of the rank-one correction using $\mathbf B(t)\mathbf v=(1+t\alpha)\mathbf u$. Distinguished the homogeneous null vector from the solution of the nonhomogeneous equation. Checked the zero-update case and the singular compatibility condition $c=0$. |
| D3-009 | Major symmetry combines the differentiated products. Four equal shear contributions give coefficient $14$ in the energy and lead to second derivative $12t^2+31$ on the example path. Made the shear factors explicit and qualified the nonzero component list at zero. |
| D3-010 | Differentiation in rotating coordinates yields $2(a-b)y_1y_2$. The diagonal matrix and rotation commute even for unequal entries at isolated angles with $\sin t=0$. Qualified Step 3 and explained why this does not justify commuting them along the path. |
| D3-011 | Differentiated the normalized vector and checked its two contractions. In Step 4 the expression includes all four terms of the second derivative, correcting the description as the last three. At zero the acceleration vector is $(-2,-2,-2)$. |
| D3-012 | The radial derivative at zero is $-k^2/2$ and the spatial one-sided derivatives disagree unless $k=0$. Step 4 now attributes the fourth derivative of magnitude one to the exponential in the argument $u=kr$. The cubic polynomial itself has zero fourth derivative. |
| D3-013 | Each distance Hessian has its displacement as null direction. Their sum is positive definite off the axis. Checked the open stationary segment, closed minimizing segment and both cusps. Clarified the geometric motivation. |
| D3-014 | The Hessian obeys $\mathbf H_R\mathbf x=-\nabla R$. Added the converse on the sphere in Step 5. The ambient gradient is tangent by scaling, so stationarity on the sphere forces it to vanish. Checked repeated eigenvalues, constant case and both signs of the tangent variation at a saddle. |
| D3-015 | The two inverse factors give $-\mathbf L\mathbf Q-\mathbf Q\mathbf L^{\mathsf T}$. Made the determinant expansion explicit with an $o(h)$ remainder appropriate to first differentiability. Verified the triangular example by differentiating its entries and contracting with a fixed vector. |
| D3-016 | Added the uniqueness argument on each eigenspace. Both derivative equations divide by $\sigma_i+\sigma_j$, and the second has right-hand side $-2\mathbf K^2$. Rechecked the positive domain $t>-3+\sqrt5$, both derivative matrices at zero and necessity as well as sufficiency of commutation for the proposed formula. |
| D3-017 | The scales are reciprocals of $1+3r^2$ and $1+r^2$. Restored explicit Leibniz operators for the inverse radius and expanded the radial and transverse checks giving $-3/32$ and $-1/8$ at output radius two. |

## Validation scope

The chapter parser matched all IDs, all three numbered hints and consecutive
solution steps. Every solution includes SETUP, CHOICE, CALCULUS, ALGEBRA, DOMAIN
and CHECK. The existing advanced and two differentiation scripts passed their
141, 245 and 756 comparisons respectively. The advanced script includes some
integration checks.

A separate one-off calculation with mpmath 1.3.0 at 60–65 decimal digits
made 113 comparisons across the 33 problems. These included one-sided
quotients with increments of magnitude $10^{-18}$, direct quadrature for
D4-006, entries of matrix functions for D4-010 and D3-016, and differentiation
of the implicit inverse radius in D3-017. These spot checks supplement the
arguments above and are outside the maintained test count.
