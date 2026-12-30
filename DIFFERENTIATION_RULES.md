# D2 · Composition reference exercises

## Problems

### D2-001 — Differentiate a composition

**Objects and dependencies.** The real scalar input $x$ is the only variable.
For the function $f:\mathbb R\to\mathbb R$ given by

$$
f(x)=(3x^2+1)^4,
$$

find the scalar derivative

$$
\frac{d}{dx}\left(f(x)\right).
$$

### D2-002 — A polynomial times a sine

**Objects and dependencies.** $x$ is an independent real scalar angle in radians.
The real scalar function $f(x)=x^2\sin(x)$ is defined for all real $x$.
Find $\frac{d}{dx}\left(f(x)\right)$ and its value at $x=\pi$.

### D2-003 — A quotient with an excluded input

**Objects and dependencies.** $x$ is an independent real scalar with $x\ne1$.
The real scalar function is $f(x)=(x^2+1)/(x-1)$. Find the scalar-valued derivative
$\frac{d}{dx}\left(f(x)\right)$ and its value at $x=2$.

### D2-004 — An exponential of a quadratic

**Objects and dependencies.** $x$ is an independent real scalar. Define the real
scalar function $f(x)=\exp(2x^2-3)$ on all real inputs. Find
$\frac{d}{dx}\left(f(x)\right)$ and its value at $x=0$.

### D2-005 — Logarithmic composition

**Objects and dependencies.** $x$ is an independent real scalar. Define the real
scalar function $f(x)=\ln(1+x^2)$ on all real inputs, since $1+x^2>0$.
Find $\frac{d}{dx}\left(f(x)\right)$ and its value at $x=1$.

### D2-006 — Square-root composition

**Objects and dependencies.** $x$ is an independent real scalar. Define the real
scalar function $f(x)=\sqrt{1+x^2}$, taking the nonnegative square root. Find
$\frac{d}{dx}\left(f(x)\right)$ for every real $x$ and evaluate at $x=0$.

### D2-007 — Nested trigonometric composition

**Objects and dependencies.** $x$ is an independent real scalar angle in radians.
The real scalar function is $f(x)=(\sin(2x))^3$. Find
$\frac{d}{dx}\left(f(x)\right)$ for all real $x$ and evaluate at $x=\pi/4$.

## Hint ladders

### D2-001

1. Which expression is raised to the fourth power?
2. Define the inner function $g(x)=3x^2+1$ and the outer function $h(u)=u^4$. Then $f(x)=h(g(x))$.
3. Differentiate $h(u)$ with respect to $u$, evaluate at $u=g(x)$, and multiply by the derivative of $g(x)$ with respect to $x$.

### D2-002

1. How many factors in this product vary with $x$?
2. The product rule has two terms. Differentiate one factor at a time, keeping the other unchanged.
3. At $x=\pi$, the term containing $\sin(\pi)$ vanishes. What sign does the term containing $\cos(\pi)$ have?

### D2-003

1. Evaluate the numerator at the excluded input. Can the denominator cancel?
2. Use the quotient rule with numerator $u(x)=x^2+1$ and denominator $v(x)=x-1$.
3. Expand $2x(x-1)-(x^2+1)$ before evaluating.

### D2-004

1. The exponential's argument is a nonconstant quadratic function.
2. Set $g(x)=2x^2-3$ and $h(t)=\exp(t)$.
3. Multiply $\exp(g(x))$ by the derivative of $g(x)$.

### D2-005

1. The derivative of a logarithm must include its inner rate of change.
2. Set $g(x)=1+x^2$ and $h(t)=\ln(t)$, with $t>0$.
3. Evaluate $1/t$ at $t=g(x)$ and multiply by $2x$.

### D2-006

1. Rewrite the square root as a power of its entire input.
2. Differentiate $h(t)=t^{1/2}$ on $t>0$ and $g(x)=1+x^2$.
3. Simplify $(1/2)(1+x^2)^{-1/2}(2x)$.

### D2-007

1. There is an outer cube, a sine, and an inner multiplication by two.
2. Differentiate $g(x)=2x$, then $u(x)=\sin(g(x))$.
3. Differentiate the cube of $u(x)$ and retain the inner factor two.

## Complete solutions

### D2-001

**Step 1 — SETUP.** The polynomial $f(x)=(3x^2+1)^4$ is defined for all
real $x$. It is the composition of two real scalar functions,

$$
g(x)=3x^2+1,\qquad h(u)=u^4,\qquad f(x)=h(g(x)).
$$

Here $u$ is the independent input of $h$. In the composition it takes the
value $g(x)$.

**Step 2 — CHOICE.** The chain rule lets us keep $3x^2+1$ intact. It
multiplies the rate of change of the fourth power with respect to $u$,
evaluated at $u=g(x)$, by the rate of change of $g(x)$ with respect to $x$.

**Step 3 — CALCULUS: the outer derivative.** The power rule gives

$$
\frac{d}{du}\left(h(u)\right)
=\frac{d}{du}\left(u^4\right)
=4u^3.
$$

**Step 4 — CALCULUS: the inner derivative.** Linearity and the power rule give

$$
\begin{aligned}
\frac{d}{dx}\left(g(x)\right)
&=\frac{d}{dx}\left(3x^2+1\right)\\
&=3\frac{d}{dx}\left(x^2\right)+\frac{d}{dx}\left(1\right)\\
&=3(2x)+0.
\end{aligned}
$$

**Step 5 — ALGEBRA: the inner coefficient.**

$$
3(2x)+0=(3\cdot2)x+0=6x+0=6x.
$$

**Step 6 — CALCULUS: the complete chain-rule expression.**

$$
\begin{aligned}
\frac{d}{dx}\left(f(x)\right)
&=\left.\frac{d}{du}\left(h(u)\right)\right|_{u=g(x)}
\frac{d}{dx}\left(g(x)\right)\\
&=\left.\left(4u^3\right)\right|_{u=3x^2+1}(6x)\\
&=4(3x^2+1)^3(6x).
\end{aligned}
$$

**Step 7 — ALGEBRA.** Since all factors are scalars, we can collect the
coefficients to obtain

$$
4(3x^2+1)^3(6x)=(4\cdot6)x(3x^2+1)^3=24x(3x^2+1)^3.
$$

**Result.**

$$
\boxed{\frac{d}{dx}\left(f(x)\right)=24x(3x^2+1)^3.}
$$

**Step 8 — CHECK.** At $x=0$, the formula gives $24(0)(1)^3=0$. The
definition of the derivative gives a second way to compute this slope,

$$
\lim_{\varepsilon\to0}\frac{f(\varepsilon)-f(0)}{\varepsilon}.
$$

Here $\varepsilon$ is a nonzero real increment tending to zero.

**Step 9 — TRICK: the fourth power.** For real $a,b$, the
[binomial expansion](TRICKS_APPENDIX.md#t-003-binomial-expansion) gives

$$
(a+b)^4=a^4+4a^3b+6a^2b^2+4ab^3+b^4.
$$

**Step 10 — ALGEBRA: expansion of the difference quotient.** Taking
$a=1$ and $b=3\varepsilon^2$ gives

$$
\begin{aligned}
f(\varepsilon)&=1+4(3\varepsilon^2)+6(3\varepsilon^2)^2+4(3\varepsilon^2)^3+(3\varepsilon^2)^4\\
&=1+12\varepsilon^2+54\varepsilon^4+108\varepsilon^6+81\varepsilon^8,\\
f(0)&=1,\\
\frac{f(\varepsilon)-f(0)}{\varepsilon}
&=\frac{12\varepsilon^2+54\varepsilon^4+108\varepsilon^6+81\varepsilon^8}{\varepsilon}\\
&=12\varepsilon+54\varepsilon^3+108\varepsilon^5+81\varepsilon^7.
\end{aligned}
$$

**Step 11 — CHECK: the limit and a nonzero slope.** Every term tends to
zero. This check alone would miss an incorrect coefficient multiplying
$x$. Differentiating the expanded polynomial from Step 10 term by term
at $x=1$ gives

$$
\begin{aligned}
\left.\frac{d}{dx}\left(f(x)\right)\right|_{x=1}
&=2(12)+4(54)+6(108)+8(81)\\
&=24+216+648+648=1536,
\end{aligned}
$$

which agrees with $24(1)(3+1)^3=24\cdot64=1536$.

### D2-002

**Step 1 — SETUP.** The angle $x$ is measured in radians. Both factors
$u(x)=x^2$ and $v(x)=\sin(x)$ in $f(x)=u(x)v(x)$ are differentiable on
$\mathbb R$.

**Step 2 — CHOICE.** Both factors vary with $x$. The product rule adds
the contribution from the change in each factor, weighted by the value
of the other.

**Step 3 — CALCULUS: the product derivative.**

$$
\frac{d}{dx}\left(u(x)\right)=2x,\qquad
\frac{d}{dx}\left(v(x)\right)=\cos(x),
$$

$$
\begin{aligned}
\frac{d}{dx}\left(f(x)\right)
&=\frac{d}{dx}\left(u(x)\right)v(x)
+u(x)\frac{d}{dx}\left(v(x)\right)\\
&=(2x)\sin(x)+x^2\cos(x).
\end{aligned}
$$

**Step 4 — ALGEBRA: evaluation of the derivative.** Since $\sin(\pi)=0$ and
$\cos(\pi)=-1$,

$$
\left.\frac{d}{dx}\left(f(x)\right)\right|_{x=\pi}
=(2\pi)(0)+\pi^2(-1)=0-\pi^2=-\pi^2.
$$

**Step 5 — TRICK: an angle-addition identity.** For real scalar angles
$a,b$ in radians,

$$
\sin(a+b)=\sin(a)\cos(b)+\cos(a)\sin(b).
$$

Taking $a=\pi$ and $b=h$, with real scalar increment $h$, gives
$\sin(\pi+h)=0\cos(h)+(-1)\sin(h)=-\sin(h)$.
This identity follows from the [Euler identities](TRICKS_APPENDIX.md#t-001-euler-identities).

**Step 6 — CHECK.** The difference quotient at this input, with real scalar
increment $h\ne0$, is

$$
\frac{f(\pi+h)-f(\pi)}h
=(\pi+h)^2\frac{\sin(\pi+h)}h.
$$

By Step 5 and the radian limit $\lim_{h\to0}\sin(h)/h=1$,

$$
\lim_{h\to0}\frac{f(\pi+h)-f(\pi)}h
=-\lim_{h\to0}(\pi+h)^2\frac{\sin(h)}h
=-\pi^2\cdot1=-\pi^2.
$$

### D2-003

**Step 1 — SETUP.** For real $x\ne1$, the quotient $f(x)=u(x)/v(x)$
has numerator $u(x)=x^2+1$ and denominator $v(x)=x-1$.

**Step 2 — CHOICE.** At $x=1$, the numerator is $1^2+1=2$, so $x-1$
cannot cancel. Both polynomials are differentiable, and the quotient rule
applies wherever $v(x)\ne0$.

**Step 3 — CALCULUS: the quotient rule.**

$$
\frac{d}{dx}\left(u(x)\right)=2x,\qquad
\frac{d}{dx}\left(v(x)\right)=1,
$$

$$
\begin{aligned}
\frac{d}{dx}\left(f(x)\right)
&=\frac{\displaystyle\frac{d}{dx}\left(u(x)\right)v(x)
-u(x)\frac{d}{dx}\left(v(x)\right)}{(v(x))^2}\\
&=\frac{(2x)(x-1)-(x^2+1)(1)}{(x-1)^2}.
\end{aligned}
$$

**Step 4 — ALGEBRA: expansion of the numerator.**

$$
\begin{aligned}
(2x)(x-1)-(x^2+1)(1)
&=2x^2-2x-x^2-1\\
&=(2-1)x^2-2x-1\\
&=x^2-2x-1.
\end{aligned}
$$

Therefore

$$
\frac{d}{dx}\left(f(x)\right)=\frac{x^2-2x-1}{(x-1)^2},\qquad x\ne1.
$$

At $x=2$, the scalar value is

$$
\frac{2^2-2(2)-1}{(2-1)^2}=
\frac{4-4-1}{1^2}=\frac{-1}{1}=-1.
$$

**Step 5 — CHECK: derivative of an equivalent expression.** Since
$(x-1)(x+1)+2=x^2-1+2=x^2+1$,

$$
f(x)=x+1+\frac{2}{x-1},\qquad x\ne1.
$$

The chain and sum rules give

$$
\frac{d}{dx}\left(f(x)\right)=1-\frac{2}{(x-1)^2}
=\frac{(x-1)^2-2}{(x-1)^2}
=\frac{x^2-2x+1-2}{(x-1)^2}.
$$

The numerator simplifies to $x^2-2x-1$, as before.

**Step 6 — DOMAIN.** The term $2/(x-1)$ diverges as $x$ approaches $1$
from either side, with opposite signs. No finite value at $1$ would give
a continuous extension.

### D2-004

**Step 1 — SETUP.** For real scalar inputs $x$ and $t$, the functions
$g(x)=2x^2-3$ and $h(t)=\exp(t)$ are differentiable everywhere.
In the composition $f(x)=h(g(x))$, $t$ takes the value $2x^2-3$.

**Step 2 — CHOICE.** The exponential composition requires the derivative of the outer
function evaluated at $g(x)$, multiplied by the derivative of $g(x)$.

**Step 3 — CALCULUS: the outer and inner derivatives.**

$$
\frac{d}{dt}\left(h(t)\right)=\exp(t),\qquad
\frac{d}{dx}\left(g(x)\right)=2(2x)-0.
$$

**Step 4 — ALGEBRA: simplification of the inner derivative.**

$$
2(2x)-0=(2\cdot2)x=4x.
$$

**Step 5 — CALCULUS: the chain rule.**

$$
\frac{d}{dx}\left(f(x)\right)
=\left.\exp(t)\right|_{t=2x^2-3}(4x)
=\exp(2x^2-3)(4x).
$$

**Step 6 — ALGEBRA: evaluation.** At $x=0$, $2(0)^2-3=-3$ and $4(0)=0$.
The slope is $\exp(-3)(0)=0$.

**Step 7 — CHECK.** Since $f(-x)=\exp(2(-x)^2-3)=f(x)$, the graph is
symmetric about the vertical axis. The function is differentiable there,
so its slope at zero must vanish. Moreover, $\exp(2x^2-3)>0$, so the
derivative has the sign of $x$, as expected for this minimum at zero.

### D2-005

**Step 1 — SETUP.** $x$ is an independent real scalar and
$f(x)=\ln(1+x^2)$ is real scalar-valued. Define $g(x)=1+x^2$ and $h(t)=\ln(t)$
for independent real scalar $t>0$. Since $g(x)\ge1$, every real $x$ is allowed.

**Step 2 — CHOICE.** The derivative of $\ln(t)$ is $1/t$. The chain rule
evaluates this factor at $t=g(x)$ and multiplies it by the rate of change
of $g(x)$.

**Step 3 — CALCULUS: the inner and outer derivatives.**

$$
\frac{d}{dt}\left(h(t)\right)=\frac1t,\qquad
\frac{d}{dx}\left(g(x)\right)=0+2x=2x,
$$

$$
\frac{d}{dx}\left(f(x)\right)
=\left.\frac1t\right|_{t=1+x^2}(2x)=\frac{1}{1+x^2}(2x).
$$

**Step 4 — ALGEBRA: simplification and evaluation.**

$$
\frac{1}{1+x^2}(2x)=\frac{2x}{1+x^2},\qquad
\left.\frac{d}{dx}\left(f(x)\right)\right|_{x=1}
=\frac{2(1)}{1+1^2}=\frac2{1+1}=\frac22=1.
$$

**Step 5 — CHECK.** The denominator is always positive. The derivative vanishes
at zero and changes from negative to positive there, consistent with
$f(x)\ge\ln(1)=0=f(0)$.

**Discussion.** The logarithm of a product of positive numbers splits
into a sum of logarithms. The corresponding rule for a sum would fail
even at $x=1$, where $\ln(1+1^2)=\ln(2)$ but $\ln(1)+\ln(1^2)=0$.

### D2-006

**Step 1 — SETUP.** $x$ is an independent real scalar. The real scalar functions
are $g(x)=1+x^2$, $h(t)=t^{1/2}$ for independent real scalar $t>0$, and
$f(x)=h(g(x))$. The inner value is at least one, so all real $x$ are allowed.

**Step 2 — CHOICE.** The square root is a power of the nonconstant function $g(x)$.
The power rule applies to the outer argument, while the chain rule retains
the derivative of $g(x)$.

**Step 3 — CALCULUS: the inner and outer derivatives.**

$$
\frac{d}{dt}\left(h(t)\right)=\frac12t^{1/2-1},\qquad
\frac{d}{dx}\left(g(x)\right)=2x.
$$

**Step 4 — ALGEBRA: subtraction of exponents.**

$$
\frac12-1=\frac12-\frac22=-\frac12,
\qquad t^{-1/2}=\frac1{\sqrt t},\quad t>0.
$$

**Step 5 — CALCULUS: the complete chain-rule expression.**

$$
\frac{d}{dx}\left(f(x)\right)=\frac1{2\sqrt{1+x^2}}(2x).
$$

**Step 6 — ALGEBRA: simplification and evaluation.**

$$
\frac{2x}{2\sqrt{1+x^2}}=\frac{x}{\sqrt{1+x^2}},\qquad
\left.\frac{d}{dx}\left(f(x)\right)\right|_{x=0}
=\frac0{\sqrt{1+0}}=\frac01=0.
$$

**Step 7 — CHECK: derivative of the defining relation.** Since $(f(x))^2=1+x^2$,
the chain rule implies

$$
2f(x)\frac{d}{dx}\left(f(x)\right)=2x.
$$

**Step 8 — DOMAIN.** The inequality $f(x)=\sqrt{1+x^2}\ge1$ allows
division by $2f(x)$ for every real $x$. This recovers the derivative
$x/f(x)=x/\sqrt{1+x^2}$ even at $x=0$.

### D2-007

**Step 1 — SETUP.** The angle $x$ is measured in radians. For independent
real scalar inputs $x,t,s$, the functions $g(x)=2x$, $h(t)=\sin(t)$
and $p(s)=s^3$ are defined on $\mathbb R$. Their composition gives
$u(x)=h(g(x))$ and $f(x)=p(u(x))$.

**Step 2 — CHOICE.** Doubling the angle, taking the sine and cubing the
result each contribute a derivative factor. Two applications of the chain
rule combine all three.

**Step 3 — CALCULUS: derivative of the inner composition.**

$$
\frac{d}{dx}\left(g(x)\right)=2,\qquad
\frac{d}{dt}\left(h(t)\right)=\cos(t),
$$

$$
\frac{d}{dx}\left(u(x)\right)
=\left.\cos(t)\right|_{t=2x}(2)=2\cos(2x).
$$

**Step 4 — CALCULUS: derivative of the outer cube.**

$$
\frac{d}{ds}\left(p(s)\right)=3s^2,
$$

$$
\frac{d}{dx}\left(f(x)\right)
=\left.3s^2\right|_{s=\sin(2x)}\left(2\cos(2x)\right).
$$

**Step 5 — ALGEBRA: constant factors and evaluation.**

$$
\begin{aligned}
3(\sin(2x))^2(2\cos(2x))
&=(3\cdot2)(\sin(2x))^2\cos(2x)\\
&=6(\sin(2x))^2\cos(2x).
\end{aligned}
$$

At $x=\pi/4$, $2x=2(\pi/4)=\pi/2$, $\sin(\pi/2)=1$, and
$\cos(\pi/2)=0$. The derivative's value is $6(1)^2(0)=0$.

**Step 6 — TRICK: the angle-addition identity.** For real scalar angles
$a,b$ in radians, $\sin(a+b)=\sin(a)\cos(b)+\cos(a)\sin(b)$.
At $a=\pi/2$ and $b=2\delta$, for real scalar increment $\delta$,

$$
\sin(\pi/2+2\delta)=1\cos(2\delta)+0\sin(2\delta)=\cos(2\delta).
$$

The angle-addition formula follows from the [Euler identities](TRICKS_APPENDIX.md#t-001-euler-identities).

**Step 7 — CHECK.** Substitution into the original function gives
$f(\pi/4+\delta)=(\sin(\pi/2+2\delta))^3=(\cos(2\delta))^3$.
This expression is even in $\delta$ and differentiable, so its derivative
at $\delta=0$ is zero. That is precisely the slope of $f$ at $\pi/4$.
