# E2 · Zeros, bounds and oscillatory integrals

## Problems

### E2-001 — Behavior near a common zero

For real $x>0$, let

$$
f(x)=\frac{\pi}{2}\left(x-\frac1x\right),\qquad
g(x)=\frac{f(x)^2}{1+f(x)^2}.
$$

Find both derivatives at $x=1$ and the first nonzero term of each function at $x=1+h$ as $h\to0$. Which value, $f(x)$ or $g(x)$, determines the sign of $x-1$?

Estimate $g(1.01)$ from its leading term. Does the exact value exceed $10^{-3}$?

### E2-002 — A movable zero on a fixed interval

Let $a=0.9$, $b=1.1$ and $0\le\eta<1$. For real $c>0$, define

$$
r(x,e,c)=\frac{\pi}{2}\left(x-\frac{1}{xc(1+e)}\right),\qquad
M(c)=\max_{\substack{a\le x\le b\\ |e|\le\eta}}
\frac{r(x,e,c)^2}{1+r(x,e,c)^2}.
$$

Find the unique minimizer of $M$. For $\eta=0.01$, compare the minimum with $M(1)$. For $\eta=0.02$, can any $c$ give $M(c)\le0.10$?

### E2-003 — Two bounds on one product

For $m\in\{1,2\}$ and real $a>0$, let $t_1,\ldots,t_m$ vary independently in $[0.95a,1.05a]$. Define

$$
P(x)=\prod_{j=1}^m(1+x^2t_j^2)^{-1/2}\qquad(x>0).
$$

Find all $a$ for which $P(1)\ge0.98$ and $P(24)\le0.10$ for every allowed choice of the $t_j$. Does $a=0.042\pi$ work? For $m=2$, find the largest $\epsilon\in[0,1)$ for which some $a$ still works if the interval is $[(1-\epsilon)a,(1+\epsilon)a]$.

### E2-004 — A coefficient that changes the feasible interval

For real $b\ge0$ and $x\ge0$, define

$$
H_b(x)=(1+bx^2+x^4)^{-1/2}.
$$

Find all $a>0$ with $H_b(a)\ge0.98$ and $H_b(24a)\le0.10$ for $b=2$ and $b=7$. Find the largest $b$ for which any such $a$ exists. How does the change from $2$ to $7$ affect $1-H_b(x)$ near zero?

### E2-005 — A small difference at large arguments

For real $u$, define

$$
V(u)=\int_0^1\frac{s}{\sqrt{s^2+u^2}}\,ds.
$$

Evaluate $V$, interpreting the integral at $u=0$ by a limit at its lower endpoint. Is $V$ differentiable at zero? Find a form that avoids subtracting nearly equal numbers for large $|u|$.

For $u>0$ find the exact range on which $1/(2u)$ approximates $V(u)$ with relative error at most $0.01$, measured against $V(u)$.

### E2-006 — An integral and two orders of limits

For $u>0$ and $0\le s\le1$, let $K(s,u)=us/(s^2+u^2)^{3/2}$. For positive integers $N$, define

$$
F(u)=\int_0^1 K(s,u)\,ds,\qquad
F_N(u)=\frac1N\sum_{j=0}^{N-1}K\left(\frac{j+1/2}{N},u\right).
$$

Compute both iterated limits of $F_N(u)$ as $N\to\infty$ and $u\downarrow0$. At $u=0.001$ compare $F_{100}(u)$ with $F(u)$. Find $b$ such that $[0,b]$ contributes $90$ percent of the integral. How could one partition $[0,1]$ into $N$ intervals of equal contribution?

### E2-007 — The length of an average

For real $t$ and positive integer $N$, define

$$
D_N(t)=\frac1N\sum_{n=0}^{N-1} e^{2\pi\mathrm{i}nt},
\qquad e^{\mathrm{i}v}=\cos v+\mathrm{i}\sin v.
$$

Here $\mathrm{i}^2=-1$ and $|z|$ is the length of the vector representing $z$ in the complex plane. Find the largest $N\in\{16,32,64,128\}$ such that $|D_N(t)|\ge0.95$ for every $|t|\le1/256$. Where does the minimum occur? Determine the direction of the complex average on this interval and find $D_{256}(1/256)$.

### E2-008 — Unequal weights on a circle

For real $x$ and $0\le t\le1$, set $u_n=2\pi n/32$, $w_n(t)=1-t\cos u_n$ and

$$
W(x,t)=\frac1{32}\sum_{n=0}^{31} w_n(t)e^{\mathrm{i}xu_n},
\qquad e^{\mathrm{i}v}=\cos v+\mathrm{i}\sin v.
$$

Find $W(0,t)$ and $W(1,t)$. Minimize $|W(9/4,t)|$ over $t$. Is there any $t$ for which both $|W(1,t)|$ and $|W(9/4,t)|$ are at most $0.03$? How does the mean of the squared weights vary with $t$?

### E2-009 — Two approximations to a constant

For $0\le x\le2\pi$, a fixed real $s$ and $a\ge0$, set

$$
p(x)=s+2a\sin x+\cos x,\qquad
q(x)=s+4a\sin x+\cos(2x).
$$

Minimize the following integral over real $w$,

$$
J(w)=\frac1\pi\int_0^{2\pi}\bigl(wp(x)+(1-w)q(x)-s\bigr)^2\,dx.
$$

When is the coefficient of $q$ negative? Repeat with $0\le w\le1$. At $a=1$, compare both minima with the value obtained by canceling the sine term exactly.

### E2-010 — The same points in a different order

Partition the integers $0,\ldots,63$ into nonempty sets $S,R$ of sizes $n$ and $64-n$. Define

$$
V(n)=\frac9n+\frac1{64-n},\qquad
L(f)=\frac1n\sum_{j\in S}f(j)-\frac1{64-n}\sum_{j\in R}f(j).
$$

Minimize $V$. With the minimizing sizes, evaluate $L(f)$ for $S=\{0,\ldots,n-1\}$ and $f(x)=b+dx$. Then choose a partition making $L(f)=0$ for every real $b,d$, with exactly one element of $R$ in each block $\{4k,\ldots,4k+3\}$. Does this cancellation extend to $f(x)=x^2$ for your partition?

### E2-011 — One bound and a changing exponent

For real $z$ and positive integer $m$, let

$$
Q(z)=\frac1{\sqrt{2\pi}}\int_z^\infty e^{-u^2/2}\,du,
\qquad A_m(z)=1-(1-Q(z))^m .
$$

Maximize $Q(z-5)$ subject to $A_m(z)\le0.01$. Find the maximizing $z$ and maximum to four decimal places for $m=1$ and $100$. If $z$ is kept at the first optimum, find the smallest $m$ for which $A_m(z)>1/2$.

You may use $\int_{-\infty}^{\infty}e^{-u^2/2}\,du=\sqrt{2\pi}$ and numerical integration.

### E2-012 — A moving lower limit in a repeated integral

For $B>0$ and $y\ge0$, let

$$
R_B(y)=\int_{\sqrt y}^{\infty}\frac{2r}{B}e^{-r^2/B}\,dr.
$$

For an integer $m\ge1$ and real $P,k>0$, define

$$
I_m(k;B,P)=
\int_{[0,\infty)^m}
R_B\left(\frac{k}{m}\sum_{j=1}^m x_j\right)
\prod_{j=1}^{m}\frac{e^{-x_j/P}}{P}\,dx_1\cdots dx_m .
$$

Find $k_m$ so that $I_m(k_m;P,P)=0.01$ for every $P>0$. Determine whether $k_m$ increases or decreases with $m$ and find its limit. Evaluate $I_{16}(k_{16};10P,P)$ and compare it with the limit of $I_m(k_m;10P,P)$.

## Hint ladders

### E2-001

1. What happens to each function when $x$ is replaced by $1/x$?
2. Write $x-1/x$ as a single fraction. How many factors of $x-1$ survive in each function?
3. Compute $f(1+h)/h$ and $g(1+h)/h^2$ before taking limits. What does the denominator of $g$ approach?

### E2-002

1. Is a negative value of $r$ with large magnitude harmless?
2. Hold two inputs fixed and vary the third. Which corners give the smallest and largest signed values?
3. As $c$ increases, the lower endpoint moves up and so does the upper endpoint. When does changing $c$ cease to help?

### E2-003

1. Which inequality becomes harder when one factor increases?
2. The factors are positive. Find the two opposite corners that must pass, even if they never occur together.
3. First bound the common value $t$ at a corner. How much can the interval around $a$ widen before its two ends touch the bounds?

### E2-004

1. First locate the positive crossing of a fixed level. Are there ever two such crossings?
2. Set $y=a^2$. The two conditions impose opposite bounds on $by+y^2$ and $576by+576^2y^2$.
3. At a fixed $y$, maximize $b$ subject to the first inequality. Substitute that value into the second to bound $y$ from below.

### E2-005

1. At the lower endpoint the square root is $\sqrt{u^2}$. Which sign does it have when $u<0$?
2. Multiply the difference of the two square roots by their sum. What is left in the numerator?
3. Use the reciprocal form to divide the approximation by the exact value. Determine the sign of the error before squaring.

### E2-006

1. Does any midpoint of a fixed partition move toward zero as $u$ decreases?
2. Evaluate the integral from $0$ to a variable endpoint $b$. Which ratio of $b$ and $u$ determines its value?
3. Invert the accumulated integral as a function of $b$. Which accumulated values should the new endpoints have?

### E2-007

1. Each term lies on the unit circle. Which line pairs the first and last terms by reflection?
2. Rotate the sum through the negative of the middle angle. The imaginary parts cancel. How large can any remaining angle be?
3. Differentiate each cosine in the rotated sum to locate the minimum. A finite geometric sum then gives the four values.

### E2-008

1. Multiplying by $\cos u_n$ introduces two sums with arguments one unit apart from $x$.
2. At fixed $x$ the complex value has the form $A-tB$. Which point on this line segment lies closest to the origin?
3. Differentiate the squared distance. To test the two bounds together, use the bound at $1$ to restrict $t$ first.

### E2-009

1. The two coefficients add to one. What happens to the constant and to the sine term?
2. Integrate the products of distinct trigonometric terms over a full period. Which terms survive?
3. Locate the minimum of the resulting quadratic before imposing the interval restriction. At what $a$ does it pass an endpoint?

### E2-010

1. Vary the sizes first. How much does each reciprocal change when $n$ increases?
2. For affine $f$ the average of the values is the value at the average index. Where is the center of all 64 indices?
3. Pair $j$ with $63-j$. Try $4k+1$ in each of the first eight blocks and reflect those choices.

### E2-011

1. How does moving the lower limit change the area under a positive curve?
2. For which $z$ does the constraint first become feasible? Solve the equality for $Q(z)$ before trying to find $z$.
3. Use symmetry to integrate from zero. When comparing powers of $0.99$ with $1/2$, check the sign of the logarithm you divide by.

### E2-012

1. Use $r^2/B$ as a variable. What happens to the square root at the lower limit?
2. An exponential of a sum is a product. How many different one-dimensional integrals must you evaluate?
3. Write $k_m$ as a difference quotient for an exponential at zero. How does the slope of a secant change along a strictly convex graph?

## Complete solutions

### E2-001

**Step 1 — SETUP.** Both values vanish at $1$. For $x>0$ the factorization

$$
f(x)=\frac{\pi}{2}(x-1)\frac{x+1}{x}
$$

shows that $f(x)$ has the sign of $x-1$. By contrast, $f(1/x)=-f(x)$ and $g(1/x)=g(x)$. Every $x>1$ has a partner on the other side of $1$ with exactly the same value of $g$.

**Step 2 — CHOICE.** A square turns a linear change into a quadratic one unless division cancels a factor. Here the denominator tends to one. Tracking the factor $x-1$ should therefore give both orders without a second differentiation.

**Step 3 — ALGEBRA.** The chain and quotient rules give

$$
\begin{aligned}
\frac{d}{dx}\left(f(x)\right)&=\frac{\pi}{2}(1+x^{-2}),\\
\frac{d}{dx}\left(g(x)\right)
&=\frac{2f(x)(1+f(x)^2)-2f(x)^3}{(1+f(x)^2)^2}
\frac{d}{dx}\left(f(x)\right)\\
&=\frac{2f(x)}{(1+f(x)^2)^2}\frac{d}{dx}\left(f(x)\right).
\end{aligned}
$$

The slopes at $1$ are $\pi$ and $0$, respectively.

**Step 4 — TRICK.** Substituting $1+h$ in the factorization isolates the error in the tangent approximation,

$$
f(1+h)=\pi h\frac{2+h}{2(1+h)}
=\pi h-\frac{\pi h^2}{2(1+h)}.
$$

For $|h|<1/2$ the last denominator stays away from zero. Thus $f(1+h)=\pi h+O(h^2)$. Writing $y=f(1+h)^2$ gives

$$
y=\pi^2 h^2+O(h^3),\qquad
g(1+h)=y-\frac{y^2}{1+y}=\pi^2h^2+O(h^3).
$$

**Step 5 — DOMAIN.** Equal leading terms at $h$ and $-h$ alone would not prove a loss of sign information. The exact symmetry pairs $1+h$ with $1/(1+h)$, which generally differs from $1-h$.

**Step 6 — CHECK.** At $h=0.01$ the leading estimate is $\pi^2/10^4\approx0.00098696$. The gap to the proposed bound is small, so use the exact expression. With $v=201\pi/20200$,

$$
g(1.01)=\frac{v^2}{1+v^2}\approx0.00097626<10^{-3}.
$$

In fact $0<v<\pi/100$, so $g(1.01)<v^2<\pi^2/10^4<10^{-3}$ even without rounding. In [E2-002](ELECTRICAL_ENGINEERING.md#e2-002--a-movable-zero-on-a-fixed-interval) the zero can move. Where should it go to keep both ends of an interval small?

### E2-002

**Step 1 — SETUP.** For fixed $c$ the domain of $(x,e)$ is compact and every denominator is positive. A maximum exists. Since

$$
\frac{d}{dz}\left(\frac{z}{1+z}\right)=\frac{1}{(1+z)^2}>0\qquad(z\ge0),
$$

minimizing the largest fraction is equivalent to minimizing the largest $|r|$.

**Step 2 — CHOICE.** Work with the signed function first. Squaring hides the order of the values on opposite sides of the zero. Write $q=2r/\pi$. With the other variables fixed,

$$
\begin{aligned}
\frac{\partial}{\partial x}\left(q(x,e,c)\right)&=1+\frac{1}{x^2c(1+e)},\\
\frac{\partial}{\partial e}\left(q(x,e,c)\right)&=\frac{1}{xc(1+e)^2},\qquad
\frac{\partial}{\partial c}\left(q(x,e,c)\right)=\frac{1}{xc^2(1+e)}.
\end{aligned}
$$

All three are positive. The range of $q$ runs from $L(c)=a-1/[ac(1-\eta)]$ to $U(c)=b-1/[bc(1+\eta)]$.

**Step 3 — DOMAIN.** The largest absolute value is $\max(-L(c),U(c))$, even if both endpoints have the same sign. As $c$ increases from zero to infinity, $-L$ decreases from $+\infty$ to $-a$ and $U$ increases from $-\infty$ to $b$. Before their unique crossing the maximum decreases. After it the maximum increases.

**Step 4 — ALGEBRA.** At the crossing $L(c)+U(c)=0$. Hence

$$
\begin{aligned}
(a+b)c&=\frac{1}{a(1-\eta)}+\frac{1}{b(1+\eta)},\\
c_*&=\frac{b(1+\eta)+a(1-\eta)}{ab(a+b)(1-\eta^2)}.
\end{aligned}
$$

Put $m=(\pi/2)\max(-L,U)$. Evaluating $M=m^2/(1+m^2)$ before rounding gives

$$
\begin{array}{c|ccc}
\eta & c & m & M(c)\\ \hline
0.01 & 1 & 0.34924 & 0.10871\\
0.01 & 1.011212 & 0.32969 & 0.09804\\
0.02 & 1.012526 & 0.34520 & 0.10647
\end{array}
$$

The bound requires $9m^2\le1$. It is attainable at the smaller $\eta$ and impossible at the larger one.

**Step 5 — CHECK.** At $\eta=0$, $c_*=1/(ab)$. The signed endpoint values of $q$ reduce to $a-b$ and $b-a$. Its zero is at $\sqrt{ab}$, which explains why putting the zero at the arithmetic midpoint need not minimize the maximum.

### E2-003

**Step 1 — SETUP.** For fixed $x>0$ write $p(t)=(1+x^2t^2)^{-1/2}$. The derivative

$$
\frac{d}{dt}\left(p(t)\right)=-\frac{x^2t}{(1+x^2t^2)^{3/2}}
$$

is negative for $t>0$. Every other factor stays positive when one $t_j$ varies, so the product decreases in each coordinate.

**Step 2 — CHOICE.** The lower bound at $1$ is hardest at the largest $t_j$. The upper bound at $24$ is hardest at the smallest. Checking both corners is necessary because each is allowed, and sufficient because they bound all intermediate choices.

**Step 3 — ALGEBRA.** With all coordinates equal to $t$, solve the level equation for $0<G<1$,

$$
(1+x^2t^2)^{-m/2}=G
\quad\Longleftrightarrow\quad
t=\frac{\sqrt{G^{-2/m}-1}}{x}.
$$

Thus the lower and upper limits on the coordinates are

$$
L_m=\frac{\sqrt{0.10^{-2/m}-1}}{24},\qquad
U_m=\sqrt{0.98^{-2/m}-1}.
$$

We need $0.95a\ge L_m$ and $1.05a\le U_m$. The resulting endpoints are

$$
\begin{array}{c|cc}
m & L_m/0.95 & U_m/1.05\\ \hline
1&0.436398&0.193389\\
2&0.131579&0.136054
\end{array}
$$

The first interval is empty. For $m=2$, $L_2=1/8$ and $U_2=1/7$. The exact interval is $[5/38,20/147]$ and contains $0.042\pi\approx0.131947$.

**Step 4 — DOMAIN.** For $0\le\epsilon<1$ both scale factors are positive. The two bounds on $a$ meet when

$$
\frac{L_2}{1-\epsilon}=\frac{U_2}{1+\epsilon},
\qquad \epsilon=\frac{U_2-L_2}{U_2+L_2}=\frac1{15}.
$$

Any larger $\epsilon$ raises the lower endpoint and lowers the upper one, leaving no solution.

**Step 5 — CHECK.** At equality $a=(L_2+U_2)/2=15/112$. The extreme coordinates are exactly $1/8$ and $1/7$. Substitution gives $1/(1+3^2)=0.10$ and $1/(1+1/49)=0.98$. [E2-004](ELECTRICAL_ENGINEERING.md#e2-004--a-coefficient-that-changes-the-feasible-interval) changes a single coefficient in the squared denominator.

### E2-004

**Step 1 — SETUP.** All the curves start at one with slope zero. For $x>0$,

$$
\frac{d}{dx}\left(H_b(x)\right)
=-\frac{bx+2x^3}{(1+bx^2+x^4)^{3/2}}<0.
$$

Each curve decreases to zero, so it takes each value $G\in(0,1)$ once.

**Step 2 — ALGEBRA.** Setting $v=x^2$ gives $v^2+bv=G^{-2}-1$. The positive solution and the admissible interval are

$$
v_b(G)=\frac{\sqrt{b^2+4(G^{-2}-1)}-b}{2},
\qquad
\frac{\sqrt{v_b(0.10)}}{24}\le a\le\sqrt{v_b(0.98)}.
$$

For $b=2$, $H_2(x)=1/(1+x^2)$ gives $1/8\le a\le1/7$. For $b=7$ the lower endpoint is about $0.11061$ and the upper is $0.07672$. No $a$ qualifies.

**Step 3 — CHOICE.** Increasing $b$ makes the first inequality harder and the second easier. To see how far $b$ can increase, fix $y=a^2$ and spend the entire allowance from the first inequality. If even this value fails the second, no smaller $b$ can help at that $y$.

**Step 4 — ALGEBRA.** Put $A=0.98^{-2}-1$ and $k=24^2$. The two inequalities become

$$
by+y^2\le A,\qquad kby+k^2y^2\ge99.
$$

The largest permitted coefficient at $y$ is $B(y)=A/y-y$. Substitution gives

$$
kA+k(k-1)y^2\ge99,\qquad
y\ge y_*=\sqrt{\frac{99-kA}{k(k-1)}}.
$$

**Step 5 — DOMAIN.** Here $99>kA$ and $0<y_*<\sqrt A$. On $0<y\le\sqrt A$ the derivative of $B$ is $-A/y^2-1<0$. Larger $y$ would force $b<0$. Thus $b_{\max}=B(y_*)\approx2.72042$, attained at $a=\sqrt{y_*}\approx0.12277$ where both constraints are equalities.

**Step 6 — CHECK.** The expansion $(1+z)^{-1/2}=1-z/2+O(z^2)$ gives $1-H_b(x)=bx^2/2+O(x^4)$ for fixed $b$. Changing $2$ to $7$ multiplies the leading loss by $3.5$ despite the identical slopes. At $b=0$ the first nonzero term is $x^4/2$.

### E2-005

**Step 1 — SETUP.** At $u=0$ the integrand equals one for $s>0$. The integral from $\delta$ to $1$ is $1-\delta$, so $V(0)=1$. For fixed $u\ne0$,

$$
\frac{\partial}{\partial s}\left(\sqrt{s^2+u^2}\right)=\frac{s}{\sqrt{s^2+u^2}}.
$$

Evaluation at both endpoints gives $V(u)=\sqrt{1+u^2}-|u|$. This also gives the value just found at zero.

**Step 2 — DOMAIN.** The integrand is even in $u$, but symmetry at a point does not guarantee a horizontal tangent. For $h\ne0$,

$$
\frac{V(h)-V(0)}{h}
=\frac{\sqrt{1+h^2}-1}{h}-\frac{|h|}{h}
=\frac{h}{\sqrt{1+h^2}+1}-\frac{|h|}{h}.
$$

The limits from the left and right are $1$ and $-1$. The function is continuous with a corner at zero.

**Step 3 — CHOICE.** For large $|u|$, both terms in the difference are close to $|u|$, while the answer is small. Their sum is easy to evaluate accurately. Their product as conjugate factors is exactly one.

**Step 4 — TRICK.** Rationalizing and then dividing by $|u|$ gives

$$
V(u)=\frac{1}{\sqrt{1+u^2}+|u|}
=\frac{1/|u|}{\sqrt{1+1/u^2}+1}\qquad(u\ne0).
$$

The first reciprocal also holds at zero. The last form shows why $1/(2u)$ is plausible for large positive $u$.

**Step 5 — ALGEBRA.** For $u>0$ the approximation is always high. Its relative error is

$$
E(u)=\frac{1}{2uV(u)}-1=\frac{\sqrt{1+u^{-2}}-1}{2}.
$$

Both sides of $\sqrt{1+u^{-2}}\le1.02$ are positive. Squaring gives $u^{-2}\le0.0404$, hence $u\ge50/\sqrt{101}\approx4.97519$.

**Step 6 — CHECK.** At $u=4$ the error is about $0.01539$, while at $u=5$ it is $0.009902$. At the other end, differentiating the integrand at $u=0$ for each $s>0$ would give zero. [E2-006](ELECTRICAL_ENGINEERING.md#e2-006--an-integral-and-two-orders-of-limits) locates the contribution that this procedure misses.

### E2-006

**Step 1 — SETUP.** At each fixed $s>0$ the numerator tends to zero and the denominator tends to $s^3$. Also $K(0,u)=0$. Yet $K(u,u)=1/(2^{3/2}u)$ for $0<u\le1$. A narrowing region near zero can retain area even though every fixed point loses height.

**Step 2 — CHOICE.** Keep the upper endpoint variable. This gives the full integral and also measures how much lies in that shrinking region. At fixed $u>0$,

$$
\begin{aligned}
\frac{\partial}{\partial s}\left(\frac{-u}{\sqrt{s^2+u^2}}\right)
&=\frac{us}{(s^2+u^2)^{3/2}},\\
J(b,u)=\int_0^b K(s,u)\,ds
&=1-\frac{u}{\sqrt{b^2+u^2}},\\
F(u)=J(1,u)&=1-\frac{u}{\sqrt{1+u^2}}.
\end{aligned}
$$

**Step 3 — DOMAIN.** With $N$ fixed, every midpoint is positive and the sum is finite. With $u>0$ fixed, the integrand is continuous on $[0,1]$ and the midpoint sums converge. These facts give different answers,

$$
\lim_{N\to\infty}\lim_{u\downarrow0}F_N(u)=0,\qquad
\lim_{u\downarrow0}\lim_{N\to\infty}F_N(u)=\lim_{u\downarrow0}F(u)=1.
$$

**Step 4 — ALGEBRA.** In the midpoint formula multiply numerator and denominator inside the sum by $N^3$ and absorb the outside $1/N$. At $Nu=0.1$,

$$
F_{100}(0.001)=\sum_{j=0}^{99}
\frac{0.1(j+1/2)}{((j+1/2)^2+0.01)^{3/2}}\approx0.469276.
$$

The exact integral is about $0.999000$. The first interval alone contains $J(0.01,0.001)=1-1/\sqrt{101}\approx0.90050$. Its midpoint lies five times as far from zero as $u$.

**Step 5 — ALGEBRA.** For $0\le q\le F(u)<1$ solve $J(b,u)=q$. Both sides of $u/\sqrt{b^2+u^2}=1-q$ are positive, giving

$$
b(q)=u\sqrt{(1-q)^{-2}-1}.
$$

At $q=0.9F(u)$ this is about $0.00986$. Choose $b_j=b(jF(u)/N)$ for $j=0,\ldots,N$.

**Step 6 — CHECK.** The endpoints are $b_0=0$ and $b_N=1$. The integral between neighbors equals $J(b_j,u)-J(b_{j-1},u)=F(u)/N$. As $u$ decreases the interior endpoints move toward zero with the area they track.

### E2-007

**Step 1 — SETUP.** At $t=0$ the terms all equal one. As $t$ increases they spread around the unit circle. Their individual lengths stay fixed, so the loss of length in the average comes entirely from their differing directions.

**Step 2 — CHOICE.** Pair indices $n$ and $N-1-n$. Their angles average to $\alpha=\pi(N-1)t$, independent of the pair. Rotating by $-\alpha$ gives

$$
e^{-\mathrm{i}\alpha}D_N(t)=\frac1N\sum_{n=0}^{N-1}\cos(a_nt),
\qquad a_n=2\pi\left(n-\frac{N-1}{2}\right).
$$

The two sines in each pair cancel because their arguments have opposite signs.

**Step 3 — DOMAIN.** For the four candidates $|a_nt|\le127\pi/256<\pi/2$. Every cosine is positive. The real sum therefore equals $|D_N(t)|$, and the direction of $D_N(t)$ is $\alpha$ modulo $2\pi$. This argument for taking the magnitude requires the sign check.

**Step 4 — CALCULUS.** The sum is even. For $0<t\le1/256$,

$$
\frac{d}{dt}\left(|D_N(t)|\right)
=-\frac1N\sum_{n=0}^{N-1} a_n\sin(a_nt)<0.
$$

The sine has the sign of its argument, and some $a_n$ are nonzero. The two endpoints are the only minima.

**Step 5 — TRICK.** For $r=e^{2\pi\mathrm{i}t}\ne1$, multiplying the sum by $1-r$ cancels all interior terms. Using $1-e^{2\mathrm{i}v}=-2\mathrm{i}e^{\mathrm{i}v}\sin v$ gives

$$
D_N(t)=\frac{1-r^N}{N(1-r)}
=e^{\mathrm{i}\alpha}\frac{\sin(\pi Nt)}{N\sin(\pi t)}.
$$

At integer $t$ use the original sum, which is one. Substituting $t=1/256$ gives

$$
\begin{array}{c|cccc}
N&16&32&64&128\\ \hline
|D_N(1/256)|&0.99361&0.97452&0.90034&0.63664
\end{array}
$$

The largest allowed choice is $32$.

**Step 6 — CHECK.** With $N=256$ at the same endpoint, the terms form a full regular polygon. Terms $128$ indices apart cancel exactly. This gives zero, as does the sine numerator. In [E2-008](ELECTRICAL_ENGINEERING.md#e2-008--unequal-weights-on-a-circle) unequal weights change which sums vanish.

### E2-008

**Step 1 — SETUP.** Write $D(x)=W(x,0)$. For $x$ not a multiple of $32$, a finite geometric sum gives

$$
D(x)=\frac{1-e^{2\pi\mathrm{i}x}}{32(1-e^{2\pi\mathrm{i}x/32})}.
$$

For integer multiples of $32$ every term is one. At all other integers the numerator vanishes and $D$ is zero.

**Step 2 — TRICK.** Use $2\cos u=e^{\mathrm{i}u}+e^{-\mathrm{i}u}$ before summing. Then

$$
W(x,t)=D(x)-\frac{t}{2}(D(x-1)+D(x+1)).
$$

This gives $W(0,t)=1$ and $W(1,t)=-t/2$. One shifted term at $x=1$ has become constant.

**Step 3 — CHOICE.** At $x=9/4$ write $W=A-tB$ with $A=D(9/4)$ and $B=(D(5/4)+D(13/4))/2$. A real change in $t$ moves the point along a straight line in the complex plane. Squaring the distance to zero preserves its ordering and makes it a quadratic.

**Step 4 — ALGEBRA.** For $z=a+\mathrm{i}b$ with real $a,b$, the conjugate $\overline z=a-\mathrm{i}b$ gives $z\overline z=a^2+b^2$. Apply this to $S(t)=|A-tB|^2$. The two cross terms add to twice a real part,

$$
\begin{aligned}
S(t)&=(A-tB)(\overline A-t\overline B)\\
&=|A|^2-2t\operatorname{Re}(A\overline B)+t^2|B|^2,\\
\frac{d}{dt}\left(S(t)\right)&=2t|B|^2-2\operatorname{Re}(A\overline B).
\end{aligned}
$$

The geometric formula gives $A\approx0.085206+0.053956\mathrm{i}$ and $B\approx0.102616+0.071366\mathrm{i}$. Since $|B|^2>0$, the unique unconstrained minimum occurs at

$$
t_*=\frac{\operatorname{Re}(A\overline B)}{|B|^2}\approx0.80612.
$$

It lies in $[0,1]$. Substitution gives a minimum length of about $0.004353$, compared with $0.10085$ at $0$ and $0.02462$ at $1$.

**Step 5 — DOMAIN.** Requiring $|W(1,t)|\le0.03$ forces $t\le0.06$. The reverse triangle inequality now gives $|A-tB|\ge |A|-0.06|B|>0.093$. The two bounds cannot hold together.

**Step 6 — CHECK.** Since $\cos^2 u=(1+\cos(2u))/2$ and the averages of $\cos u_n$ and $\cos(2u_n)$ vanish,

$$
\frac1{32}\sum_{n=0}^{31}w_n(t)^2
=1+\frac{t^2}{2}.
$$

The mean weight stays at one. Its mean square increases to $3/2$, reaching about $1.325$ at the minimizing $t_*$.

### E2-009

**Step 1 — SETUP.** The constant cancels for all $w$. The remaining error is

$$
E(x,w)=2a(2-w)\sin x+w\cos x+(1-w)\cos(2x).
$$

Taking $w>1$ reduces the shared sine term until $w=2$, but increases the magnitudes of both cosine coefficients. The best choice depends on the size of the shared term.

**Step 2 — CHOICE.** To compare the terms, integrate their products before optimizing. Products of distinct terms have zero integral here. For instance,

$$
2\cos x\cos(2x)=\cos x+\cos(3x),
\qquad
2\sin x\cos(2x)=\sin(3x)-\sin x .
$$

Also $2\sin x\cos x=\sin(2x)$. Each right side integrates to zero on $[0,2\pi]$. The squares each integrate to $\pi$ by the double-angle identities.

**Step 3 — ALGEBRA.** It follows that

$$
\begin{aligned}
J(w)&=4a^2(2-w)^2+w^2+(1-w)^2,\\
\frac{d}{dw}\left(J(w)\right)&=(8a^2+4)w-(16a^2+2),\\
w_*&=\frac{8a^2+1}{4a^2+2}.
\end{aligned}
$$

The slope of the derivative is positive. Completing the square gives $J(w)=J(w_*)+(4a^2+2)(w-w_*)^2$, where

$$
J(w_*)=16a^2+1-\frac{(8a^2+1)^2}{4a^2+2}
=\frac{20a^2+1}{4a^2+2}.
$$

**Step 4 — DOMAIN.** Since $w_*>0$, the only possible violation is at the upper endpoint. The coefficient $1-w_*$ is negative exactly when $4a^2>1$, or $a>1/2$. The restricted minimizer is $w_*$ for $a\le1/2$ and $1$ otherwise, with value $J(1)=4a^2+1$ in the latter case.

**Step 5 — CHECK.** At $a=1$ the unrestricted choice $w_*=3/2$ gives $J=3.5$. Using only $p$ gives $5$. Exact sine cancellation at $w=2$ also gives $5$, entirely from the cosines. At $a=0$ the two cosines have equal weight at the minimum, as symmetry predicts. [E2-010](ELECTRICAL_ENGINEERING.md#e2-010--the-same-points-in-a-different-order) asks what an average can cancel when the evaluation points are free to move.

### E2-010

**Step 1 — SETUP.** The cost $V$ depends only on the two sizes. Reordering indices leaves it unchanged. By contrast, $L$ compares values on the two sets, so a permutation may change it even at the same cost.

**Step 2 — CHOICE.** Extend the formula for $V$ to real $0<x<64$. Giving another point to $S$ lowers the first term and raises the second. Balance these rates,

$$
\begin{aligned}
\frac{d}{dx}\left(V(x)\right)&=-\frac9{x^2}+\frac1{(64-x)^2},\\
\frac{d^2}{dx^2}\left(V(x)\right)&=\frac{18}{x^3}+\frac2{(64-x)^3}>0.
\end{aligned}
$$

Both denominators of $3/x=1/(64-x)$ are positive. Solving gives $x=48$, already an allowed integer. The unique minimum is $9/48+1/16=1/4$.

**Step 3 — ALGEBRA.** Let $\mu_S,\mu_R$ denote the two mean indices. Linearity gives $L(f)=d(\mu_S-\mu_R)$ for the affine function. For consecutive groups,

$$
\mu_S=\frac{0+47}{2}=23.5,\qquad
\mu_R=\frac{48+63}{2}=55.5,
\qquad L(f)=-32d .
$$

To cancel every slope, both means must equal the overall mean $31.5$.

**Step 4 — TRICK.** Every reflected pair $\{j,63-j\}$ has that mean. Take

$$
R=\bigcup_{k=0}^{7}\{4k+1,62-4k\}
$$

and put the remaining pairs in $S$. The first eight blocks contribute their second element and the last eight their third. The sizes are $16$ and $48$, and both means are $31.5$.

**Step 5 — DOMAIN.** Reflection cancels the odd part around the midpoint. A square also contains an even part. For $f(x)=x^2$, the mean square in $R$ is

$$
\frac1{16}\sum_{k=0}^{7}\bigl((4k+1)^2+(62-4k)^2\bigr)
=\frac{32(140)-488(28)+3845(8)}{16}=1348.5 .
$$

**Step 6 — CHECK.** The overall mean square is $63\cdot127/6=1333.5$. Since $R$ contains one quarter of the points, the mean square in $S$ is $(4(1333.5)-1348.5)/3=1328.5$. Thus $L(f)=-20$. Matching the first moments left the second moments free.

### E2-011

**Step 1 — SETUP.** Write $\phi(u)=e^{-u^2/2}/\sqrt{2\pi}$. The integrand is strictly positive with total integral one. Thus $0<Q(z)<1$, with limits one at $-\infty$ and zero at $+\infty$. Symmetry gives $Q(0)=1/2$.

**Step 2 — CHOICE.** Moving the lower limit to the right removes area from both tails. By the fundamental theorem of calculus,

$$
\begin{aligned}
\frac{d}{dz}\left(Q(z-5)\right)&=-\phi(z-5)<0,\\
\frac{d}{dz}\left(A_m(z)\right)&=-m(1-Q(z))^{m-1}\phi(z)<0 .
\end{aligned}
$$

The constraint becomes easier while the quantity to maximize decreases. Choose the smallest feasible $z$.

**Step 3 — DOMAIN.** The continuous function $A_m$ decreases from one to zero. The feasible interval is therefore $[z_m,\infty)$, where $z_m$ is the unique solution of

$$
(1-Q(z_m))^m=0.99,\qquad Q(z_m)=p_m=1-0.99^{1/m}.
$$

The positive root is forced by $0<1-Q<1$. The maximum is $Q(z_m-5)$.

**Step 4 — ALGEBRA.** Evaluate $Q(v)=1/2-\int_0^v\phi(u)\,du$ using a signed integral. For both cases $Q(0)>p_m$ and $Q(5)\approx2.87\times10^{-7}<p_m$. Bisect $[0,5]$. If the midpoint value of $Q$ exceeds $p_m$, retain the right half. Otherwise retain the left half. After 24 halvings the width is below $3\times10^{-7}$. Numerical integration gives

$$
\begin{array}{c|ccc}
m & p_m & z_m & Q(z_m-5)\\ \hline
1 & 0.01 & 2.326348 & 0.99624849\\
100 & 0.000100498 & 3.717761 & 0.90012066
\end{array}
$$

Using unrounded arguments, the requested pairs are $(2.3263,0.9962)$ and $(3.7178,0.9001)$.

**Step 5 — CHECK.** At the first optimum $A_m(z_1)=1-0.99^m$. Exceeding $1/2$ requires $m>\ln(1/2)/\ln(0.99)\approx68.968$ because the denominator is negative. The first integer is $69$. At $100$ the value is about $0.6340$. In [E2-012](ELECTRICAL_ENGINEERING.md#e2-012--a-moving-lower-limit-in-a-repeated-integral) the exponent also changes the base.

### E2-012

**Step 1 — SETUP.** The factor $2r/B$ is the derivative of $r^2/B$. With $v=r^2/B$,

$$
R_B(y)=\int_{y/B}^\infty e^{-v}\,dv=e^{-y/B}.
$$

At $y=0$ the value is one. For $y>0$ it decreases as the lower limit moves to the right.

**Step 2 — CHOICE.** After substitution, the only coupling between the $x_j$ occurs through an exponential of their sum. Factor that exponential before choosing any integration order,

$$
\exp\left(-\frac{k}{mB}\sum_{j=1}^m x_j\right)
=\prod_{j=1}^m\exp\left(-\frac{kx_j}{mB}\right).
$$

**Step 3 — DOMAIN.** On a finite cube $[0,L]^m$ the integrand is continuous and separates into identical factors. Integrate one variable at a time, then let $L$ increase to infinity. Nonnegativity makes the cube integrals increase to the integral over the whole region. Each factor has a positive decay rate $\lambda=1/P+k/(mB)$.

**Step 4 — ALGEBRA.** The finite factor is $(1-e^{-\lambda L})/(P\lambda)$. Consequently

$$
I_m(k;B,P)=\left(\frac{1}{P\lambda}\right)^m
=\left(1+\frac{kP}{mB}\right)^{-m}.
$$

At $B=P$ the scale cancels. The expression decreases strictly with $k$, and the unique solution is $k_m=m(100^{1/m}-1)$. In particular $k_{16}\approx5.33634$.

**Step 5 — TRICK.** Put $c=\ln100$ and $h=1/m$. The fundamental theorem of calculus gives

$$
k_m=\frac{e^{ch}-1}{h}=\int_0^c e^{ht}\,dt.
$$

As $m$ increases the integrand strictly decreases for $t>0$. Thus $k_m$ decreases. Its limit is $c$, either from the derivative at zero or by bounding the integral between $c$ and $ce^{hc}$.

**Step 6 — CHECK.** At $B=10P$ the answer for $m=16$ is $(1+k_{16}/160)^{-16}\approx0.59160$. To take the limit, set $v_m=k_m/(10m)$. Then

$$
\ln I_m(k_m;10P,P)
=-\frac{k_m}{10}\frac{\ln(1+v_m)}{v_m}\longrightarrow-\frac{\ln100}{10}.
$$

The limiting value is $100^{-1/10}\approx0.63096$. Substituting the limiting $k$ prematurely at $m=16$ and $B=P$ gives $(1+\ln(100)/16)^{-16}\approx0.01747$, well above $0.01$.
