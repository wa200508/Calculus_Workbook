# D4 · Nonlinear scalar and parameter problems

## Problems

### D4-001 — A variable power near an excluded input

**Objects and dependencies.** $x$ is an independent real scalar, $x\ne0$. The real scalar function is

$$
f(x)=\bigl(\ln(1+x^2)\bigr)^{\arctan x}.
$$

The real power is defined through the logarithm of its positive base. Find the derivative for $x\ne0$. Does $f$ extend continuously to zero? If so, is the extension differentiable there?

### D4-002 — An angle defined by a hyperbolic function

**Objects and dependencies.** For a dimensionless real input $x$, the angle $\theta(x)=\arccos(\tanh x)$ lies in $(0,\pi)$. Find formulas for its first and second derivatives valid for all $x\in\mathbb R$.

### D4-003 — A logarithmic ratio of radicals

**Objects and dependencies.** $x\in\mathbb R$ is an independent real scalar and

$$
f(x)=\ln\left(\frac{\sqrt{1+x^2}+x}{\sqrt{1+x^2}-x}\right).
$$

Determine the real domain, the derivative, and an equivalent expression that avoids subtracting nearly equal positive quantities for large positive $x$.

### D4-004 — A coupled quadric and a constrained path

**Objects and dependencies.** In real coordinates $x,y,z$, consider the level surface

$$
F(x,y,z)=x^2+2xz+2z^2+y^2-1=0.
$$

The upper branch has height $z=g(x,y)$ with $x+2g(x,y)>0$. Determine the height, its open domain, and its two partial derivatives. For the path $x(t)=\cos t$, $y(t)=\sin t/\sqrt2$ with $t\in\mathbb R$, compute $\frac{d}{dt}(g(x(t),y(t)))$ in two ways, first from the partial derivatives and then by substituting the path into the height formula.

### D4-005 — A complex response with a delay parameter

**Objects and dependencies.** $\omega\in\mathbb R$ is an independent real angular frequency. Fixed real times $\tau>0$ and $T\ge0$ define the complex scalar response

$$
H(\omega;\tau,T)=\frac{1+\mathrm{i}\omega\tau}{1-\mathrm{i}\omega\tau}\exp(-\mathrm{i}\omega T),\qquad \mathrm{i}^2=-1.
$$

Find a continuous real phase $\phi(\omega;\tau,T)$ with $\phi(0;\tau,T)=0$. Compute its frequency derivative and the group delay $-\frac{\partial}{\partial\omega}(\phi(\omega;\tau,T))$ with $\tau$ and $T$ fixed. When is the group delay negative? What changes if the phase is restricted to $(-\pi,\pi]$?

### D4-006 — An integral with two moving endpoints

**Objects and dependencies.** $t\in\mathbb R$ is an independent dimensionless real scalar. The real integration variable is $s$, and the real scalar function is

$$
F(t)=\int_{t^2}^{\exp t}\frac{\exp(-ts^2)}{1+s^2}\,ds.
$$

Find the derivative for all real $t$ and evaluate it at zero. Use the usual signed integral even when the lower limit exceeds the upper limit. You may leave an integral in the general formula.

### D4-007 — A finite value with an oscillating slope

**Objects and dependencies.** $x\ne0$ is an independent dimensionless real scalar. The dependent positive real scalar is

$$
f(x)=(1+x^2)^{\sin(1/x)},
$$

where the real power uses the logarithm of its positive base. Determine the continuous extension at zero, its derivative at zero, and whether the derivative of that extension is continuous there. Obtain an explicit derivative for $x\ne0$ and justify any limiting conclusions independently of differentiating an error term.

### D4-008 — A coupled exponential constraint

**Objects and dependencies.** $x$ is an independent dimensionless real scalar. Near $(x,y)=(0,1)$, the dependent dimensionless real scalar $y=g(x)$ satisfies

$$
x\exp(g(x))+g(x)\exp(x)=1,\qquad g(0)=1.
$$

Establish a unique smooth branch on some open interval containing zero. Determine its first two derivatives at zero and a quadratic approximation with a justified remainder as $x\to0$. Check the approximation in the original constraint; no global branch formula is required.

### D4-009 — A response selected by a bounded maximum

**Objects and dependencies.** $t\in\mathbb R$ is an independent dimensionless real scalar. The dimensionless real coordinate $x$ is restricted to $[0,1]$. Define the real scalar response

$$
M(t)=\max_{0\le x\le1}\bigl(tx-x^4\bigr).
$$

Find the maximizing coordinate and $M(t)$ for every real $t$. Compute the first two derivatives of $M$ wherever they exist. How many continuous derivatives does $M$ have at each transition in the formula for the maximizing coordinate?

### D4-010 — A matrix exponential across a change of regime

**Objects and dependencies.** $t\in\mathbb R$ is an independent dimensionless real scalar. The dependent real $2\times2$ matrix and its real matrix exponential are

$$
\mathbf A(t)=\begin{bmatrix}0&1\\-t&0\end{bmatrix},\qquad
\mathbf E(t)=\exp(\mathbf A(t))
=\sum_{n=0}^{\infty}\frac{\mathbf A(t)^n}{n!}.
$$

Determine $\mathbf E(t)$ and $\frac{d}{dt}(\mathbf E(t))$ for positive, negative, and zero $t$. Show how the formulas fit together at zero. Decide whether the product $\exp(\mathbf A(t))\frac{d}{dt}(\mathbf A(t))$ gives the derivative.

### D4-011 — A scalar response on symmetric positive matrices

**Objects and dependencies.** $a,b,c$ are independent dimensionless real parameters restricted so that the real symmetric matrix

$$
\mathbf A(a,b,c)=\begin{bmatrix}a&b\\b&c\end{bmatrix}
$$

is positive definite. Define the dependent real scalar

$$
f(a,b,c)=\ln(\det(\mathbf A(a,b,c)))
+\operatorname{tr}(\mathbf A(a,b,c)^{-1}),
$$

where the trace is the sum of the diagonal entries. State its open parameter domain and compute its three partial derivatives. Compare them with the entry derivatives obtained by allowing all four entries of a general real $2\times2$ matrix to vary independently near $\mathbf A(a,b,c)$. Explain the off-diagonal contribution when symmetry is imposed.

### D4-012 — A folded angle and its continuous lift

**Objects and dependencies.** $x\in\mathbb R\setminus\{-1,1\}$ is an independent dimensionless real scalar. The dependent real angle is

$$
f(x)=\arctan\left(\frac{2x}{1-x^2}\right),
$$

where the principal real arctangent takes values in $(-\pi/2,\pi/2)$. Determine the derivative and the exact relation between $f(x)$ and $2\arctan x$ on every connected component of its domain. Determine all one-sided limits at the excluded inputs. Construct a continuous real angle $\Theta(x)$ on the entire real line, with $\Theta(0)=0$, that differs from $f(x)$ by an integer multiple of $\pi$ wherever $f$ is defined, and find its derivative. Distinguish this lift from a continuous extension of $f$ itself.

### D4-013 — A phase zero in a complex response

**Objects and dependencies.** $\omega\in\mathbb R$ is an independent real angular frequency, and $\tau>0$ is a fixed real time. The dependent dimensionless complex scalar response is

$$
H(\omega;\tau)=1-\exp(-\mathrm i\omega\tau),\qquad \mathrm i^2=-1.
$$

Determine every real-frequency zero and the magnitude away from and near each zero. On every connected interval between zeros, find a continuous real phase $\phi(\omega;\tau)$ satisfying $H=|H|\exp(\mathrm i\phi)$ and its frequency derivative. Decide whether any choice of phase can be continuously extended through a zero while representing the response on both sides. Check the derivative using the complex logarithmic derivative with $\tau$ held fixed.

### D4-014 — Constant determinant along a changing matrix response

**Objects and dependencies.** $t\in\mathbb R$ is an independent dimensionless real scalar. Define the dependent real $2\times2$ matrix, real scalar, and inverse matrix

$$
\mathbf A(t)=\begin{bmatrix}1+t^2&t\\t&1\end{bmatrix},\qquad
h(t)=\ln(\det(\mathbf A(t))),\qquad
\mathbf R(t)=\mathbf A(t)^{-1}.
$$

Establish their domains and determine $\frac{d}{dt}(h(t))$ both directly and by a trace identity, explicitly accounting for the shared off-diagonal parameter. Derive ordered matrix formulas for the first two derivatives of $\mathbf R(t)$ and evaluate their entries. Determine the two eigenvalues of $\mathbf A(t)$ and its Euclidean operator-norm condition number $\kappa_2(\mathbf A(t))=\|\mathbf A(t)\|_2\|\mathbf A(t)^{-1}\|_2$, including their leading behavior as $|t|\to\infty$. Explain how a constant determinant coexists with the changing response $\mathbf j(t)=\mathbf R(t)\mathbf b$ for fixed real column $\mathbf b=[0,1]^{\mathsf T}$.

### D4-015 — A cubic constraint at the edge of a branch

**Objects and dependencies.** $x$ is an independent dimensionless real scalar. A dependent dimensionless real scalar $y=g(x)$ is required to satisfy

$$
g(x)^3-3g(x)=x,\qquad g(x)>1.
$$

Find the full set of real inputs for which there is exactly one such $y$. Prove uniqueness throughout this set and express the first two derivatives in terms of $g(x)$. At the finite endpoint, find the continuous extension and expand $g$ through the term linear in the distance to the endpoint. Justify the remainder and determine the leading behavior of both derivatives there.

### D4-016 — A smooth approximation to an absolute value

**Objects and dependencies.** $x\in\mathbb R$ is an independent dimensionless real scalar. With a fixed real parameter $\epsilon>0$, define the real function

$$
f_\epsilon(x)=\epsilon\ln\bigl(2\cosh(x/\epsilon)\bigr).
$$

Determine its first two $x$ derivatives and a uniform error bound for approximating $|x|$ on the entire real line. As $\epsilon\downarrow0$, analyze convergence of its first derivative near zero and away from zero. For the second derivative, compute the total integral over $\mathbb R$, the integral over $[-c\epsilon,c\epsilon]$ for fixed real $c>0$, and an explicit tail bound outside a fixed interval $[-\delta,\delta]$, $\delta>0$. Use those results to justify its integral limit against any bounded continuous real function $\psi(x)$ as $\epsilon\downarrow0$.

## Hint ladders

### D4-001

1. The base and exponent both depend on the independent variable.
2. A logarithm of the function converts its exponent into a multiplicative factor.
3. Near zero, the logarithm of the base behaves as $2\ln|x|$, while $\arctan x$ behaves as $x$.

### D4-002

1. The defining relation $\cos(\theta(x))=\tanh x$ can be differentiated implicitly.
2. The selected angle range determines the sign of its sine.
3. The identity $1-\tanh^2x=1/\cosh^2x$ resolves the square root.

### D4-003

1. The two radical expressions have a useful product.
2. The product is one, and each factor is positive.
3. The logarithmic ratio reduces to twice a logarithm, with an inverse hyperbolic interpretation.

### D4-004

1. The quadratic equation in the height has discriminant proportional to $2-x^2-2y^2$.
2. The height branch specifies the sign of the square root.
3. Along the prescribed path the radicand is identically one.

### D4-005

1. The rational factor has unit magnitude and conjugate numerator and denominator.
2. Both real parts are positive. Subtract the denominator's argument from the numerator's, then include the phase of the exponential.
3. Compare the frequency derivative of the rational factor's phase with $T$. Its maximum occurs at $\omega=0$.

### D4-006

1. The parameter enters the upper endpoint, lower endpoint, and integrand.
2. The derivative therefore has two boundary terms and an integral term.
3. At zero the remaining rational integral can be decomposed as $s^2/(1+s^2)=1-1/(1+s^2)$.

### D4-007

1. The logarithm of the function is a bounded oscillatory factor times $\ln(1+x^2)$.
2. Estimate the function's difference quotient at zero before examining derivatives at nonzero inputs.
3. In the nonzero derivative, $\ln(1+x^2)/x^2$ tends to one; choose sequences on which $\cos(1/x)$ equals one and minus one.

### D4-008

1. Evaluate the partial derivative of the defining level function with respect to its second input at $(0,1)$.
2. Differentiate the full composition twice, retaining both mixed contributions on the second differentiation.
3. Substitute $1+\alpha x+\beta x^2$ into the original constraint and match the coefficients of $x$ and $x^2$.

### D4-009

1. The derivative of the objective with respect to the bounded coordinate is $t-4x^3$.
2. The critical coordinate lies inside $[0,1]$ only for a bounded range of the parameter; otherwise an endpoint maximizes.
3. The first parameter derivative of the interior value simplifies because its coordinate satisfies the critical-point equation; examine one-sided derivatives at both transitions.

### D4-010

1. Compute $\mathbf A(t)^2$ and separate the even and odd powers in the exponential series.
2. The two scalar coefficient series remain defined at zero even when their trigonometric or hyperbolic forms appear to divide by zero.
3. Differentiate both scalar coefficients and the matrix factor; compare the actual derivative at zero with the proposed product there.

### D4-011

1. Write the determinant as $\Delta=ac-b^2$ and the trace of the inverse as $(a+c)/\Delta$.
2. For a general matrix increment $\mathbf H$, differentiate the inverse identity before taking its trace.
3. A change of $b$ changes both off-diagonal entries: its parameter derivative is the sum of two entry derivatives.

### D4-012

1. The double-angle identity determines the tangent of $2\arctan x$, but the principal arctangent selects only one interval of angles.
2. Locate $2\arctan x$ relative to $-\pi/2$ and $\pi/2$ on each of the three input intervals.
3. Derivative formulas ignore added constant multiples of $\pi$; one-sided function limits determine which multiples a continuous lift requires.

### D4-013

1. Factor the response around half its frequency-dependent angle.
2. Between consecutive zeros, the sign of $\sin(\omega\tau/2)$ is constant and supplies a constant phase contribution.
3. At a zero the leading response is $\mathrm i\tau$ times the signed frequency displacement; compare its normalized one-sided limits.

### D4-014

1. The matrix is a product of a real shear and its transpose. Its determinant and inverse can also be computed directly.
2. Differentiate $\mathbf A(t)\mathbf R(t)=\mathbf I$ twice, retaining multiplication order. Both off-diagonal entries vary in the trace calculation.
3. The positive eigenvalues have product one and sum $t^2+2$; find the smaller one by taking the reciprocal of the larger one.

### D4-015

1. Examine the range and monotonicity of $y^3-3y$ on the required interval $y>1$ before using implicit differentiation.
2. At the finite endpoint write $y=1+u$; the input displacement becomes $u^2(3+u)$.
3. The map $u\mapsto u\sqrt{3+u}$ has a nonzero derivative at zero. Its smooth local inverse supplies an expansion in the square root of the input displacement.

### D4-016

1. Rewrite $2\cosh(x/\epsilon)$ using the exponential of $|x|/\epsilon$ before comparing values.
2. The first derivative is a hyperbolic tangent. The second derivative has a simple primitive, even when its peak becomes unbounded.
3. Split a test-function integral into $|x|\le\delta$ and its complement. Continuity controls the first part and the explicit tail controls the second.

## Complete solutions

### D4-001

**Step 1 — SETUP.** The real base $a(x)=\ln(1+x^2)$ is positive for $x\ne0$. The real exponent is $b(x)=\arctan x$, and the output $f(x)>0$ is differentiable on each component of the punctured real line.

**Step 2 — CHOICE.** Taking the logarithm gives $\ln(f(x))=b(x)\ln(a(x))$. The product rule now accounts for the changing exponent and the changing base separately.

**Step 3 — CALCULUS.** The two inner derivatives are

$$
\frac{d}{dx}(a(x))=\frac{2x}{1+x^2},
\qquad
\frac{d}{dx}(b(x))=\frac{1}{1+x^2}.
$$

Differentiation of $\ln(f(x))=b(x)\ln(a(x))$ gives

$$
\frac{1}{f(x)}\frac{d}{dx}(f(x))
=\frac{d}{dx}(b(x))\ln(a(x))
+\frac{b(x)}{a(x)}\frac{d}{dx}(a(x)).
$$

**Step 4 — ALGEBRA.** Multiplication by $f(x)$ and substitution of the two derivatives yield

$$
\frac{d}{dx}\left(f(x)\right)
=f(x)\left(\frac{\ln(\ln(1+x^2))}{1+x^2}
+\frac{2x\arctan x}{(1+x^2)\ln(1+x^2)}\right),\qquad x\ne0.
$$

**Step 5 — TRICK: local expansion.** The real Taylor expansions in [T-002](TRICKS_APPENDIX.md#t-002-taylor-expansions) give $\ln(1+x^2)=x^2(1+O(x^2))$ and $\arctan x=x+O(x^3)$ as $x\to0$. Since $\ln(1+O(x^2))=O(x^2)$, this gives

$$
\begin{aligned}
\ln(a(x))&=2\ln|x|+O(x^2),\\
\ln(f(x))&=(x+O(x^3))(2\ln|x|+O(x^2))\\
&=2x\ln|x|+O\bigl(|x|^3\bigl|\ln|x|\bigr|\bigr)+O(x^3)\longrightarrow0.
\end{aligned}
$$

**Step 6 — DOMAIN.** The unique continuous extension has value $\widetilde f(0)=1$. Since $\exp(s)-1=s+O(s^2)$ near $s=0$, its difference quotient satisfies

$$
\frac{\widetilde f(x)-\widetilde f(0)}{x}
=2\ln|x|+o(1)\longrightarrow-\infty.
$$

The error from the exponential, divided by $x$, is $O(|x|\ln^2|x|)\to0$. Thus the extension has no finite derivative at zero.

**Step 7 — CHECK.** In Step 4 the second term inside the parentheses tends to two, while the first tends to $-\infty$. Since $f(x)\to1$, the derivative tends to $-\infty$ on both sides of zero. By the mean value theorem the difference quotient in Step 6 equals that derivative at a point strictly between zero and $x$. This independently confirms its divergence.

### D4-002

**Step 1 — SETUP.** At every finite real input, $-1<\tanh x<1$, and $0<\theta(x)<\pi$. The inverse cosine branch and its derivatives are therefore defined.

**Step 2 — CHOICE.** Implicit differentiation of the defining cosine relation avoids a nested inverse-function quotient and makes the sign choice visible.

**Step 3 — CALCULUS.** Differentiation with respect to $x$ gives

$$
-\sin(\theta(x))\frac{d}{dx}\left(\theta(x)\right)=\frac{1}{\cosh^2x}.
$$

**Step 4 — TRICK: hyperbolic identities.** The identity in [T-007](TRICKS_APPENDIX.md#t-007-hyperbolic-identities-and-real-branches) and the positive sign of the sine on this branch give

$$
\sin(\theta(x))=\sqrt{1-\tanh^2x}=\frac{1}{\cosh x}.
$$

**Step 5 — ALGEBRA.** Division by the strictly positive sine gives

$$
\frac{d}{dx}\left(\theta(x)\right)=-\frac{1}{\cosh x}.
$$

**Step 6 — CALCULUS.** Differentiation of the complete first derivative yields

$$
\frac{d}{dx}\left(\frac{d}{dx}\left(\theta(x)\right)\right)
=\frac{\sinh x}{\cosh^2x}.
$$

**Step 7 — CHECK AND DOMAIN.** $\cosh x\ge1$ excludes finite denominator zeros. At $x=0$, the angle is $\pi/2$, its first derivative is $-1$, and its second derivative is zero. The angle decreases from a limit of $\pi$ to a limit of zero as $x$ increases; those limiting angles are not attained at finite inputs.

**Discussion.** The sign in Step 4 matters. A negative square root would make $\theta$ increase, although $\tanh x$ increases and $\arccos$ decreases on its domain.

### D4-003

**Step 1 — SETUP AND DOMAIN.** The independent variable is real, and the square root is nonnegative. For every finite $x$, $\sqrt{1+x^2}>|x|$, so the numerator and denominator inside the logarithm are positive and the domain is all of $\mathbb R$.

**Step 2 — CHOICE.** The conjugate product can remove the denominator before the logarithm is differentiated. This avoids a long quotient-rule calculation and preserves positivity.

**Step 3 — ALGEBRA.** The exact identity

$$
(\sqrt{1+x^2}+x)(\sqrt{1+x^2}-x)=1+x^2-x^2=1
$$

implies that the ratio is $(\sqrt{1+x^2}+x)^2$. Thus

$$
f(x)=2\ln(\sqrt{1+x^2}+x).
$$

**Step 4 — CALCULUS.** Logarithmic and chain differentiation give

$$
\frac{d}{dx}\left(f(x)\right)
=2\frac{x/\sqrt{1+x^2}+1}{\sqrt{1+x^2}+x}.
$$

**Step 5 — ALGEBRA.** The numerator is $(x+\sqrt{1+x^2})/\sqrt{1+x^2}$, so cancellation on the positive domain gives $\frac{d}{dx}(f(x))=2/\sqrt{1+x^2}$.

**Step 6 — TRICK AND CHECK.** The real inverse identity in [T-007](TRICKS_APPENDIX.md#t-007-hyperbolic-identities-and-real-branches) gives $f(x)=2\operatorname{arsinh}x$. For large positive $x$ this representation avoids the small difference in the original denominator. For negative $x$, oddness gives $f(x)=-2\ln(\sqrt{1+x^2}-x)$, avoiding cancellation in the other factor. The reciprocal factors also show $f(-x)=-f(x)$ directly.

**Discussion.** Algebraic equivalence can improve both differentiation and numerical evaluation. The stable representation depends on the sign of the input.

### D4-004

**Step 1 — SETUP.** Independent real $x,y$ determine a dependent real height. The path parameter $t$ is an independent real angle. The condition $x+2g(x,y)>0$ selects one height branch.

**Step 2 — CHOICE.** Solving for the height first identifies where the graph exists. Implicit differentiation then gives the partial derivatives needed for the path, along which both coordinates vary.

**Step 3 — ALGEBRA.** Multiplying the level equation by two and completing the square gives $(x+2z)^2=2-x^2-2y^2$. The branch condition selects the positive root, so

$$
g(x,y)=\frac{-x+\sqrt{D(x,y)}}2,\qquad D(x,y)=2-x^2-2y^2>0.
$$

On this branch $2x+4g(x,y)=2\sqrt{D(x,y)}$.

**Step 4 — CALCULUS.** The partial derivatives of $F$ in $x,y,z$ are $2x+2z$, $2y$, and $2x+4z$, respectively. Differentiating $F(x,y,g(x,y))=0$ with the other independent coordinate fixed gives

$$
\begin{aligned}
\frac{\partial}{\partial x}(g(x,y))&=-\frac{2x+2g(x,y)}{2x+4g(x,y)}
=-\frac12-\frac{x}{2\sqrt{D(x,y)}},\\
\frac{\partial}{\partial y}(g(x,y))&=-\frac{2y}{2x+4g(x,y)}
=-\frac{y}{\sqrt{D(x,y)}}.
\end{aligned}
$$

**Step 5 — DOMAIN.** On the path, $D(x(t),y(t))=2-\cos^2t-\sin^2t=1$. Every finite real $t$ remains strictly inside the graph domain. At $D=0$ the two height branches meet and the height partials are not supplied by these formulas; the full quadric surface remains regular because its gradient vanishes only at the origin, which is not on $F=0$.

**Step 6 — CALCULUS.** The path derivatives are $-\sin t$ and $\cos t/\sqrt2$, so

$$
\begin{aligned}
\frac{d}{dt}\left(g(x(t),y(t))\right)
&=\left(-\frac12-\frac{\cos t}{2}\right)(-\sin t)
-\frac{\sin t}{\sqrt2}\frac{\cos t}{\sqrt2}\\
&=\frac{\sin t}{2}+\frac{\cos t\sin t}{2}-\frac{\sin t\cos t}{2}
=\frac{\sin t}{2}.
\end{aligned}
$$

**Step 7 — CHECK.** Direct substitution gives $g(x(t),y(t))=(1-\cos t)/2$, whose derivative agrees. The two terms involving $\sin t\cos t$ cancel because $D$ is constant on this path. Holding either coordinate fixed would lose that cancellation.

### D4-005

**Step 1 — SETUP.** The parameters $\tau,T$ are fixed, and the response is nonzero for every real $\omega$. Its magnitude is one because $|1+\mathrm{i}\omega\tau|=|1-\mathrm{i}\omega\tau|$.

**Step 2 — CHOICE.** The numerator and denominator of the rational factor have real part one, so their continuous arguments are $\arctan(\omega\tau)$ and $-\arctan(\omega\tau)$. Their difference combines with the phase $-\omega T$ of the exponential.

**Step 3 — CALCULUS.** The required real phase and its derivative are

$$
\phi(\omega;\tau,T)=2\arctan(\omega\tau)-\omega T,\qquad
\frac{\partial}{\partial\omega}\left(\phi(\omega;\tau,T)\right)
=\frac{2\tau}{1+\omega^2\tau^2}-T.
$$

**Step 4 — ALGEBRA.** The group delay is $T-2\tau/(1+\omega^2\tau^2)$. For $T=0$ it is negative for every finite frequency. For $0<T<2\tau$ it is negative precisely when

$$
|\omega|<\frac{\sqrt{2\tau/T-1}}{\tau}.
$$

For $T\ge2\tau$ it is nonnegative everywhere, with equality at zero when $T=2\tau$.

**Step 5 — DOMAIN.** Between jumps, the principal phase differs from $\phi$ by a constant multiple of $2\pi$ and has the same derivative. For $T=0$, the phase stays in $(-\pi,\pi)$. For $T>0$ and $\omega>0$, the continuous phase $\phi$ stays below $\pi$ and tends to $-\infty$ as $\omega\to\infty$. Since $\phi(0;\tau,T)=0$ and its derivative decreases strictly to $-T$, the graph of $\phi$ crosses each negative odd multiple of $\pi$ exactly once. Oddness gives the corresponding crossings for $\omega<0$. At each crossing the principal phase jumps by $2\pi$ in magnitude and has no derivative.

**Step 6 — CHECK.** The quotient rule, followed by division by the nonzero response, gives

$$
\frac{1}{H(\omega;\tau,T)}
\frac{\partial}{\partial\omega}\left(H(\omega;\tau,T)\right)
=\mathrm{i}\left(\frac{2\tau}{1+\omega^2\tau^2}-T\right).
$$

This logarithmic derivative is purely imaginary, consistent with the constant magnitude. The group delay has units of time.

**Discussion.** A principal-phase jump can produce a large spurious delay in a finite-difference calculation. The continuous phase avoids that artifact. Unit magnitude alone establishes neither causality nor passivity.

### D4-006

**Step 1 — SETUP.** Both endpoints are finite nonnegative real scalars for finite $t$. The kernel $q(s,t)=\exp(-ts^2)/(1+s^2)$ is real and smooth for all real $s,t$.

**Step 2 — CHOICE.** A primitive of the parameter-dependent kernel is unnecessary. The variable-limit rule accounts separately for its parameter dependence and both endpoint velocities.

**Step 3 — CALCULUS.** With $s$ fixed, $\frac{\partial}{\partial t}(q(s,t))=-s^2\exp(-ts^2)/(1+s^2)$. The endpoint derivatives are $2t$ and $\exp t$. Consequently,

$$
\begin{aligned}
\frac{d}{dt}\left(F(t)\right)
={}&\frac{\exp t\,\exp(-t\exp(2t))}{1+\exp(2t)}
-\frac{2t\exp(-t^5)}{1+t^4}\\
&-\int_{t^2}^{\exp t}\frac{s^2\exp(-ts^2)}{1+s^2}\,ds.
\end{aligned}
$$

**Step 4 — DOMAIN.** For $t$ in a sufficiently small closed interval around any finite value, every integration interval lies inside one bounded interval of $s$. The resulting rectangle in $(s,t)$ is compact. The kernel and its parameter derivative are continuous there and hence bounded. The local differentiation theorem therefore applies for every real $t$, including values at which the endpoints coincide or reverse order.

**Step 5 — ALGEBRA.** At $t=0$ the boundary terms reduce to $1/2$ and zero. The remaining integral is

$$
\int_0^1\frac{s^2}{1+s^2}\,ds
=\int_0^1\left(1-\frac{1}{1+s^2}\right)\,ds=1-\frac\pi4.
$$

**Step 6 — RESULT AND CHECK.** Combining the boundary and interior terms gives

$$
\left.\frac{d}{dt}\left(F(t)\right)\right|_{t=0}
=\frac12-\left(1-\frac\pi4\right)=\frac\pi4-\frac12.
$$

For a direct check, the expansion $\exp(-ts^2)=1-ts^2+O(t^2)$ is uniform for $0\le s\le2$ as $t\to0$ because the second $t$ derivative is bounded on a compact rectangle. The lower endpoint moves by $t^2$, and the upper endpoint by $t+O(t^2)$. Integrating the expansion gives

$$
\begin{aligned}
F(t)&=\arctan(\exp t)-\arctan(t^2)
-t\int_0^1\frac{s^2}{1+s^2}\,ds+O(t^2)\\
&=\frac\pi4+\frac t2-t\left(1-\frac\pi4\right)+O(t^2).
\end{aligned}
$$

Replacing the moving limits by zero and one in the term multiplied by $t$ costs only $O(t^2)$ because its integrand is bounded. The linear coefficient agrees with the derivative.

### D4-007

**Step 1 — SETUP.** The base $1+x^2$ is positive on the entire real line. For $x\ne0$, the exponent is real and the function is smooth on each component of the punctured line. At zero, the exponent is undefined, so the value and the derivative each require a limit.

**Step 2 — CHOICE.** In $\ln(f(x))$, the oscillating factor $\sin(1/x)$ multiplies a logarithm that tends to zero. Bounding this product controls both the value and the difference quotient.

**Step 3 — ALGEBRA.** Define the real scalar $L(x)=\sin(1/x)\ln(1+x^2)$. The inequality $0\le\ln(1+x^2)\le x^2$ gives $|L(x)|\le x^2$. Since $f(x)=\exp(L(x))$ and $|\exp(u)-1|\le\exp(|u|)|u|$ for real $u$,

$$
|f(x)-1|\le\exp(x^2)x^2.
$$

Thus $f(x)\to1$ and the unique continuous extension $\widetilde f$ has $\widetilde f(0)=1$. Its difference quotient obeys

$$
\left|\frac{\widetilde f(x)-\widetilde f(0)}{x}\right|
\le\exp(x^2)|x|\longrightarrow0.
$$

**Step 4 — CALCULUS.** The extension is differentiable at zero with derivative zero. At a nonzero input, product and chain differentiation instead give

$$
\frac{d}{dx}\left(L(x)\right)
=-\frac{\cos(1/x)}{x^2}\ln(1+x^2)
+\sin(1/x)\frac{2x}{1+x^2},
$$

and therefore

$$
\frac{d}{dx}\left(f(x)\right)
=f(x)\left(
\frac{2x\sin(1/x)}{1+x^2}
-\frac{\ln(1+x^2)}{x^2}\cos(1/x)\right),\qquad x\ne0.
$$

**Step 5 — DOMAIN.** The coefficient $\ln(1+x^2)/x^2$ tends to one, while $f(x)\to1$ and the other bracketed term tends to zero. For positive integers $n$, define $x_n=1/(2\pi n)$ and $y_n=1/((2n+1)\pi)$. Both tend to zero; their sine factors vanish and their cosine factors equal one and minus one respectively. The displayed derivative consequently tends to $-1$ along $x_n$ and to $1$ along $y_n$. The derivative of the extension is not continuous at zero.

**Step 6 — CHECK.** Since the base is at least one and the exponent lies in $[-1,1]$, we also have

$$
\frac1{1+x^2}\le f(x)\le1+x^2,\qquad x\ne0.
$$

Thus $|f(x)-1|\le x^2$, independently confirming the zero derivative at the origin. Differentiating this value estimate would miss the oscillation found in Step 5.

### D4-008

**Step 1 — SETUP.** Let $F(x,y)=x\exp(y)+y\exp(x)-1$ on $\mathbb R^2$. This real scalar function is smooth, $F(0,1)=0$, and

$$
\frac{\partial}{\partial y}\left(F(x,y)\right)=x\exp(y)+\exp(x),
\qquad
\left.\frac{\partial}{\partial y}\left(F(x,y)\right)\right|_{x=0,y=1}=1.
$$

The implicit function theorem therefore supplies a unique smooth branch $y=g(x)$ near $(0,1)$, with $g(0)=1$.

**Step 2 — CHOICE.** In the derivative of $F(x,g(x))=0$, the coefficient of $\frac{d}{dx}(g(x))$ is the partial derivative of $F$ in $y$. It remains nonzero near $(0,1)$ by continuity. A second differentiation gives the same coefficient for $\frac{d^2}{dx^2}(g(x))$, so both equations can be solved in turn.

**Step 3 — CALCULUS.** With the other coordinate held fixed in each partial derivative,

$$
\begin{aligned}
\frac{\partial}{\partial x}\left(F(x,y)\right)&=\exp(y)+y\exp(x),\\
\frac{\partial^2}{\partial x^2}\left(F(x,y)\right)&=y\exp(x),\\
\frac{\partial}{\partial y}\left(\frac{\partial}{\partial x}\left(F(x,y)\right)\right)
&=\exp(y)+\exp(x),\\
\frac{\partial^2}{\partial y^2}\left(F(x,y)\right)&=x\exp(y).
\end{aligned}
$$

The first composition derivative is

$$
0=\exp(g(x))+g(x)\exp(x)
+\bigl(x\exp(g(x))+\exp(x)\bigr)\frac{d}{dx}\left(g(x)\right).
$$

Evaluation at zero gives

$$
0=e+1+\left.\frac{d}{dx}\left(g(x)\right)\right|_{x=0},
\qquad
\left.\frac{d}{dx}\left(g(x)\right)\right|_{x=0}=-(e+1).
$$

**Step 4 — CALCULUS AND ALGEBRA.** A second differentiation of the composition includes two equal mixed terms. Writing them together gives

$$
\begin{aligned}
0={}&g(x)\exp(x)
+2\bigl(\exp(g(x))+\exp(x)\bigr)\frac{d}{dx}\left(g(x)\right)\\
&+x\exp(g(x))\left(\frac{d}{dx}\left(g(x)\right)\right)^2
+\bigl(x\exp(g(x))+\exp(x)\bigr)\frac{d^2}{dx^2}\left(g(x)\right).
\end{aligned}
$$

At zero the coefficient of the squared slope vanishes and the coefficient of the second derivative is one. Hence

$$
\begin{aligned}
0&=1-2(e+1)^2+\left.\frac{d^2}{dx^2}\left(g(x)\right)\right|_{x=0},\\
\left.\frac{d^2}{dx^2}\left(g(x)\right)\right|_{x=0}&=2(e+1)^2-1.
\end{aligned}
$$

**Step 5 — DOMAIN AND APPROXIMATION.** The smooth local branch has a bounded third derivative on a sufficiently small closed interval containing zero. Taylor's theorem on that interval gives

$$
g(x)=1-(e+1)x+\left((e+1)^2-\frac12\right)x^2+O(x^3),\qquad x\to0.
$$

Both the uniqueness argument and the remainder estimate apply locally near $(0,1)$.

**Step 6 — CHECK.** Let $p(x)=1+\alpha x+\beta x^2$, where $\alpha=-(e+1)$ and $\beta=(e+1)^2-1/2$. Expanding the original constraint directly gives

$$
\begin{aligned}
x\exp(p(x))&=ex+e\alpha x^2+O(x^3),\\
p(x)\exp(x)&=1+(\alpha+1)x+(\beta+\alpha+1/2)x^2+O(x^3).
\end{aligned}
$$

The coefficient of $x$ in their sum is $e+\alpha+1=0$, and the coefficient of $x^2$ is $(e+1)\alpha+\beta+1/2=0$. Thus $F(x,p(x))=O(x^3)$. Both $p(x)$ and $g(x)$ tend to one, so continuity keeps the partial derivative in $y$ above $1/2$ between these two values for sufficiently small $|x|$. The mean value theorem then also gives $|p(x)-g(x)|\le2|F(x,p(x))|=O(|x|^3)$, independently checking the approximation and its remainder order.

### D4-009

**Step 1 — SETUP.** For each fixed real $t$, the objective $q(x;t)=tx-x^4$ is continuous on the compact interval $[0,1]$, so a maximum exists. The optimizing coordinate may move or remain at a boundary as $t$ changes.

**Step 2 — CHOICE.** The slope in $x$ determines where the objective increases and decreases. Here the slope decreases strictly as $x$ increases, so an interior zero of the slope gives the unique maximum. If the slope keeps one sign, the maximum occurs at an endpoint.

**Step 3 — CALCULUS.** Holding $t$ fixed,

$$
\frac{\partial}{\partial x}\left(q(x;t)\right)=t-4x^3.
$$

For $t\le0$ this is nonpositive on $[0,1]$ and the unique maximum is at zero. For $t\ge4$ it is nonnegative there and the unique maximum is at one. When $0<t<4$, the derivative changes sign from positive to negative at $r(t)=(t/4)^{1/3}$, which lies strictly inside the interval. Consequently the maximizing coordinate is

$$
x_*(t)=
\begin{cases}
0,&t\le0,\\
(t/4)^{1/3},&0<t<4,\\
1,&t\ge4.
\end{cases}
$$

**Step 4 — ALGEBRA.** In the interior regime, $t=4r(t)^3$, so $tr(t)-r(t)^4=3r(t)^4$. Including both constrained regimes gives

$$
M(t)=
\begin{cases}
0,&t\le0,\\
3(t/4)^{4/3},&0<t<4,\\
t-1,&t\ge4.
\end{cases}
$$

The middle formula approaches zero as $t\downarrow0$ and three as $t\uparrow4$, in agreement with the endpoint formulas.

**Step 5 — CALCULUS.** Direct differentiation on the open regimes gives

$$
\frac{d}{dt}\left(M(t)\right)=
\begin{cases}
0,&t<0,\\
(t/4)^{1/3},&0<t<4,\\
1,&t>4.
\end{cases}
$$

At zero, the right difference quotient is $3h^{1/3}/4^{4/3}$ for $h>0$ and tends to zero, matching the left slope. At four, both one-sided slopes are one. Thus the first derivative exists everywhere, with values zero and one at the respective transitions, and is continuous.

On the open regimes the second derivative is

$$
\frac{d^2}{dt^2}\left(M(t)\right)=
\begin{cases}
0,&t<0,\\
\dfrac1{12}(t/4)^{-2/3},&0<t<4,\\
0,&t>4.
\end{cases}
$$

**Step 6 — DOMAIN.** At zero the right difference quotient of the first derivative equals $h^{-2/3}/4^{1/3}$ and diverges, while the left quotient is zero. At four the one-sided derivatives of the first derivative are $1/12$ and zero. Therefore $M$ is continuously differentiable on $\mathbb R$ but has no second derivative at either transition. It is smooth within each of the three open regimes.

**Step 7 — CHECK.** Within the interior regime, differentiating the unsimplified maximizing value gives

$$
\frac{d}{dt}\left(tr(t)-r(t)^4\right)
=r(t)+\bigl(t-4r(t)^3\bigr)\frac{d}{dt}\left(r(t)\right)=r(t).
$$

The term involving the motion of the maximizer vanishes by stationarity. Direct differentiation of the boundary values and the transition slopes from Step 5 now give $\frac{d}{dt}(M(t))=x_*(t)$ for every $t$. This slope is nondecreasing, as expected because a maximum of affine functions of $t$ is convex.

### D4-010

**Step 1 — SETUP.** Matrix multiplication gives $\mathbf A(t)^2=-t\mathbf I$, where $\mathbf I$ is the real $2\times2$ identity. Thus $\mathbf A(t)^{2n}=(-t)^n\mathbf I$ and $\mathbf A(t)^{2n+1}=(-t)^n\mathbf A(t)$ for every nonnegative integer $n$.

**Step 2 — CHOICE.** Separating even and odd powers avoids choosing eigenvectors that change character at zero. The resulting two scalar series converge for every real parameter, so they also retain the limiting values needed to differentiate through the change of regime.

**Step 3 — ALGEBRA.** Define real scalar coefficient functions

$$
C(t)=\sum_{n=0}^{\infty}\frac{(-t)^n}{(2n)!},\qquad
S(t)=\sum_{n=0}^{\infty}\frac{(-t)^n}{(2n+1)!}.
$$

Then

$$
\mathbf E(t)=C(t)\mathbf I+S(t)\mathbf A(t)
=\begin{bmatrix}C(t)&S(t)\\-tS(t)&C(t)\end{bmatrix}.
$$

For $t>0$, set $r=\sqrt t$; for $t<0$, set $r=\sqrt{-t}$. The scalar series give

$$
(C(t),S(t))=
\begin{cases}
(\cos(r),\sin(r)/r),&t>0,\\
(1,1),&t=0,\\
(\cosh(r),\sinh(r)/r),&t<0.
\end{cases}
$$

In particular, $\mathbf E(0)=\begin{bmatrix}1&1\\0&1\end{bmatrix}$, also obtained by exponentiating the nilpotent matrix $\mathbf A(0)$ directly.

**Step 4 — CALCULUS.** Termwise differentiation of the everywhere convergent scalar power series gives

$$
\frac{d}{dt}\left(C(t)\right)=-\frac{S(t)}2.
$$

For the other coefficient, let $V(t)=\frac{d}{dt}(S(t))$. Differentiating its trigonometric and hyperbolic forms, and using its series at zero, gives

$$
V(t)=
\begin{cases}
\dfrac{r\cos(r)-\sin(r)}{2r^3},&t>0,\quad r=\sqrt t,\\
-1/6,&t=0,\\
\dfrac{\sinh(r)-r\cosh(r)}{2r^3},&t<0,\quad r=\sqrt{-t}.
\end{cases}
$$

For $t\ne0$ these expressions also satisfy $2tV(t)=C(t)-S(t)$. The product rule with its retained matrix order is

$$
\frac{d}{dt}\left(\mathbf E(t)\right)
=-\frac{S(t)}2\mathbf I+V(t)\mathbf A(t)
+S(t)\begin{bmatrix}0&0\\-1&0\end{bmatrix}.
$$

Thus an explicit formula valid in all three regimes, with the piecewise scalar coefficients above, is

$$
\frac{d}{dt}\left(\mathbf E(t)\right)
=\begin{bmatrix}
-S(t)/2&V(t)\\
-(C(t)+S(t))/2&-S(t)/2
\end{bmatrix}.
$$

The lower-left equality uses $-S(t)-tV(t)=-(C(t)+S(t))/2$, which holds by continuity also at zero. Therefore

$$
\left.\frac{d}{dt}\left(\mathbf E(t)\right)\right|_{t=0}
=\begin{bmatrix}-1/2&-1/6\\-1&-1/2\end{bmatrix}.
$$

**Step 5 — DOMAIN.** Both power series have infinite radius of convergence. Near zero, $C(t)=1-t/2+O(t^2)$ and $S(t)=1-t/6+O(t^2)$. Their differentiated series give the same limiting slopes from either side, so the divisions by $r$ in the separate formulas cause no singularity in the matrix function.

**Step 6 — CHECK: matrix order.** Direct multiplication gives

$$
\mathbf A(t)\frac{d}{dt}\left(\mathbf A(t)\right)
=\begin{bmatrix}-1&0\\0&0\end{bmatrix},\qquad
\frac{d}{dt}\left(\mathbf A(t)\right)\mathbf A(t)
=\begin{bmatrix}0&0\\0&-1\end{bmatrix}.
$$

The factors do not commute. At zero, the proposed product is

$$
\mathbf E(0)\left.\frac{d}{dt}\left(\mathbf A(t)\right)\right|_{t=0}
=\begin{bmatrix}-1&0\\-1&0\end{bmatrix},
$$

which differs from the actual derivative. In fact the product fails at every $t$. Its second column is zero. Agreement with Step 4 would therefore require both $S(t)=0$ and $V(t)=0$. This is impossible at zero, and for $t\ne0$ it would force $C(t)=0$ by $2tV(t)=C(t)-S(t)$, contradicting $C(t)^2+tS(t)^2=1$.

For an independent check at zero, we differentiate every factor of the $n$th power in turn. For $n\ge1$ this gives

$$
\frac{d}{dt}\left(\mathbf A(t)^n\right)
=\sum_{j=0}^{n-1}\mathbf A(t)^j
\frac{d}{dt}\left(\mathbf A(t)\right)\mathbf A(t)^{n-1-j}.
$$

On any compact parameter interval with $\|\mathbf A(t)\|_2\le M$, the derivative of the $n$th exponential term has norm at most $nM^{n-1}/n!$ because $\|\frac{d}{dt}(\mathbf A(t))\|_2=1$. This summable bound permits termwise differentiation. At zero, $\mathbf A(0)^2=\mathbf0$ leaves only the terms with $n=1,2,3$. Their sum is

$$
\begin{bmatrix}0&0\\-1&0\end{bmatrix}
-\frac12\mathbf I
+\begin{bmatrix}0&-1/6\\0&0\end{bmatrix}
=\begin{bmatrix}-1/2&-1/6\\-1&-1/2\end{bmatrix},
$$

in agreement with Step 4.

### D4-011

**Step 1 — SETUP.** Let $\Delta(a,b,c)=ac-b^2$ and $s(a,b,c)=a+c$. We abbreviate these values to $\Delta$ and $s$ in the formulas below. The symmetric matrix is positive definite precisely on the open parameter domain

$$
\mathcal U=\{(a,b,c)\in\mathbb R^3:a>0,\ ac-b^2>0\}.
$$

These inequalities imply $c>0$. On this domain the real logarithm and the inverse both exist, and small independent changes of any one parameter remain admissible.

**Step 2 — CHOICE.** The explicit inverse reduces the scalar response to a logarithm and a rational term. Comparing the parameter derivatives with the four entry derivatives reveals how symmetry couples the off-diagonal entries.

**Step 3 — ALGEBRA.** The inverse and scalar response are

$$
\mathbf A(a,b,c)^{-1}=\frac1\Delta\begin{bmatrix}c&-b\\-b&a\end{bmatrix},
\qquad
f(a,b,c)=\ln(\Delta)+\frac{s}{\Delta}.
$$

The scalar derivatives of $\Delta$ with respect to $a,b,c$ are $c,-2b,a$, and those of $s$ are $1,0,1$ respectively.

**Step 4 — CALCULUS.** The logarithmic and quotient rules consequently give, with the other two parameters held fixed in each line,

$$
\begin{aligned}
\frac{\partial}{\partial a}\left(f(a,b,c)\right)
&=\frac c\Delta+\frac1\Delta-\frac{sc}{\Delta^2},\\
\frac{\partial}{\partial b}\left(f(a,b,c)\right)
&=-\frac{2b}\Delta+\frac{2bs}{\Delta^2},\\
\frac{\partial}{\partial c}\left(f(a,b,c)\right)
&=\frac a\Delta+\frac1\Delta-\frac{sa}{\Delta^2}.
\end{aligned}
$$

For example, $\Delta-sc=ac-b^2-(a+c)c=-b^2-c^2$ simplifies the first result; the third simplifies in the corresponding way. Thus the real column parameter gradient is

$$
\nabla_{a,b,c}f(a,b,c)=
\begin{bmatrix}
c/\Delta-(c^2+b^2)/\Delta^2\\
-2b/\Delta+2b(a+c)/\Delta^2\\
a/\Delta-(a^2+b^2)/\Delta^2
\end{bmatrix}.
$$

**Step 5 — CALCULUS: independent entry increments.** To compare with unconstrained entries, let $\mathbf B$ range over all real $2\times2$ matrices in a neighborhood of the given positive definite $\mathbf A$, with $\det(\mathbf B)>0$. The real scalar extension is $\phi(\mathbf B)=\ln(\det(\mathbf B))+\operatorname{tr}(\mathbf B^{-1})$. For a fixed real $2\times2$ increment $\mathbf H$, expansion of the determinant gives

$$
\det(\mathbf A+\epsilon\mathbf H)
=\Delta+\epsilon(cH_{11}+aH_{22}-bH_{12}-bH_{21})+O(\epsilon^2).
$$

The coefficient divided by $\Delta$ is $\operatorname{tr}(\mathbf A^{-1}\mathbf H)$. For the inverse map $\mathbf R(\mathbf B)=\mathbf B^{-1}$, differentiating the identity $\mathbf B\mathbf R(\mathbf B)=\mathbf I$ along this increment gives $\mathrm D\mathbf R(\mathbf B)(\mathbf H)=-\mathbf B^{-1}\mathbf H\mathbf B^{-1}$. Hence the scalar increment derivative at $\mathbf A$ is

$$
\mathrm D\phi(\mathbf A)(\mathbf H)
=\operatorname{tr}(\mathbf A^{-1}\mathbf H)
-\operatorname{tr}(\mathbf A^{-1}\mathbf H\mathbf A^{-1})
=\operatorname{tr}\bigl((\mathbf A^{-1}-\mathbf A^{-2})\mathbf H\bigr).
$$

The last equality uses cyclicity of the trace, retaining the order of the inverse derivative before taking that trace. The entry-gradient convention uses $\mathrm D\phi(\mathbf A)(\mathbf H)=\sum_{i,j=1}^2G_{ij}H_{ij}$. Since $\mathbf A$ and its inverse powers are symmetric here,

$$
\mathbf G=\mathbf A^{-1}-\mathbf A^{-2}
=\frac1\Delta\begin{bmatrix}c&-b\\-b&a\end{bmatrix}
-\frac1{\Delta^2}\begin{bmatrix}c^2+b^2&-b(a+c)\\-b(a+c)&a^2+b^2\end{bmatrix}.
$$

**Step 6 — DOMAIN AND ALGEBRA.** Independent entry variations of $\mathbf B$ need not remain symmetric; they are used only in the open set with positive determinant near $\mathbf A$. The actual parameter variations preserve symmetry and have increment

$$
\mathbf H=\begin{bmatrix}\delta a&\delta b\\\delta b&\delta c\end{bmatrix}.
$$

Substitution into the increment derivative yields

$$
\mathrm D\phi(\mathbf A)(\mathbf H)
=G_{11}\delta a+(G_{12}+G_{21})\delta b+G_{22}\delta c.
$$

Therefore the parameter gradient is $(G_{11},2G_{12},G_{22})^{\mathsf T}$. One unconstrained off-diagonal entry derivative alone would miss half the contribution of changing $b$. Symmetry constrains the allowed increments, rather than changing the inverse derivative rule.

**Step 7 — CHECK.** At $b=0$ the response reduces to $\ln(a)+\ln(c)+1/a+1/c$, giving derivatives $1/a-1/a^2$ and $1/c-1/c^2$ in $a$ and $c$. This restriction alone cannot determine the derivative in $b$. The full expression is differentiable and even in $b$, so that derivative vanishes at $b=0$. All three values agree with Step 4. Interchanging $a$ and $c$ interchanges the first and third derivatives and preserves the second. At $\mathbf A=\mathbf I$ all three derivatives vanish. Finally, direct scalar differentiation of $\ln(ac-b^2)+(a+c)/(ac-b^2)$ and the independent matrix increment calculation give the same off-diagonal coefficient even for nonzero $b$.

### D4-012

**Step 1 — SETUP.** The rational input to the principal arctangent is real on the three intervals $(-\infty,-1)$, $(-1,1)$, and $(1,\infty)$. The function is smooth separately on these intervals. Its angle range is fixed before differentiating or reconstructing it from a trigonometric identity.

**Step 2 — CHOICE.** Let $\theta(x)=2\arctan x$, which ranges over $(-\pi,\pi)$. The double-angle identity gives $\tan(\theta(x))=2x/(1-x^2)$ at admissible inputs. Equality of tangents determines an angle only up to an integer multiple of $\pi$; the principal range determines which multiple occurs.

**Step 3 — ALGEBRA.** When $x<-1$, the angle $\theta(x)$ lies in $(-\pi,-\pi/2)$, so adding $\pi$ selects the principal range. When $-1<x<1$, no adjustment is needed. When $x>1$, subtracting $\pi$ selects that range. Therefore

$$
f(x)=
\begin{cases}
2\arctan x+\pi,&x<-1,\\
2\arctan x,&-1<x<1,\\
2\arctan x-\pi,&x>1.
\end{cases}
$$

**Step 4 — CALCULUS.** Direct differentiation also checks that the same derivative holds on all three components. For $u(x)=2x/(1-x^2)$,

$$
\frac{d}{dx}\left(u(x)\right)
=\frac{2(1-x^2)+4x^2}{(1-x^2)^2}
=\frac{2(1+x^2)}{(1-x^2)^2},
$$

while

$$
1+u(x)^2
=\frac{(1-x^2)^2+4x^2}{(1-x^2)^2}
=\frac{(1+x^2)^2}{(1-x^2)^2}.
$$

The arctangent chain rule consequently gives

$$
\frac{d}{dx}\left(f(x)\right)=\frac{2}{1+x^2},\qquad x\ne-1,1.
$$

**Step 5 — DOMAIN: the two jumps.** The piecewise formula gives all four one-sided limits.

$$
\begin{aligned}
\lim_{x\to-1^-}f(x)&=\pi/2,&
\lim_{x\to-1^+}f(x)&=-\pi/2,\\
\lim_{x\to1^-}f(x)&=\pi/2,&
\lim_{x\to1^+}f(x)&=-\pi/2.
\end{aligned}
$$

Each right-minus-left jump is $-\pi$. No assigned value at either excluded input can make the original function continuous there, even though its derivative formula has the same finite one-sided limit of one.

**Step 6 — ALGEBRA AND CHECK: a continuous lift.** Define

$$
\Theta(x)=
\begin{cases}
f(x)-\pi,&x<-1,\\
-\pi/2,&x=-1,\\
f(x),&-1<x<1,\\
\pi/2,&x=1,\\
f(x)+\pi,&x>1.
\end{cases}
$$

Then $\Theta(x)=2\arctan x$ for every real input. It is smooth, has $\Theta(0)=0$, and satisfies

$$
\frac{d}{dx}\left(\Theta(x)\right)=\frac{2}{1+x^2},\qquad x\in\mathbb R.
$$

On each connected interval, a continuous difference between two angles with the same tangent must be a fixed integer multiple of $\pi$. Continuity at the missing inputs and the normalization at zero select exactly the displayed multiples. Because the lift changes values on the two outer intervals, it cannot be an extension of $f$. Differentiating $2\arctan x$ directly confirms the derivative found by the quotient rule.

### D4-013

**Step 1 — SETUP.** The response is a smooth complex function of every real frequency. Its zeros occur when $\exp(-\mathrm i\omega\tau)=1$, namely

$$
\omega_n=\frac{2\pi n}{\tau},\qquad n\in\mathbb Z.
$$

The response is nonzero precisely on the open intervals $I_n=(\omega_n,\omega_{n+1})$.

**Step 2 — CHOICE.** Factoring out $\exp(-\mathrm i\omega\tau/2)$ isolates a real sine multiplied by $2\mathrm i$. The sine keeps a fixed sign on each interval, so its sign contributes a constant to the phase.

**Step 3 — ALGEBRA.** With the dependent real angle $\theta(\omega;\tau)=\omega\tau/2$,

$$
\begin{aligned}
H(\omega;\tau)
&=\exp(-\mathrm i\theta)\bigl(\exp(\mathrm i\theta)-\exp(-\mathrm i\theta)\bigr)\\
&=2\mathrm i\exp(-\mathrm i\theta)\sin\theta,\\
|H(\omega;\tau)|&=2|\sin\theta|.
\end{aligned}
$$

For $\omega\in I_n$, the sine has sign $(-1)^n$. One continuous real phase there is consequently

$$
\phi_n(\omega;\tau)=\frac\pi2-\frac{\omega\tau}{2}+n\pi,
\qquad
H(\omega;\tau)=|H(\omega;\tau)|\exp(\mathrm i\phi_n(\omega;\tau)).
$$

This choice lies in $(-\pi/2,\pi/2)$ on each interval. Every other continuous real phase on that same interval differs by a fixed multiple of $2\pi$.

**Step 4 — CALCULUS.** Holding $\tau$ fixed gives

$$
\frac{\partial}{\partial\omega}\left(\phi_n(\omega;\tau)\right)=-\frac\tau2,
\qquad \omega\in I_n.
$$

This derivative is asserted only where the response is nonzero. The derivative of the smooth complex response itself is

$$
\frac{\partial}{\partial\omega}\left(H(\omega;\tau)\right)
=\mathrm i\tau\exp(-\mathrm i\omega\tau),
$$

which equals $\mathrm i\tau$ at every zero.

**Step 5 — DOMAIN: approaching a zero.** Write $\omega=\omega_n+\delta$, with real displacement $\delta\to0$ and fixed $\tau$. Taylor expansion gives

$$
H(\omega_n+\delta;\tau)
=\mathrm i\tau\delta+\frac{\tau^2\delta^2}{2}+O(\delta^3),
\qquad
|H(\omega_n+\delta;\tau)|=\tau|\delta|+O(|\delta|^3).
$$

Thus the magnitude vanishes linearly and has opposite one-sided slopes. The normalized response has opposite one-sided limits:

$$
\lim_{\delta\downarrow0}\frac{H(\omega_n+\delta;\tau)}{|H(\omega_n+\delta;\tau)|}=\mathrm i,
\qquad
\lim_{\delta\uparrow0}\frac{H(\omega_n+\delta;\tau)}{|H(\omega_n+\delta;\tau)|}=-\mathrm i.
$$

For the displayed phase choices the left limit is $-\pi/2$ and the right limit is $\pi/2$. Adding interval-dependent multiples of $2\pi$ cannot identify the two opposite unit-complex limits. No continuous real phase representing both sides can therefore be extended through the zero. This obstruction comes from a response zero, while the response itself remains smooth.

**Step 6 — CHECK: the complex logarithmic derivative.** At a nonzero response, the preceding factorization gives

$$
\begin{aligned}
\frac{\frac{\partial}{\partial\omega}\left(H(\omega;\tau)\right)}{H(\omega;\tau)}
&=\frac{\mathrm i\tau\exp(-2\mathrm i\theta)}{2\mathrm i\exp(-\mathrm i\theta)\sin\theta}\\
&=\frac\tau2\bigl(\cot\theta-\mathrm i\bigr).
\end{aligned}
$$

The imaginary part confirms the phase derivative $-\tau/2$. The real part, the derivative of $\ln|H(\omega;\tau)|$, diverges like $1/\delta$ at a zero. At a zero, $|H|\exp(\mathrm i\phi)=0$ for every angle $\phi$, yet no choice can join the two one-sided phases continuously.

### D4-014

**Step 1 — SETUP.** Define the real shear matrix $\mathbf S(t)=\begin{bmatrix}1&t\\0&1\end{bmatrix}$. Then $\mathbf A(t)=\mathbf S(t)\mathbf S(t)^{\mathsf T}$. The shear is invertible for every real $t$, so $\mathbf v^{\mathsf T}\mathbf A(t)\mathbf v=\|\mathbf S(t)^{\mathsf T}\mathbf v\|^2>0$ for every nonzero real column $\mathbf v$. Thus $\mathbf A(t)$ is positive definite and all requested functions are defined on the entire real line.

**Step 2 — CHOICE.** The determinant is simple enough to compute directly, but a trace calculation reveals how both constrained off-diagonal variations enter its derivative. The inverse identity supplies ordered derivatives without replacing matrix products by scalar quotients. Spectral quantities then measure behavior that the determinant alone does not describe.

**Step 3 — ALGEBRA AND CALCULUS: the determinant.** Direct calculation gives

$$
\det(\mathbf A(t))=(1+t^2)-t^2=1,
\qquad h(t)=0,\qquad \frac{d}{dt}\left(h(t)\right)=0.
$$

The explicit inverse and matrix derivatives are

$$
\begin{aligned}
\mathbf R(t)&=\begin{bmatrix}1&-t\\-t&1+t^2\end{bmatrix},\\
\frac{d}{dt}\left(\mathbf A(t)\right)&=\begin{bmatrix}2t&1\\1&0\end{bmatrix},&
\frac{d^2}{dt^2}\left(\mathbf A(t)\right)&=\begin{bmatrix}2&0\\0&0\end{bmatrix}.
\end{aligned}
$$

For a differentiable real matrix path with positive determinant, Jacobi's formula gives the derivative of the log determinant. We first multiply the inverse by the derivative of the original matrix and then take the trace.

$$
\mathbf R(t)\frac{d}{dt}\left(\mathbf A(t)\right)
=\begin{bmatrix}t&1\\1-t^2&-t\end{bmatrix},
\qquad
\frac{d}{dt}\left(h(t)\right)
=\operatorname{tr}\left(\mathbf R(t)\frac{d}{dt}\left(\mathbf A(t)\right)\right)=t-t=0.
$$

In entry form the same contraction is $1\cdot2t+(-t)\cdot1+(-t)\cdot1+(1+t^2)\cdot0=0$. Changing $t$ changes both off-diagonal entries. Retaining only one of their contributions would give the incorrect value $t$.

**Step 4 — CALCULUS: ordered inverse derivatives.** Differentiating $\mathbf A(t)\mathbf R(t)=\mathbf I$ and multiplying on the left by the inverse gives

$$
\frac{d}{dt}\left(\mathbf R(t)\right)
=-\mathbf R(t)\frac{d}{dt}\left(\mathbf A(t)\right)\mathbf R(t).
$$

A further product differentiation gives three terms before the first derivative is substituted:

$$
\begin{aligned}
\frac{d^2}{dt^2}\left(\mathbf R(t)\right)
={}&-\frac{d}{dt}\left(\mathbf R(t)\right)\frac{d}{dt}\left(\mathbf A(t)\right)\mathbf R(t)\\
&-\mathbf R(t)\frac{d^2}{dt^2}\left(\mathbf A(t)\right)\mathbf R(t)
-\mathbf R(t)\frac{d}{dt}\left(\mathbf A(t)\right)\frac{d}{dt}\left(\mathbf R(t)\right)\\
={}&2\mathbf R(t)\frac{d}{dt}\left(\mathbf A(t)\right)\mathbf R(t)
\frac{d}{dt}\left(\mathbf A(t)\right)\mathbf R(t)
-\mathbf R(t)\frac{d^2}{dt^2}\left(\mathbf A(t)\right)\mathbf R(t).
\end{aligned}
$$

The two positive terms have exactly the same retained order; no commutation has been assumed.

**Step 5 — ALGEBRA: evaluating the derivatives.** The products needed for the first derivative are

$$
\frac{d}{dt}\left(\mathbf A(t)\right)\mathbf R(t)
=\begin{bmatrix}t&1-t^2\\1&-t\end{bmatrix},
\qquad
\mathbf R(t)\frac{d}{dt}\left(\mathbf A(t)\right)\mathbf R(t)
=\begin{bmatrix}0&1\\1&-2t\end{bmatrix}.
$$

The ordered products in the second derivative reduce to

$$
\begin{aligned}
\mathbf R(t)\frac{d}{dt}\left(\mathbf A(t)\right)\mathbf R(t)
\frac{d}{dt}\left(\mathbf A(t)\right)\mathbf R(t)
&=\mathbf R(t),\\
\mathbf R(t)\frac{d^2}{dt^2}\left(\mathbf A(t)\right)\mathbf R(t)
&=2\begin{bmatrix}1&-t\\-t&t^2\end{bmatrix}.
\end{aligned}
$$

Consequently,

$$
\frac{d}{dt}\left(\mathbf R(t)\right)=\begin{bmatrix}0&-1\\-1&2t\end{bmatrix},
\qquad
\frac{d^2}{dt^2}\left(\mathbf R(t)\right)=\begin{bmatrix}0&0\\0&2\end{bmatrix}.
$$

**Step 6 — DOMAIN AND SPECTRAL BEHAVIOR.** The positive eigenvalues have sum $T(t)=t^2+2$ and product one, so

$$
\lambda_\pm(t)=\frac{t^2+2\pm|t|\sqrt{t^2+4}}2,
\qquad
\lambda_-(t)=\frac1{\lambda_+(t)}.
$$

The reciprocal formula for the smaller eigenvalue also avoids subtracting nearly equal large quantities. Both eigenvalues equal one at zero; the repeated eigenvalue introduces no singularity in the polynomial matrix or inverse entries. Positive definiteness gives $\|\mathbf A(t)\|_2=\lambda_+(t)$ and $\|\mathbf R(t)\|_2=1/\lambda_-(t)$. Hence

$$
\kappa_2(\mathbf A(t))=\lambda_+(t)^2.
$$

As $|t|\to\infty$, division of the formula for $\lambda_+$ by $t^2$ shows that its ratio to $t^2$ tends to one. Therefore

$$
\lambda_+(t)\sim t^2,\qquad
\lambda_-(t)\sim t^{-2},\qquad
\kappa_2(\mathbf A(t))\sim t^4.
$$

The determinant fixes only the product of the eigenvalues, leaving their ratio unbounded.

**Step 7 — CHECK: a changing response.** For the stated fixed vector,

$$
\mathbf j(t)=\begin{bmatrix}-t\\1+t^2\end{bmatrix},\qquad
\frac{d}{dt}\left(\mathbf j(t)\right)=\begin{bmatrix}-1\\2t\end{bmatrix},\qquad
\frac{d^2}{dt^2}\left(\mathbf j(t)\right)=\begin{bmatrix}0\\2\end{bmatrix}.
$$

Substitution gives $\mathbf A(t)\mathbf j(t)=\mathbf b$, and the response norm grows like $t^2$. Independently differentiating the polynomial entries of the explicit inverse reproduces both ordered inverse derivatives. Thus the system becomes ill-conditioned and the solution grows without bound even though the determinant remains one.

### D4-015

**Step 1 — SETUP.** For a real scalar $y>1$, define $q(y)=y^3-3y$. Its derivative is $3(y^2-1)>0$, and its endpoint limits are $\lim_{y\downarrow1}q(y)=-2$ and $\lim_{y\to\infty}q(y)=\infty$. Continuity and strict monotonicity show that it maps $(1,\infty)$ bijectively onto $(-2,\infty)$. Thus $g$ is uniquely defined on the whole interval $(-2,\infty)$.

**Step 2 — CHOICE.** Since $3(y^2-1)>0$ on this branch, implicit differentiation gives both derivatives without solving the cubic explicitly. At $y=1$ this coefficient vanishes. Expanding in the square root of the distance to the endpoint restores a smooth inverse there.

**Step 3 — CALCULUS.** The inverse branch $g(x)>1$ is smooth on $x>-2$ by the inverse function theorem. Differentiating its defining identity once and twice gives

$$
\begin{aligned}
3(g(x)^2-1)\frac{d}{dx}\left(g(x)\right)&=1,\\
6g(x)\left(\frac{d}{dx}\left(g(x)\right)\right)^2
+3(g(x)^2-1)\frac{d^2}{dx^2}\left(g(x)\right)&=0.
\end{aligned}
$$

Solving these equations in their stated order yields

$$
\frac{d}{dx}\left(g(x)\right)=\frac1{3(g(x)^2-1)},
\qquad
\frac{d^2}{dx^2}\left(g(x)\right)=-\frac{2g(x)}{9(g(x)^2-1)^3},\qquad x>-2.
$$

Thus the branch is increasing and strictly concave.

**Step 4 — ALGEBRA: the endpoint relation.** As $x\downarrow-2$, monotonic inversion gives $g(x)\downarrow1$. The unique continuous endpoint value is $g(-2)=1$, with the strict inequality replaced by equality at that single extended input. For real $\delta=x+2>0$ and $u=g(x)-1>0$, the constraint becomes exactly

$$
\delta=3u^2+u^3=u^2(3+u).
$$

In particular, $u/\sqrt\delta=1/\sqrt{3+u}\to1/\sqrt3$. Inputs $x<-2$ admit no value $g(x)>1$, since the range proved in Step 1 excludes them.

**Step 5 — CALCULUS AND APPROXIMATION.** In the new coordinate $s=\sqrt\delta>0$, the relation becomes $s=W(u)$, where $W(u)=u\sqrt{3+u}$ is smooth for $u$ near zero. Its first two derivatives at zero are

$$
\left.\frac{d}{du}\left(W(u)\right)\right|_{u=0}=\sqrt3,
\qquad
\left.\frac{d^2}{du^2}\left(W(u)\right)\right|_{u=0}=\frac1{\sqrt3}.
$$

The inverse function theorem supplies a smooth local inverse $u=V(s)$ with $V(0)=0$. Differentiating $W(V(s))=s$ gives

$$
\left.\frac{d}{ds}\left(V(s)\right)\right|_{s=0}=\frac1{\sqrt3},
\qquad
\left.\frac{d^2}{ds^2}\left(V(s)\right)\right|_{s=0}
=-\frac{(1/\sqrt3)(1/\sqrt3)^2}{\sqrt3}=-\frac19.
$$

Its third derivative is bounded on a sufficiently small closed interval. Taylor's theorem consequently yields

$$
g(-2+\delta)=1+\frac{\sqrt\delta}{\sqrt3}-\frac{\delta}{18}
+O(\delta^{3/2}),\qquad \delta\downarrow0.
$$

This remainder is justified in the smooth coordinate $s$, even though the original branch has an unbounded $x$ derivative at the endpoint.

**Step 6 — DOMAIN: derivative blowup.** Evaluating the exact derivatives from Step 3 at $x=-2+\delta$ avoids differentiating the remainder.

$$
\begin{aligned}
\left.\frac{d}{dx}\left(g(x)\right)\right|_{x=-2+\delta}
&=\frac1{3u(2+u)},\\
\left.\frac{d^2}{dx^2}\left(g(x)\right)\right|_{x=-2+\delta}
&=-\frac{2(1+u)}{9u^3(2+u)^3}.
\end{aligned}
$$

Using $u/\sqrt\delta\to1/\sqrt3$ gives the precise one-sided limits

$$
\lim_{\delta\downarrow0}\sqrt\delta\,\frac{d}{dx}\left(g(x)\right)\bigg|_{x=-2+\delta}
=\frac1{2\sqrt3},
\qquad
\lim_{\delta\downarrow0}\delta^{3/2}\,\frac{d^2}{dx^2}\left(g(x)\right)\bigg|_{x=-2+\delta}
=-\frac1{4\sqrt3}.
$$

The continuous extension has no finite right derivative: its own difference quotient is $u/\delta=1/(u(3+u))\to\infty$. The leading coefficient in this difference quotient differs from that of the interior derivative, as expected for square-root behavior.

**Step 7 — CHECK.** At $x=0$ the selected value is $g(0)=\sqrt3$, giving first derivative $1/6$ and second derivative $-\sqrt3/36$. For a separate endpoint check, put $u_0=\sqrt\delta/\sqrt3-\delta/18$ into $3u_0^2+u_0^3$. The terms of order $\delta^{3/2}$ cancel, leaving $\delta+O(\delta^2)$, consistent with the expansion in the regular square-root coordinate. Finally, strict monotonicity from Step 1 establishes that the selected branch cannot switch to another cubic root within its domain.

### D4-016

**Step 1 — SETUP.** For each fixed positive $\epsilon$, the quantity $2\cosh(x/\epsilon)$ is strictly positive at every real $x$. The function and all its $x$ derivatives are therefore smooth on $\mathbb R$. The joint formulas are smooth for $(x,\epsilon)\in\mathbb R\times(0,\infty)$; estimates that require a positive lower bound on $\epsilon$ need not persist when $\epsilon\downarrow0$.

**Step 2 — CHOICE.** Factoring out the larger exponential separates the target absolute value from an explicit nonnegative error. For the derivative limits, closed forms and exact integral tails are more useful than differentiating a uniform bound on the values.

**Step 3 — ALGEBRA: a uniform value bound.** The identity

$$
2\cosh(x/\epsilon)
=\exp(|x|/\epsilon)\bigl(1+\exp(-2|x|/\epsilon)\bigr)
$$

gives

$$
f_\epsilon(x)=|x|+\epsilon\ln\bigl(1+\exp(-2|x|/\epsilon)\bigr).
$$

Since the exponential inside the logarithm lies between zero and one,

$$
0\le f_\epsilon(x)-|x|\le\epsilon\ln2,\qquad
\sup_{x\in\mathbb R}\bigl|f_\epsilon(x)-|x|\bigr|=\epsilon\ln2.
$$

Equality in the upper bound occurs at zero. Thus the approximation is uniform on the entire real line.

**Step 4 — CALCULUS.** With $\epsilon$ held fixed, the logarithmic chain rule gives

$$
\frac{d}{dx}\left(f_\epsilon(x)\right)
=\epsilon\frac{(2/\epsilon)\sinh(x/\epsilon)}{2\cosh(x/\epsilon)}
=\tanh(x/\epsilon).
$$

Differentiating once more and using $\cosh^2v-\sinh^2v=1$ gives

$$
\frac{d^2}{dx^2}\left(f_\epsilon(x)\right)
=\frac1\epsilon\frac{\cosh^2(x/\epsilon)-\sinh^2(x/\epsilon)}{\cosh^2(x/\epsilon)}
=\frac1{\epsilon\cosh^2(x/\epsilon)}.
$$

The function is strictly convex for every positive $\epsilon$.

**Step 5 — DOMAIN: the first derivative limit.** For nonzero $x$, the first derivative tends to $\operatorname{sgn}(x)$ as $\epsilon\downarrow0$; at zero it equals zero for every positive $\epsilon$. Define $\operatorname{sgn}(0)=0$ for this pointwise limit only. For any fixed $\delta>0$,

$$
\left|\tanh(x/\epsilon)-\operatorname{sgn}(x)\right|
=\frac2{\exp(2|x|/\epsilon)+1}
\le2\exp(-2\delta/\epsilon),\qquad |x|\ge\delta.
$$

The convergence is uniform on $|x|\ge\delta$. On any neighborhood of zero, however, the supremum of the difference is one for every $\epsilon>0$, as seen by letting nonzero $x$ tend to zero. The transition is visible on the scale $x=c\epsilon$, where the slope equals $\tanh c$ for every fixed real $c$. At $x=0$ the slopes converge to zero even though the limiting function $|x|$ has no derivative there.

**Step 6 — CALCULUS: the second derivative's mass.** Write the nonnegative real function $\rho_\epsilon(x)=1/(\epsilon\cosh^2(x/\epsilon))$. Its primitive is $\tanh(x/\epsilon)$, so

$$
\int_{-\infty}^{\infty}\rho_\epsilon(x)\,dx=2,
\qquad
\int_{-c\epsilon}^{c\epsilon}\rho_\epsilon(x)\,dx=2\tanh c,\qquad c>0.
$$

The omitted mass outside a fixed interval has the exact value and bound

$$
\int_{|x|>\delta}\rho_\epsilon(x)\,dx
=2\bigl(1-\tanh(\delta/\epsilon)\bigr)
=\frac4{\exp(2\delta/\epsilon)+1}
\le4\exp(-2\delta/\epsilon).
$$

For each nonzero fixed $x$, $\rho_\epsilon(x)\to0$, while $\rho_\epsilon(0)=1/\epsilon$ diverges. The total integral remains two, concentrated near zero. There cannot be a single integrable majorant for this family near $\epsilon=0$: such a bound and the almost-everywhere zero limit would force the total integrals to tend to zero.

**Step 7 — DOMAIN AND CHECK: an integral limit.** Let $\psi$ be any bounded continuous real function on $\mathbb R$, with $M=\sup_x|\psi(x)|<\infty$. Each integral of $\rho_\epsilon\psi$ is absolutely convergent. For a fixed $\delta>0$, define the local oscillation $\eta(\delta)=\sup_{|x|\le\delta}|\psi(x)-\psi(0)|$, which tends to zero as $\delta\downarrow0$. Splitting into the fixed inner interval and its complement gives

$$
\begin{aligned}
\left|\int_{\mathbb R}\rho_\epsilon(x)\psi(x)\,dx-2\psi(0)\right|
&\le2\eta(\delta)+2M\int_{|x|>\delta}\rho_\epsilon(x)\,dx\\
&\le2\eta(\delta)+8M\exp(-2\delta/\epsilon).
\end{aligned}
$$

With $\delta$ fixed, the exponential term tends to zero as $\epsilon\downarrow0$. The remaining bound $2\eta(\delta)$ can be made arbitrarily small by decreasing $\delta$. Hence

$$
\lim_{\epsilon\downarrow0}\int_{\mathbb R}
\frac{\psi(x)}{\epsilon\cosh^2(x/\epsilon)}\,dx=2\psi(0).
$$

For the independent constant test $\psi(x)=1$, this is exactly the total mass calculation. An odd bounded continuous test has zero integral by symmetry for every $\epsilon$, consistent with its value at zero. The limit records the change of two between the left and right slopes of the absolute value, while its pointwise second derivative away from zero remains zero.
