# I2 · Coordinate reference exercises

## Problems

### I2-001 — Evaluate a definite integral

**Objects and dependencies.** The real scalar function $q(x)=2x(x^2+1)^3$
is defined on $[0,1]$. Evaluate its integral with respect to $x$ from
$x=0$ to $x=1$,

$$
\int_{0}^{1} q(x)\,dx
=\int_{0}^{1} 2x(x^2+1)^3\,dx.
$$

### I2-002 — A derivative match needing a fixed multiplier

**Objects and dependencies.** For the real scalar variable $x$, let
$q(x)=x(1+x^2)^4$. Find the family of real antiderivatives
$\int q(x)\,dx$ on $\mathbb R$.

### I2-003 — A cubic inside an exponential

**Objects and dependencies.** $x$ is a real scalar integration variable from
$x=0$ to $x=1$. The real scalar function is $q(x)=3x^2\exp(x^3)$.
Find the real scalar number $\int_0^1q(x)\,dx$.

### I2-004 — A trigonometric input inside a reciprocal

**Objects and dependencies.** $x$ is a real scalar angle in radians and is the
integration variable. Define $q(x)=\cos(x)/(2+\sin(x))$ with real scalar output.
The denominator is at least one, so every real input is allowed. Find
$\int q(x)\,dx$.

### I2-005 — Transforming reversed endpoints

**Objects and dependencies.** $x$ is a real scalar integration variable with
lower limit $x=1$ and upper limit $x=0$. The real scalar function is
$q(x)=2x/(1+x^2)$. Find the real scalar number $\int_1^0q(x)\,dx$.

## Hint ladders

### I2-001

1. Which expression occurs inside the cube? What is its derivative?
2. Set $u=g(x)=x^2+1$. The factor $2x$ appears in the differential $du=2x\,dx$.
3. The original endpoints $x=0$ and $x=1$ become $u=1$ and $u=2$. The transformed integrand is $u^3$.

### I2-002

1. The inner expression is $1+x^2$, whose derivative is $2x$.
2. With $u=1+x^2$, write $x=(1/2)(2x)$ to supply the derivative factor.
3. Integrate $(1/2)u^4$ and replace $u$ by $1+x^2$ afterward.

### I2-003

1. Compare $3x^2$ with the derivative of $x^3$.
2. With $u=g(x)=x^3$, the new bounds are $u=0$ and $u=1$.
3. An antiderivative of $\exp(u)$ is $\exp(u)$.

### I2-004

1. The denominator's derivative is the numerator.
2. Set $u=g(x)=2+\sin(x)$. What is the smallest possible value of $u$?
3. Integrate $1/u$ for $u>0$ and substitute $2+\sin(x)$ back into the logarithm.

### I2-005

1. The derivative of the denominator matches the numerator.
2. With $u=1+x^2$, the lower limit $x=1$ becomes $u=2$ and the upper limit $x=0$ becomes $u=1$.
3. Subtract the value at $u=2$ from the value at $u=1$.

## Complete solutions

### I2-001

**Step 1 — SETUP.** For $x\in[0,1]$, we can express $q(x)=2x(x^2+1)^3$
in terms of the two real scalar functions

$$
g(x)=x^2+1,\qquad u=g(x),\qquad h(u)=u^3.
$$

The new coordinate $u$ depends on $x$ before substitution and becomes
the integration variable afterward. The polynomial $g$ is continuously
differentiable on $[0,1]$. The function $h$ is continuous on the full
range $[1,2]$ of $g$ on this interval.

**Step 2 — CHOICE.** The factor $2x$ is the derivative of the expression
inside the cube. Substitution therefore turns the integrand into a simple
power of $u$.

**Step 3 — CALCULUS: derivative of the new coordinate.**

$$
\begin{aligned}
\frac{d}{dx}\left(g(x)\right)
&=\frac{d}{dx}\left(x^2+1\right)\\
&=\frac{d}{dx}\left(x^2\right)+\frac{d}{dx}\left(1\right)\\
&=2x+0=2x.
\end{aligned}
$$

**Step 4 — ALGEBRA: the required derivative factor.** Since the factors are scalars,

$$
2x(x^2+1)^3=(x^2+1)^3(2x)
=h(g(x))\frac{d}{dx}\left(g(x)\right).
$$

**Step 5 — ALGEBRA: the transformed bounds.**

$$
\begin{aligned}
x=0&\quad\Longrightarrow\quad u=g(0)=0^2+1=0+1=1,\\
x=1&\quad\Longrightarrow\quad u=g(1)=1^2+1=1+1=2.
\end{aligned}
$$

**Step 6 — CALCULUS: the substitution theorem.**

$$
\begin{aligned}
\int_{0}^{1} 2x(x^2+1)^3\,dx
&=\int_{0}^{1}
\left(h(g(x))\frac{d}{dx}\left(g(x)\right)\right)\,dx\\
&=\int_{g(0)}^{g(1)} h(u)\,du\\
&=\int_{1}^{2} u^3\,du.
\end{aligned}
$$

The factor $2x$ combines with $dx$ to give $du=2x\,dx$. This step
requires no division by $2x$, which vanishes at the lower endpoint.

**Step 7 — CALCULUS: an antiderivative.** For a fixed real exponent
$p\ne-1$ and $u>0$, the power rule gives

$$
\int u^p\,du=\frac{u^{p+1}}{p+1}+C,
$$

where $C$ is independent of $u$. Here $p=3$ and $u\in[1,2]$. The constant
cancels in the endpoint difference, so one convenient primitive is

$$
H(u)=\frac{u^{3+1}}{3+1}=\frac{u^4}{4}.
$$

**Step 8 — CALCULUS: endpoint evaluation.**

$$
\int_{1}^{2} u^3\,du=H(2)-H(1)=\frac{2^4}{4}-\frac{1^4}{4}.
$$

**Step 9 — ALGEBRA.**

$$
\begin{aligned}
2^4&=2\cdot2\cdot2\cdot2=16,\\
1^4&=1\cdot1\cdot1\cdot1=1,\\
\frac{2^4}{4}-\frac{1^4}{4}
&=\frac{16}{4}-\frac{1}{4}
=\frac{16-1}{4}
=\frac{15}{4}.
\end{aligned}
$$

**Result.**

$$
\boxed{\int_{0}^{1} 2x(x^2+1)^3\,dx=\frac{15}{4}.}
$$

**Step 10 — CHECK: derivative in the original variable.** Composing the
primitive with $g$ gives $Q(x)=H(g(x))=(x^2+1)^4/4$. By the chain rule,

$$
\frac{d}{dx}\left(Q(x)\right)
=\frac14\,4(x^2+1)^3(2x)
=2x(x^2+1)^3=q(x).
$$

The factors $1/4$ and $4$ cancel. Evaluating at the original endpoints gives

$$
Q(1)-Q(0)=\frac{(1^2+1)^4}{4}-\frac{(0^2+1)^4}{4}
=\frac{2^4}{4}-\frac{1^4}{4}=\frac{15}{4}.
$$

### I2-002

**Step 1 — SETUP.** For real $x$, the integrand $q(x)=x(1+x^2)^4$
contains the fourth power of $g(x)=1+x^2$. With $u=g(x)$ and
$h(u)=u^4$, we have $q(x)=xh(g(x))$.

**Step 2 — CHOICE.** The factor $x$ is half the derivative of $g(x)$.
Factoring out $1/2$ supplies the exact derivative needed for substitution.

**Step 3 — CALCULUS: the inner derivative.**

$$
\frac{d}{dx}\left(g(x)\right)=\frac{d}{dx}\left(1+x^2\right)=0+2x=2x.
$$

**Step 4 — ALGEBRA: the transformed factors.**

$$
x(1+x^2)^4=\frac12(2x)(1+x^2)^4
=\frac12h(g(x))\frac{d}{dx}\left(g(x)\right).
$$

The factorization holds even at $x=0$ because it involves no division by $x$.

**Step 5 — CALCULUS: integration in the new variable.** With
$u=1+x^2$, the relation $du=2x\,dx$ gives $x\,dx=du/2$. The primitive
in the new variable is

$$
\frac12\int h(u)\,du=\frac12\int u^4\,du
=\frac12\frac{u^{4+1}}{4+1}+C.
$$

**Step 6 — ALGEBRA: return to the original variable.**

$$
4+1=5,\qquad \frac12\frac{u^5}{5}=\frac{u^5}{2\cdot5}=\frac{u^5}{10},
$$

$$
\int q(x)\,dx=\frac{(1+x^2)^5}{10}+C.
$$

The real scalar constant $C$ is independent of $x$.

**Step 7 — CHECK.** By the chain rule,

$$
\frac{d}{dx}\left(\frac{(1+x^2)^5}{10}+C\right)
=\frac1{10}5(1+x^2)^4(2x)+0.
$$

The fixed coefficient is $(1/10)\cdot5\cdot2=10/10=1$, so the derivative
is $x(1+x^2)^4=q(x)$.

### I2-003

**Step 1 — SETUP.** On $[0,1]$, the real integrand $q(x)=3x^2\exp(x^3)$
has the form $3x^2h(g(x))$ with $g(x)=x^3$ and $h(u)=\exp(u)$.
Both functions are smooth on $\mathbb R$.

**Step 2 — CHOICE.** The factor $3x^2$ is the derivative of the exponent.
With $u=g(x)=x^3$, the product $3x^2\,dx$ becomes $du$.

**Step 3 — CALCULUS: the coordinate derivative and bounds.**

$$
\frac{d}{dx}\left(g(x)\right)=3x^2,\qquad
u=g(0)=0^3=0,\qquad u=g(1)=1^3=1.
$$

**Step 4 — CALCULUS: the transformed integral.**

$$
\int_0^1q(x)\,dx
=\int_0^1h(g(x))\frac{d}{dx}\left(g(x)\right)\,dx
=\int_0^1\exp(u)\,du.
$$

The bounds retain their numerical values because $g$ fixes both endpoints.
The new variable differs from the old one in the interior. For example,
$x=1/2$ gives $u=(1/2)^3=1/8$.

**Step 5 — CALCULUS: evaluation of the primitive.**

$$
\int_0^1\exp(u)\,du=\exp(1)-\exp(0).
$$

**Step 6 — ALGEBRA: the constant value.** Since $\exp(0)=1$ and
$\exp(1)=e$, the integral equals $e-1$.

**Step 7 — CHECK.** With $F(x)=\exp(x^3)$, the chain rule gives
$\frac{d}{dx}\left(F(x)\right)=\exp(x^3)(3x^2)=q(x)$, including at zero.
The original endpoints give $F(1)-F(0)=\exp(1)-1=e-1$.

### I2-004

**Step 1 — SETUP.** $x$ is a real scalar integration variable in radians.
$q(x)=\cos(x)/(2+\sin(x))$ is real scalar-valued for all real inputs.
Let $g(x)=2+\sin(x)$ and $h(u)=1/u$ for independent real scalar $u>0$.
The actual inner values satisfy $1\le g(x)\le3$.

**Step 2 — CHOICE.** The numerator is the derivative of the denominator.
With $u=g(x)$, the integral reduces to finding a primitive of $h(u)=1/u$
on the positive real axis.

**Step 3 — CALCULUS: the inner derivative.**

$$
\frac{d}{dx}\left(g(x)\right)=0+\cos(x)=\cos(x).
$$

**Step 4 — CALCULUS: integration in the new variable.** With
$u=2+\sin(x)$ and $du=\cos(x)\,dx$, the primitive in $u$ is

$$
\int h(u)\,du=\int\frac1u\,du=\ln(u)+C,\qquad u>0.
$$

The real scalar constant $C$ is independent of $u$ and hence remains
constant after substitution.

**Step 5 — ALGEBRA: return to the original variable.**

$$
\int q(x)\,dx=\ln(2+\sin(x))+C.
$$

No absolute value is needed because the logarithm's input is always positive.

**Step 6 — CHECK: derivative of the complete answer.**

$$
\frac{d}{dx}\left(\ln(2+\sin(x))+C\right)
=\frac1{2+\sin(x)}(\cos(x))+0
=\frac{\cos(x)}{2+\sin(x)}=q(x).
$$

**Step 7 — DOMAIN.** Although $g$ is periodic, the chain rule applies at
every real $x$ because $g(x)\ge1$. At $x=\pi/2$ the inner derivative
vanishes, and the resulting slope is exactly $q(\pi/2)=0/3=0$.
The calculation never requires an inverse of $g$.

### I2-005

**Step 1 — SETUP.** The integral of $q(x)=2x/(1+x^2)$ runs from $x=1$
to $x=0$. Throughout $[0,1]$, the denominator $g(x)=1+x^2$ lies in
$[1,2]$, where $h(u)=1/u$ is continuous.

**Step 2 — CHOICE.** The numerator is the derivative of $g(x)$.
Since $g$ is increasing on $[0,1]$, the substitution $u=g(x)$ also
traverses the new interval from a larger value to a smaller one.

**Step 3 — CALCULUS: the coordinate derivative and endpoint map.**

$$
\frac{d}{dx}\left(g(x)\right)=2x,
\qquad u=g(1)=1+1^2=2,\qquad u=g(0)=1+0^2=1.
$$

**Step 4 — CALCULUS: the transformed bounds.**

$$
\begin{aligned}
\int_1^0q(x)\,dx
&=\int_1^0h(g(x))\frac{d}{dx}\left(g(x)\right)\,dx\\
&=\int_2^1\frac1u\,du=\ln(1)-\ln(2).
\end{aligned}
$$

**Step 5 — ALGEBRA: the resulting sign.** $\ln(1)=0$, so the value is
$0-\ln(2)=-\ln(2)$.

**Step 6 — CHECK.** The real scalar function $F(x)=\ln(1+x^2)$ has derivative
$2x/(1+x^2)=q(x)$ by the chain rule. The original endpoints give
$F(0)-F(1)=\ln(1)-\ln(2)$. In addition, $q(x)\ge0$ on $[0,1]$ and
$q(x)>0$ for $0<x\le1$, so reversing that interval must give a negative integral.
