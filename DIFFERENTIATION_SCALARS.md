# D1 · Scalar reference exercises

## Problems

### D1-001 — Polynomial differentiation by linearity

**Objects and dependencies.** For the independent real scalar $x$, let
$f(x)=4x^3-5x^2+7x-9$. All coefficients are fixed. For every $x\in\mathbb R$,
find the scalar derivative

$$
\frac{d}{dx}\left(f(x)\right).
$$

### D1-002 — Radicals and negative powers

**Objects and dependencies.** $x$ is an independent real scalar with $x>0$.
The scalar function is

$$
f(x)=5\sqrt{x}-\frac{3}{x^2}+2.
$$

The square root is the nonnegative real square root. All coefficients are fixed
scalars. Find the derivative with respect to $x$ and evaluate it at $x=4$.

### D1-003 — Differentiation with fixed parameters

**Objects and dependencies.** $x\in\mathbb R$ is the independent scalar variable.
$a,b\in\mathbb R$ are fixed scalar parameters. The scalar output is

$$
f(x;a,b)=ax^2+bx+4.
$$

Differentiate with respect to $x$, holding $a$ and $b$ fixed. Then evaluate the
derivative at $x=3$ with parameter values $a=2$ and $b=-1$.

### D1-004 — Cancellation and a removable singularity

**Objects and dependencies.** $x$ is an independent real scalar with $x\ne3$.
The scalar function is

$$
f(x)=\frac{x^2-9}{x-3}.
$$

Find the derivative on the stated domain. A student cancels a factor and
concludes that the original function also has derivative $1$ at $x=3$.
Is the student correct? Justify your answer.

### D1-005 — Difference-quotient derivation

**Objects and dependencies.** $x\in\mathbb R$ is the independent scalar variable.
The scalar function is $f(x)=x^2+2x$. Find its derivative from the limit
of the difference quotient, then evaluate the derivative at $x=-1$.
Use $h$ for the nonzero real increment that tends to zero.

### D1-006 — Algebraic reduction before differentiation

**Objects and dependencies.** $x$ is an independent real scalar with $x\ne0$.
The scalar function is

$$
f(x)=\frac{2x^3-3x+4}{x}.
$$

Find the scalar-valued derivative and the scalar slope at $x=2$.
Choose and explain your method before calculating.

## Hint ladders

### D1-001

1. Identify the four terms and keep the signs attached to them.
2. Which term has derivative zero? Which coefficients can you take outside the derivative operators?
3. The derivatives of $x^3$, $x^2$, and $x$ are $3x^2$, $2x$, and $1$. Multiply each by its signed coefficient.

### D1-002

1. Rewrite both the root and the reciprocal as powers of the same independent variable.
2. On $x>0$, use $\sqrt{x}=x^{1/2}$ and $1/x^2=x^{-2}$.
3. The derivative of the negative reciprocal term has a positive coefficient because $(-3)(-2)=6$. Evaluate at $x=4$ after differentiating.

### D1-003

1. Which quantities stay fixed as $x$ changes?
2. Treat $a$ and $b$ as constant multipliers of $x^2$ and $x$.
3. Multiply $2x$ by $a$ and $1$ by $b$. Add the results before substituting $x=3$, $a=2$, and $b=-1$.

### D1-004

1. Can the numerator be factored using a difference-of-squares identity?
2. Write $x^2-9=(x-3)(x+3)$. Cancellation is allowed only when $x-3\ne0$.
3. The simplified formula describes the original function only on $x\ne3$. A formula that fills in the missing value defines a different function.

### D1-005

1. Write $f(x+h)$ using the same function definition, replacing every input $x$ by $x+h$.
2. Expand the square, then subtract all of $f(x)$ inside parentheses.
3. Factor a single $h$ from the numerator, divide for $h\ne0$, and only then take the limit.

### D1-006

1. The denominator is a single power of $x$. How does this help simplify the quotient?
2. Divide each numerator term by $x$ separately while preserving the condition $x\ne0$.
3. Differentiate the resulting sum of powers, including $4x^{-1}$, before substituting $x=2$.

## Complete solutions

### D1-001

**Step 1 — SETUP.** The polynomial $f(x)=4x^3-5x^2+7x-9$ is differentiable
for every real $x$. Only the scalar input $x$ varies.

**Step 2 — CHOICE.** Linearity lets us differentiate each power of $x$
separately and retain its signed coefficient.

**Step 3 — CALCULUS: termwise differentiation.**

$$
\begin{aligned}
\frac{d}{dx}\left(f(x)\right)
&=\frac{d}{dx}\left(4x^3-5x^2+7x-9\right)\\
&=4\frac{d}{dx}\left(x^3\right)
-5\frac{d}{dx}\left(x^2\right)
+7\frac{d}{dx}\left(x\right)
-\frac{d}{dx}\left(9\right)\\
&=4(3x^{3-1})-5(2x^{2-1})+7(1)-0.
\end{aligned}
$$

**Step 4 — ALGEBRA: exponents and coefficients.**

$$
\begin{aligned}
3-1&=2,\qquad 2-1=1,\\
4(3x^2)-5(2x)+7(1)-0
&=(4\cdot3)x^2-(5\cdot2)x+7\\
&=12x^2-10x+7.
\end{aligned}
$$

**Result.**

$$
\boxed{\frac{d}{dx}\left(f(x)\right)=12x^2-10x+7,
\qquad x\in\mathbb R.}
$$

**Step 5 — CHECK: comparison with the definition at one input.** At $x=0$, the
formula gives $12(0)^2-10(0)+7=7$. For a nonzero scalar increment $h$,
$f(h)=4h^3-5h^2+7h-9$ and $f(0)=-9$.

**Step 6 — ALGEBRA: the difference quotient.**

$$
\begin{aligned}
\frac{f(h)-f(0)}{h}
&=\frac{4h^3-5h^2+7h-9-(-9)}{h}\\
&=\frac{4h^3-5h^2+7h}{h}\\
&=\frac{h(4h^2-5h+7)}{h}\\
&=4h^2-5h+7,\qquad h\ne0.
\end{aligned}
$$

**Step 7 — CHECK: the limit.** As $h\to0$, both $4h^2$ and $-5h$ tend to
zero. Only the coefficient $7$ of the linear term survives, as predicted
by the derivative formula at zero.

**Discussion.** The constant term $-9$ cancels from the difference quotient.
The constant multiplier $7$ stays attached to the derivative of $x$.

### D1-002

**Step 1 — SETUP AND DOMAIN.** For the real function $f(x)=5\sqrt{x}-3/x^2+2$,
the square root requires $x\ge0$ and the denominator requires $x\ne0$.
Both terms are differentiable on their common domain $x>0$.

**Step 2 — CHOICE.** Rewriting the root and reciprocal as powers makes the power
rule applicable to both nonconstant terms.

**Step 3 — ALGEBRA: an equivalent expression on the original domain.**

$$
\sqrt{x}=x^{1/2},\qquad \frac{1}{x^2}=x^{-2},\qquad
f(x)=5x^{1/2}-3x^{-2}+2,\qquad x>0.
$$

**Step 4 — CALCULUS: the unsimplified derivative.**

$$
\begin{aligned}
\frac{d}{dx}\left(f(x)\right)
&=5\frac{d}{dx}\left(x^{1/2}\right)
-3\frac{d}{dx}\left(x^{-2}\right)
+\frac{d}{dx}\left(2\right)\\
&=5\left(\frac12 x^{1/2-1}\right)
-3\left((-2)x^{-2-1}\right)+0.
\end{aligned}
$$

**Step 5 — ALGEBRA: signs and powers.**

$$
\begin{aligned}
\frac12-1&=\frac12-\frac22=-\frac12,\\
-2-1&=-3,\qquad (-3)(-2)=6,\\
5\left(\frac12 x^{-1/2}\right)-3\left((-2)x^{-3}\right)+0
&=\frac52 x^{-1/2}+6x^{-3}\\
&=\frac{5}{2\sqrt{x}}+\frac{6}{x^3}.
\end{aligned}
$$

**Step 6 — CALCULUS: evaluation of the derivative.**

$$
\left.\frac{d}{dx}\left(f(x)\right)\right|_{x=4}
=\frac{5}{2\sqrt{4}}+\frac{6}{4^3}.
$$

**Step 7 — ALGEBRA: a common denominator.**

$$
\begin{aligned}
\sqrt4&=2,\qquad 4^3=4\cdot4\cdot4=64,\\
\frac{5}{2(2)}+\frac6{64}
&=\frac54+\frac3{32}\\
&=\frac{5\cdot8}{4\cdot8}+\frac3{32}\\
&=\frac{40+3}{32}=\frac{43}{32}.
\end{aligned}
$$

**Result.** The derivative is $5/(2\sqrt{x})+6/x^3$ for $x>0$, and its value at
$x=4$ is $43/32$.

**Step 8 — CHECK: sign and domain.** Both derivative terms are positive for
$x>0$. As $x$ increases, $5\sqrt{x}$ increases and $-3/x^2$ becomes less
negative. The positive sign of the term $6/x^3$ comes from
multiplying the coefficient $-3$ by the exponent $-2$.

### D1-003

**Step 1 — SETUP.** In $f(x;a,b)=ax^2+bx+4$, the real input $x$ varies
while the real parameters $a$ and $b$ stay fixed.

**Step 2 — CHOICE.** The constant-multiple rule allows $a$ and $b$ to pass
outside the derivative operators. Keeping them symbolic gives the slope
for every choice of parameter values.

**Step 3 — CALCULUS.** Holding $a$ and $b$ fixed,

$$
\begin{aligned}
\frac{d}{dx}\left(f(x;a,b)\right)
&=a\frac{d}{dx}\left(x^2\right)
+b\frac{d}{dx}\left(x\right)
+\frac{d}{dx}\left(4\right)\\
&=a(2x)+b(1)+0.
\end{aligned}
$$

**Step 4 — ALGEBRA.**

$$
a(2x)+b(1)+0=2ax+b.
$$

**Step 5 — CALCULUS: evaluation at the specified input and parameters.**

$$
\left.\frac{d}{dx}\left(f(x;a,b)\right)
\right|_{x=3,\,a=2,\,b=-1}
=2(2)(3)+(-1).
$$

**Step 6 — ALGEBRA.**

$$
2(2)(3)+(-1)=4\cdot3-1=12-1=11.
$$

**Result.** The derivative is $2ax+b$, with $a,b$ fixed, for all real $x$.
At $x=3$ with $a=2$ and $b=-1$, the slope is $11$.

**Step 7 — CHECK: fixing the parameters first.** Substituting $a=2$ and
$b=-1$ gives $g(x)=f(x;2,-1)=2x^2-x+4$. Its derivative is

$$
\frac{d}{dx}\left(g(x)\right)=2(2x)-1+0=4x-1.
$$

At $x=3$, $4(3)-1=12-1=11$, matching the parameterized calculation.

**Discussion.** If the coefficient depended on $x$, the product rule would
give an additional term. For a differentiable coefficient $a(x)$,

$$
\frac{d}{dx}\left(a(x)x^2\right)
=x^2\frac{d}{dx}\left(a(x)\right)+2xa(x).
$$

The first term vanishes identically when the coefficient is constant.

### D1-004

**Step 1 — SETUP.** $x\ne3$ is the independent real scalar and
$f(x)=(x^2-9)/(x-3)$ is scalar. The original definition excludes $x=3$.

**Step 2 — CHOICE.** The difference-of-squares factorization permits cancellation on the stated
domain, reducing the derivative calculation to a linear function.

**Step 3 — TRICK: difference of squares.** For scalar expressions $r,s$,
the identity from [T-005](TRICKS_APPENDIX.md#t-005-rationalization) is

$$
r^2-s^2=(r-s)(r+s).
$$

With $r=x$ and $s=3$,

$$
x^2-9=x^2-3^2=(x-3)(x+3).
$$

**Step 4 — ALGEBRA: cancellation on the original domain.**

$$
\begin{aligned}
f(x)&=\frac{(x-3)(x+3)}{x-3}\\
&=\frac{x-3}{x-3}(x+3)\\
&=1(x+3)=x+3,\qquad x\ne3.
\end{aligned}
$$

**Step 5 — CALCULUS: derivative of the reduced expression.** Near any
allowed input, $f(x)$ agrees with $x+3$, so

$$
\frac{d}{dx}\left(f(x)\right)
=\frac{d}{dx}\left(x+3\right)
=\frac{d}{dx}\left(x\right)+\frac{d}{dx}\left(3\right)
=1+0=1.
$$

**Result.** The derivative is $1$ for $x\ne3$. The student's claim fails
because the difference quotient at $3$ would require the undefined value $f(3)$.

**Step 6 — CHECK: the difference quotient on its domain.** For any $x\ne3$,
a real increment $h$ with $0<|h|<|x-3|$ ensures that $x+h\ne3$.

**Step 7 — ALGEBRA.**

$$
\frac{f(x+h)-f(x)}{h}
=\frac{(x+h+3)-(x+3)}{h}
=\frac{x+h+3-x-3}{h}
=\frac{h}{h}=1.
$$

**Step 8 — CHECK AND DOMAIN.** The quotient tends to $1$ at every allowed input.
At the missing input, $\lim_{x\to3}f(x)=\lim_{x\to3}(x+3)=6$.
Filling the hole with this value gives the continuous extension
$\widetilde f(x)=x+3$ on $\mathbb R$. The slope at $3$ belongs to this extension.

### D1-005

**Step 1 — SETUP.** $x\in\mathbb R$ is independent, $f(x)=x^2+2x$ is scalar,
and $h\ne0$ is a real scalar increment tending to zero. All inputs $x+h$ are
allowed because the function is defined on all of $\mathbb R$.

**Step 2 — CHOICE.** The difference quotient is reduced algebraically for nonzero increments
before its limit is taken. This ordering prevents division by zero.

**Step 3 — CALCULUS: the derivative definition.**

$$
\frac{d}{dx}\left(f(x)\right)
=\lim_{h\to0}\frac{f(x+h)-f(x)}{h}.
$$

**Step 4 — TRICK: the shifted square.** The
[binomial expansion](TRICKS_APPENDIX.md#t-003-binomial-expansion)
$(r+s)^2=r^2+2rs+s^2$, with $r=x$ and $s=h$, gives

$$
(x+h)^2=x^2+2xh+h^2.
$$

**Step 5 — ALGEBRA: subtraction of the original value.**

$$
\begin{aligned}
f(x+h)&=(x+h)^2+2(x+h)\\
&=x^2+2xh+h^2+2x+2h,\\
f(x+h)-f(x)
&=(x^2+2xh+h^2+2x+2h)-(x^2+2x)\\
&=x^2+2xh+h^2+2x+2h-x^2-2x\\
&=(x^2-x^2)+(2x-2x)+2xh+h^2+2h\\
&=2xh+h^2+2h\\
&=h(2x+h+2).
\end{aligned}
$$

**Step 6 — ALGEBRA: division for a nonzero increment.**

$$
\frac{f(x+h)-f(x)}{h}
=\frac{h(2x+h+2)}{h}
=2x+h+2,\qquad h\ne0.
$$

**Step 7 — CALCULUS: the limiting derivative and its value.** Holding $x$
fixed while $h\to0$ gives

$$
\frac{d}{dx}\left(f(x)\right)=\lim_{h\to0}(2x+h+2)=2x+2.
$$

$$
\left.\frac{d}{dx}\left(f(x)\right)\right|_{x=-1}=2(-1)+2.
$$

**Step 8 — ALGEBRA.**

$$
2(-1)+2=-2+2=0.
$$

**Result.** The derivative is $2x+2$ for every real $x$. At $x=-1$, the
graph has height $f(-1)=1-2=-1$ and slope $0$.

**Step 9 — CHECK: comparison with the power rule.**

$$
\frac{d}{dx}\left(x^2+2x\right)
=\frac{d}{dx}\left(x^2\right)+2\frac{d}{dx}\left(x\right)
=2x+2(1)=2x+2.
$$

This agrees with the limit calculation.

**Discussion.** Substituting $x=-1$ before differentiating gives the
constant $-1$. Its derivative happens to agree with the slope at $-1$.
At $x=0$ the same mistake would give zero again, even though the
actual slope is $2(0)+2=2$.

### D1-006

**Step 1 — SETUP AND DOMAIN.** The real function $f(x)=(2x^3-3x+4)/x$
is defined for $x\ne0$. The evaluation point $x=2$ lies in
the positive component of the domain.

**Step 2 — CHOICE.** The monomial denominator permits termwise division on $x\ne0$.
The reduced sum of powers can be differentiated by linearity, avoiding a
quotient-rule expansion while retaining the original exclusion.

**Step 3 — ALGEBRA: termwise division on the original domain.**

$$
\begin{aligned}
f(x)&=\frac{2x^3}{x}-\frac{3x}{x}+\frac4x\\
&=2x^{3-1}-3+4x^{-1}\\
&=2x^2-3+4x^{-1},\qquad x\ne0.
\end{aligned}
$$

**Step 4 — CALCULUS: derivative of the rewritten function.**

$$
\begin{aligned}
\frac{d}{dx}\left(f(x)\right)
&=2\frac{d}{dx}\left(x^2\right)
-\frac{d}{dx}\left(3\right)
+4\frac{d}{dx}\left(x^{-1}\right)\\
&=2(2x)-0+4((-1)x^{-1-1}).
\end{aligned}
$$

**Step 5 — ALGEBRA.**

$$
\begin{aligned}
-1-1&=-2,\\
2(2x)-0+4((-1)x^{-2})
&=4x-4x^{-2}=4x-\frac4{x^2}.
\end{aligned}
$$

**Step 6 — CALCULUS: evaluation at the specified input.**

$$
\left.\frac{d}{dx}\left(f(x)\right)\right|_{x=2}
=4(2)-\frac4{2^2}.
$$

**Step 7 — ALGEBRA.**

$$
4(2)-\frac4{2^2}=8-\frac4{4}=8-1=7.
$$

**Result.** The derivative is $4x-4/x^2$ for $x\ne0$, and the slope at $2$ is $7$.

**Step 8 — CHECK: the slope from a difference quotient.** For a real increment
$h$ with $0<|h|<2$, both $2$ and $2+h$ lie in the domain.
The value at the base point is $f(2)=2(2)^2-3+4/2=8-3+2=7$.

**Step 9 — TRICK: the shifted-square expansion.** The
[binomial expansion](TRICKS_APPENDIX.md#t-003-binomial-expansion) gives

$$
(2+h)^2=2^2+2(2)h+h^2=4+4h+h^2.
$$

**Step 10 — ALGEBRA: simplification of the quotient.**

$$
\begin{aligned}
f(2+h)&=2(4+4h+h^2)-3+\frac4{2+h}\\
&=8+8h+2h^2-3+\frac4{2+h}\\
&=5+8h+2h^2+\frac4{2+h}.
\end{aligned}
$$

Subtracting $f(2)$ and combining the last two terms over $2+h$ gives

$$
\begin{aligned}
f(2+h)-f(2)&=5+8h+2h^2+\frac4{2+h}-7\\
&=8h+2h^2+\frac4{2+h}-2\\
&=8h+2h^2+\frac{4-2(2+h)}{2+h}\\
&=8h+2h^2+\frac{4-4-2h}{2+h}\\
&=8h+2h^2-\frac{2h}{2+h}.
\end{aligned}
$$

Each remaining term contains a factor of $h$, so

$$
\begin{aligned}
\frac{f(2+h)-f(2)}h
&=\frac{h(8+2h-2/(2+h))}{h}\\
&=8+2h-\frac2{2+h},\qquad h\ne0.
\end{aligned}
$$

**Step 11 — CHECK: the limit.**

$$
\lim_{h\to0}\frac{f(2+h)-f(2)}h
=8+0-\frac22=8-1=7.
$$

The slope and the function value happen to agree at $2$. They differ at
$x=1$, where $f(1)=2-3+4=3$ and the slope is $4-4=0$.

