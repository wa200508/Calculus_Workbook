# E1 · Averages and coupled equations

## Problems

### E1-001 — A first maximum and a limiting maximum

For real $T\ge5$, let $p$ be periodic with period $T$, with $p(s)=3$ for $0\le s<5$ and $p(s)=0$ for $5\le s<T$. For $t\ge0$ define

$$
y(t)=\int_0^t e^{-(t-s)/10}p(s)\,ds.
$$

At $T=10$, find the maximum on the first period and the limits of the maxima and mean values on successive periods. Find the least $T$ for which $y(t)\le18$ for all $t\ge0$.

### E1-002 — Equal areas over unequal intervals

Fix $a>0$ and $0<d\le10$. Let $p_d$ have period $10$, with $p_d(s)=15/d$ on $[0,d)$ and zero on $[d,10)$. For $t\ge0$ let

$$
y_d(t)=\int_0^t p_d(s)e^{-a(t-s)}\,ds,\qquad
M(d,a)=\lim_{n\to\infty}y_d(10n+d).
$$

Find the smallest integer $5\le d\le10$ with $M(d,0.10)\le18$. Find the smallest one working for every $a\in[0.09,0.11]$. Why does the dependence of $M$ on $d$ reverse if $15/d$ is replaced by $3$?

### E1-003 — Where an average belongs

Let $F(s)=a+bs$ and $y(s)=F(s)+2\cos(2\pi f s+\phi)$, with real $a,b,\phi$, $|b|\le4$ and $49\le f\le51$. Fix real $t$. For $W>0$ define

$$
B_W(t)=\frac1W\int_{t-W}^t y(s)\,ds .
$$

Find all pairs $(W,h)$ with $0\le h\le0.02$ for which $B_W(t)=F(t-h)$ for every $a,b,\phi$ when $f=50$. For each pair, find the largest possible $|B_W(t)-F(t)|$ at $f=50$. Can either pair guarantee $|B_W(t)-F(t-h)|\le0.002$ over the entire range of $f$?

### E1-004 — Two averages with the same midpoint

Fix $W=0.02$ and real $t$. For continuous $z$ and $h>0$, define

$$
(B_h z)(s)=\frac1h\int_0^h z(s-u)\,du.
$$

On $[t-2W,t]$ let $y(s)=F(s)+2\cos(2\pi f s+\phi)$, where $49\le f\le51$, $\phi$ is real and $F$ is twice continuously differentiable with $\left|\frac{d^2}{ds^2}\left(F(s)\right)\right|\le30$.

Which of $(B_{2W}y)(t)$ and $(B_W(B_W y))(t)$ must lie within $0.002$ of $F(t-W)$? Derive the weight assigned to each point by the repeated average. Give a counterexample for any failed guarantee.

### E1-005 — A difference that tends to zero

For real $k>0$ and $c\ge0$, let $x_1,x_2$ solve

$$
kx_1+c(x_1-x_2)=100,\qquad kx_2-c(x_1-x_2)=0.
$$

At one point in parameter space $x_1=0.75$ and $x_1-x_2=0.50$. Recover $k,c$. Holding $k$ fixed, find both derivatives with respect to $c$ and the value of $c$ that halves the original difference. Can $x_1$ ever fall to $0.415$? Find its infimum and decide whether it is attained.

### E1-006 — The larger of two coordinates

Let $0\le\lambda\le1$ be real and $n\in\{0,\ldots,10\}$. Set $k=100+10n$ and $c=250-20n$. The real coordinates $x_1,x_2$ satisfy

$$
(k+c)x_1-cx_2=100\lambda,\qquad
-cx_1+(k+c)x_2=100(1-\lambda).
$$

Find $n$ minimizing $\max_{0\le\lambda\le1}\max(x_1,x_2)$. Which integers keep both coordinates at most $0.415$ for every $\lambda$? Does fixing $\lambda=1/2$ change the minimizer?

## Hint ladders

### E1-001

1. For a short increment of $t$, what happens to the weight of all the earlier terms?
2. Factor $e^{-t/10}$ out of the integral and differentiate between jumps. When is $y$ increasing?
3. Compare $y(5)$ with $y(T+5)$. The old part of the integral is multiplied by the same number on each repetition.

### E1-002

1. How much of the integral at $10n+d$ comes from $[10n,10n+d]$?
2. Substitute $u=10n+d-s$. The earlier intervals now have the same length and their left endpoints differ by ten.
3. Compare $e^{-ad}$ with the mean of $e^{-au}$ on $[0,d]$. Which is larger?

### E1-003

1. What value does the average of a straight line take on an interval?
2. Pair points at equal distances from $t-W/2$. Which part of a shifted cosine is odd about that point?
3. A zero for every $\phi$ requires the factor independent of $\phi$ to vanish. Test the resulting choices at $f=49$.

### E1-004

1. In the double integral, which points of the square $[0,W]^2$ have $u+v=r$?
2. A single average multiplies a cosine by a constant and shifts its argument. What does the next average do?
3. Subtract the tangent at the midpoint. Bound the remainder by $15$ times the squared distance and integrate it with the actual weight.

### E1-005

1. The combination involving $c$ enters with opposite signs. Which expression is independent of $c$?
2. Add the equations, then subtract them. Which denominator governs the difference?
3. Express $x_1$ as the mean plus half the difference. What happens to the mean as $c$ grows?

### E1-006

1. Express the larger coordinate in terms of the sum and the absolute difference.
2. Add and subtract the equations. For fixed $n$, which $\lambda$ maximizes the absolute difference?
3. Allow $n$ to vary continuously. After locating the turning point, compare its neighboring integers.

## Complete solutions

### E1-001

**Step 1 — SETUP.** The integrand is nonnegative and $p\le3$. Thus

$$
0\le y(t)\le3\int_0^t e^{-(t-s)/10}\,ds=30(1-e^{-t/10})<30 .
$$

The function $y$ is continuous even where $p$ jumps, since $y(t)=e^{-t/10}\int_0^t e^{s/10}p(s)\,ds$ and the integrand is bounded on every finite interval.

**Step 2 — CHOICE.** On any open interval where $p$ is constant the product rule and the fundamental theorem give

$$
\frac{d}{dt}\left(y(t)\right)=p(t)-\frac{y(t)}{10}.
$$

The bound in Step 1 makes the derivative positive wherever $p=3$ between jumps. Where $p=0$ the function decreases after the first positive interval. Thus the maximum on $[nT,(n+1)T]$ occurs at $nT+5$ for every integer $n\ge0$, including the case $T=5$.

**Step 3 — ALGEBRA.** Let $M_n=y(nT+5)$. The first maximum is

$$
M_0=3\int_0^5 e^{-(5-s)/10}\,ds=30(1-e^{-1/2})\approx11.80408.
$$

At the next maximum all earlier contributions have acquired a factor $q=e^{-T/10}$. The intervening nonzero part is a translate of the first interval. Splitting the integral at $nT+5$ therefore gives

$$
M_{n+1}=qM_n+M_0,\qquad
M_n=M_0\frac{1-q^{n+1}}{1-q}.
$$

**Step 4 — DOMAIN.** Since $0<q<1$, the maxima increase to $M=M_0/(1-q)$. At $T=10$ this is approximately $18.67378$. The upper bound must hold on every period, which is equivalent to $M\le18$ even though no finite maximum equals $M$. Hence

$$
e^{-T/10}\le1-M_0/18,\qquad T\ge-10\ln(1-M_0/18)\approx10.6648.
$$

This endpoint exceeds $5$ and is the least feasible period.

**Step 5 — ALGEBRA.** For the means integrate the derivative piecewise over a full period. The intermediate values of $y$ cancel by continuity, so

$$
\frac1T\int_{nT}^{(n+1)T}y(t)\,dt
=\frac{10}{T}\bigl(15-y((n+1)T)+y(nT)\bigr).
$$

For $n\ge1$, $y(nT)=M_{n-1}e^{-(T-5)/10}$ converges. The difference of the two endpoint values tends to zero. The limiting mean is $150/T$, or $15$ at $T=10$.

**Step 6 — CHECK.** At $T=5$ the function increases toward $30$, and the limiting mean and maximum both equal $30$. As $T\to\infty$ the maximum approaches $M_0$ while the mean vanishes. [E1-002](ENGINEERING.md#e1-002--equal-areas-over-unequal-intervals) holds the period fixed and varies the length of the nonzero interval.

### E1-002

**Step 1 — SETUP.** The unweighted area of every nonzero interval is $15$. At the upper limit $t=10n+d$, however, the weight is one, while at the start of the last interval it is $e^{-ad}$. Increasing $d$ spreads the same area over smaller weights.

**Step 2 — CHOICE.** Use $u=t-s$ to measure distance from the upper endpoint. The nonzero intervals in the new coordinate are $[10j,10j+d]$ for $j=0,\ldots,n$, up to endpoints. The integral on each reduces to a multiple of the first,

$$
\begin{aligned}
y_d(10n+d)
&=\frac{15}{d}\sum_{j=0}^n\int_{10j}^{10j+d}e^{-au}\,du\\
&=\frac{15}{d}\sum_{j=0}^n e^{-10aj}\int_0^d e^{-av}\,dv .
\end{aligned}
$$

**Step 3 — DOMAIN.** Since $a>0$, the geometric ratio lies strictly between zero and one. Summing and taking the limit gives

$$
M(d,a)=\frac{15R(d,a)}{1-e^{-10a}},\qquad
R(d,a)=\frac1d\int_0^d e^{-av}\,dv=\frac{1-e^{-ad}}{ad}.
$$

Increasing $a$ decreases $R$ and increases the denominator of $M$. Thus $a=0.09$ gives the greatest value in the specified interval. At $a=0$ each term would contribute $15$ and the limit would diverge.

**Step 4 — CALCULUS.** At fixed $a$ we can vary $d$ continuously before restricting to integers. For $0<d<10$,

$$
\frac{\partial}{\partial d}\left(R(d,a)\right)
=\frac{de^{-ad}-\int_0^d e^{-av}\,dv}{d^2}
=\frac{e^{-ad}-R(d,a)}{d}<0.
$$

The endpoint of a strictly decreasing function lies below its average. By continuity this ordering extends to $d=10$.

**Step 5 — ALGEBRA.** It suffices to compare consecutive values straddling the bound. Substitution gives

$$
\begin{array}{c|cc}
a & M(d-1,a) & M(d,a)\\ \hline
0.10 & M(5,0.10)\approx18.674 & M(6,0.10)\approx17.844\\
0.09 & M(8,0.09)\approx18.018 & M(9,0.09)\approx17.324
\end{array}
$$

The smallest choices are $6$ and $9$, respectively. The value at $8$ for the smaller $a$ would look acceptable if rounded to a whole number.

**Step 6 — CHECK.** At $d=10$ the expression reduces to $15/(10a)$, as direct integration of a constant input confirms. For height $3$ the limit becomes $3\int_0^d e^{-av}\,dv/(1-e^{-10a})$. Its derivative in $d$ is $3e^{-ad}/(1-e^{-10a})>0$. Extending an integral of a positive function and extending an average of a decreasing function have opposite effects.

**Discussion.** In [D4-006](DIFFERENTIATION_MIXED.md#d4-006--an-integral-with-two-moving-endpoints) both endpoints move. Which terms come from the moving limits?

### E1-003

**Step 1 — SETUP.** Put $m=t-W/2$. With $s=m+u$, the linear deviations on the two sides of $m$ have opposite signs,

$$
\frac1W\int_{t-W}^t F(s)\,ds
=\frac1W\int_{-W/2}^{W/2}(F(m)+bu)\,du=F(m).
$$

Holding the cosine fixed and varying $b$ forces $t-h=m$, hence $h=W/2$. This condition must hold for every slope even though a constant alone would leave $h$ undetermined.

**Step 2 — CHOICE.** The same symmetry isolates the part of the cosine that survives. Set $\psi=2\pi f m+\phi$. In $\cos(\psi+2\pi fu)$ the term $-\sin\psi\sin(2\pi fu)$ integrates to zero. Thus

$$
\begin{aligned}
B_W(t)-F(m)
&=\frac{4\cos\psi}{W}\int_0^{W/2}\cos(2\pi fu)\,du\\
&=2\cos\psi\,\frac{\sin(\pi fW)}{\pi fW}.
\end{aligned}
$$

**Step 3 — DOMAIN.** Since $\phi$ is arbitrary, $\cos\psi$ can equal one. At $f=50$ the necessary and sufficient condition for cancellation is $50W$ a positive integer. The upper bound on $h$ gives $W\le0.04$. The pairs are therefore $(0.02,0.01)$ and $(0.04,0.02)$.

**Step 4 — ALGEBRA.** At $f=50$ the difference from the value at the right endpoint is $F(t-h)-F(t)=-bh$. Its greatest magnitude is $4h$, attained with $|b|=4$. This gives $0.04$ and $0.08$, respectively.

For $f=49$ choose $\phi=-2\pi f m$ for the width being tested. The errors relative to $F(m)$ have magnitudes

$$
\frac{2|\sin(0.98\pi)|}{0.98\pi}\approx0.04079,\qquad
\frac{2|\sin(1.96\pi)|}{1.96\pi}\approx0.04071.
$$

Both exceed $0.002$. Doubling $W$ nearly doubles the small numerator as well as the denominator.

**Step 5 — CHECK.** This near equality follows exactly from $\sin(2v)=2\sin v\cos v$. Doubling the width multiplies the maximum cosine error over $\phi$ by $|\cos(\pi fW)|$, close to one here. [E1-004](ENGINEERING.md#e1-004--two-averages-with-the-same-midpoint) changes the weights while retaining the same midpoint and endpoints.

### E1-004

**Step 1 — SETUP.** Write $m=t-W$. A single average of width $2W$ treats every point equally. For the repeated average,

$$
(B_W(B_W y))(t)=\frac1{W^2}\int_0^W\int_0^W y(t-u-v)\,dv\,du .
$$

A narrow strip of the square with $u+v$ near $W$ has greater area than one of the same width near zero.

**Step 2 — CHOICE.** For fixed $u$ substitute $r=u+v$. At fixed $r$, the possible $u$ satisfy $\max(0,r-W)\le u\le\min(r,W)$. The integrand is continuous on the original square, so we can integrate in this new order. The resulting integral is $\int_0^{2W}y(t-r)w(r)\,dr$ with

$$
w(r)=\begin{cases}
r/W^2 & 0\le r\le W,\\
(2W-r)/W^2 & W<r\le2W.
\end{cases}
$$

This triangle has area one and is symmetric about $W$. Both averages reproduce affine functions at $m$.

**Step 3 — TRICK.** For $c(s)=\cos(2\pi f s+\phi)$, direct integration gives

$$
\begin{aligned}
(B_W c)(s)
&=\frac{\sin(2\pi f s+\phi)-\sin(2\pi f(s-W)+\phi)}{2\pi fW}\\
&=Hc(s-W/2),\qquad H=\frac{\sin(\pi fW)}{\pi fW}.
\end{aligned}
$$

For the second average the multiplier $H$ is constant and the shift is repeated. Thus

$$
(B_W(B_W c))(t)=H^2c(m),\qquad
(B_{2W}c)(t)=\frac{\sin(2\pi fW)}{2\pi fW}c(m).
$$

**Step 4 — DOMAIN.** For $0.98\le fW\le1.02$, use $|\sin v|\le |v|$ after subtracting $\pi$ inside the sine. Then $|H|\le0.02/0.98$. The cosine contributes at most $2(0.02/0.98)^2<0.000834$ to the repeated average. For the wider average choose $F=0$, $f=49$ and $\phi=-2\pi f m$. Its error is $2|\sin(1.96\pi)|/(1.96\pi)>0.04$, so that guarantee fails.

**Step 5 — APPROXIMATION.** Taylor's theorem bounds the error from replacing $F(m+x)$ by its tangent at $m$ by $15x^2$. The linear term vanishes by symmetry. The weighted second moment is

$$
\begin{aligned}
\int_0^{2W}(r-W)^2w(r)\,dr
&=\frac2{W^2}\int_0^W x^2(W-x)\,dx\\
&=\frac2{W^2}\left(\frac{W^4}{3}-\frac{W^4}{4}\right)=\frac{W^2}{6}.
\end{aligned}
$$

The contribution from curvature is at most $15W^2/6=0.001$. The total error is less than $0.001834$, so the repeated average meets the bound.

**Step 6 — CHECK.** For $F(s)=15(s-m)^2$ and $f=50$ the cosine cancels and the repeated average attains the curvature bound exactly. A direct uniform average gives $15W^2/3=0.002$, twice as much. In [I3-004](INTEGRATION_DOMAINS.md#i3-004--a-finite-aperture-integral-at-phase-matching) the same sine ratio arises from integrating a complex exponential.

### E1-005

**Step 1 — SETUP.** At the given point $x_2=0.75-0.50=0.25$. A small difference could mean that both coordinates are small, or that they are close to some common nonzero value. To distinguish these cases we need their sum as well.

**Step 2 — CHOICE.** Adding cancels the two terms involving $c$. Subtracting makes them reinforce one another. With $S=x_1+x_2$ and $D=x_1-x_2$,

$$
kS=100,\qquad (k+2c)D=100.
$$

The given values imply $S=1$ and $D=1/2$, so $k=100$ and $k+2c=200$. Thus the original $c$ is $50$.

**Step 3 — DOMAIN.** The coefficients $k$ and $k+2c$ are positive throughout the stated domain. Both equations have unique solutions. Inverting the sum and difference gives

$$
x_1=\frac{50}{k}+\frac{50}{k+2c},\qquad
x_2=\frac{50}{k}-\frac{50}{k+2c}.
$$

The common term remains fixed as $c$ varies.

**Step 4 — CALCULUS.** For fixed $k$ the derivatives are

$$
\frac{d}{dc}\left(x_1(c)\right)=-\frac{100}{(k+2c)^2},\qquad
\frac{d}{dc}\left(x_2(c)\right)=\frac{100}{(k+2c)^2}.
$$

At $c=0$ take right derivatives. At the original point the slopes are $-0.0025$ and $0.0025$. Their sum is zero, as required by the constant sum of the coordinates.

**Step 5 — ALGEBRA.** To halve $D$ from $1/2$ to $1/4$, double its denominator from $200$ to $400$. With $k=100$ this means $c=150$. The coordinates become $x_1=0.625$ and $x_2=0.375$.

For every finite $c\ge0$ we have $x_1=0.5+50/(100+2c)>0.5$. The second term tends to zero as $c\to\infty$. Hence $0.5$ is the unattained infimum and $0.415$ is impossible.

**Step 6 — CHECK.** Direct substitution gives $100(0.625)+150(0.25)=100$ and $100(0.375)-150(0.25)=0$. At the other extreme, $c=0$ gives $(1,0)$. In [E1-006](ENGINEERING.md#e1-006--the-larger-of-two-coordinates) both denominators change, so improving one can worsen the other.

### E1-006

**Step 1 — SETUP.** Interchanging $\lambda$ with $1-\lambda$ interchanges the coordinates. At $\lambda=1/2$ the coordinates agree. Away from that midpoint one coordinate increases at the expense of the other. To track the larger one, use

$$
\max(x_1,x_2)=\frac{x_1+x_2+|x_1-x_2|}{2}.
$$

**Step 2 — CHOICE.** Addition and subtraction isolate exactly the expressions in this identity,

$$
\begin{aligned}
k(x_1+x_2)&=100,\\
(k+2c)(x_1-x_2)&=100(2\lambda-1),\\
\max(x_1,x_2)&=\frac{50}{k}+\frac{50|2\lambda-1|}{k+2c}.
\end{aligned}
$$

For fixed $n$, the maximum occurs at either endpoint $\lambda=0,1$ since $|2\lambda-1|\le1$.

**Step 3 — DOMAIN.** Extend the formulas to real $0\le n\le10$. Both $k(n)=100+10n$ and $D(n)=k(n)+2c(n)=600-30n$ are positive, so the coordinates are unique. The function to minimize is

$$
X(n)=50\left(\frac1{k(n)}+\frac1{D(n)}\right).
$$

Increasing $n$ decreases the first term but increases the second.

**Step 4 — CALCULUS.** Compute the rates of change with respect to the continuous variable,

$$
\begin{aligned}
\frac{d}{dn}\left(X(n)\right)
&=50\left(-\frac{10}{k(n)^2}+\frac{30}{D(n)^2}\right),\\
\frac{d^2}{dn^2}\left(X(n)\right)
&=50\left(\frac{200}{k(n)^3}+\frac{1800}{D(n)^3}\right)>0.
\end{aligned}
$$

The derivative vanishes when $D(n)=\sqrt3\,k(n)$. Solving gives $n_*=(600-100\sqrt3)/(30+10\sqrt3)\approx9.01924$.

**Step 5 — ALGEBRA.** The derivative is strictly increasing, so $X$ decreases to $n_*$ and increases afterward. The only integer candidates for the minimum are $9$ and $10$. To test the bound at all smaller integers it suffices to check $8$ as well,

$$
\begin{aligned}
X(8)&=50(1/180+1/360)\approx0.416667,\\
X(9)&=50(1/190+1/330)\approx0.414673,\\
X(10)&=50(1/200+1/300)\approx0.416667.
\end{aligned}
$$

Only $9$ meets the bound. At fixed $\lambda=1/2$ the difference vanishes, so the objective is $50/k(n)$ and its minimum is $0.25$ at $n=10$.

**Step 6 — CHECK.** With $n=9$ and $\lambda=1$, the second row gives $260x_2=70x_1$. Substitution into the first gives $x_1=26000/(260^2-70^2)=26000/62700$, recovering $X(9)$. In [D3-007](DIFFERENTIATION_FIELDS.md#d3-007--a-coupled-field-response), which combination of coordinates can become unbounded as a denominator tends to zero?
