# E1 · Engineering decisions on a test stand

## Problems

### E1-001 — The first pulse passes

A heater on a test stand runs for five seconds out of every ten. A single pulse from room temperature passes the acceptance test. Production wants to repeat the test all afternoon. Will the fixture stay within its specified rise of $18\,\mathrm{K}$ above ambient?

**Objects and dependencies.** The fixture has a uniform temperature. Its rise $\theta(t)$ at time $t\ge 0$ starts at zero and is continuous across power switches. Between switches its energy balance is

$$
C\frac{d}{dt}\left(\theta(t)\right)=P(t)-G\theta(t).
$$

The heat capacity $C=4\,\mathrm{J/K}$, conductance to ambient $G=0.40\,\mathrm{W/K}$ and ambient temperature are fixed. In each period $T$, power $P(t)$ is $P_0=12\,\mathrm{W}$ for the first $d=5\,\mathrm{s}$ and zero for the rest. All quantities are real scalars.

Predict whether the mean and the peak will give the same verdict. Calculate the first peak and the eventual cycle mean and peak at $T=10\,\mathrm{s}$. If only the idle time can change, find the shortest acceptable period $T\ge d$.

### E1-002 — Keeping the production rate

The controller must deliver $60\,\mathrm{J}$ every ten seconds. It can spread the energy over a longer pulse by reducing the power. The operator wants as much idle time as possible. Which pulse width should the operator choose if the fixture must stay within $18\,\mathrm{K}$ of ambient?

**Objects and dependencies.** Let $t\ge 0$ be time and $\theta(t)$ the uniform temperature rise, initially zero and continuous. Between switches,

$$
C\frac{d}{dt}\left(\theta(t)\right)=P(t)-G\theta(t).
$$

All quantities are real scalars. Fix $C=4\,\mathrm{J/K}$, period $T=10\,\mathrm{s}$ and pulse energy $E=60\,\mathrm{J}$. Each cycle begins with power $E/d$ for duration $d$, then zero power. Available widths are whole seconds from $5$ through $10$ inclusive. The conductance $G$ is constant during a run.

Choose the shortest width at $G=0.40\,\mathrm{W/K}$ and then one setting that works for every $G$ from $0.36$ to $0.44\,\mathrm{W/K}$. Explain how width can affect the peak when the energy per cycle is fixed. Would the trend persist at fixed pulse power?

### E1-003 — What time belongs on the force reading?

A force trace on the stand has a slow ramp and a large electrical ripple. The logger reports the average over the last $W$ seconds. Its display stamps each reading with the end of the interval. Could a perfectly smooth display still give the wrong force?

**Objects and dependencies.** Time $s$ is in seconds. Over the interval ending at a fixed time $t$, the true force $F(s)$ and observed signal $y(s)$ in newtons are

$$
F(s)=F(t)+b(s-t),\qquad y(s)=F(s)+A\cos(2\pi f s+\phi).
$$

The real slope satisfies $|b|\le4\,\mathrm{N/s}$. The amplitude $A=2\,\mathrm{N}$ is fixed. Frequency $f$ and phase $\phi$ are constant but unknown, with $49\le f\le51$ in hertz and $\phi$ in radians. The reported scalar is

$$
B_W(t)=\frac{1}{W}\int_{t-W}^t y(s)\,ds,\qquad W>0.
$$

Choose a time stamp that makes the ramp contribution exact for every slope. The reading may be at most $20\,\mathrm{ms}$ old. Find every width that also cancels a $50\,\mathrm{Hz}$ ripple for every phase. For those widths, quantify the possible ramp error with the original stamp. Can any of them keep the correctly stamped error within $2\,\mathrm{mN}$ over the entire frequency range?

### E1-004 — Two readings with the same delay

The stand can report a force from $20\,\mathrm{ms}$ ago. One firmware version averages the last $40\,\mathrm{ms}$. Another runs a $20\,\mathrm{ms}$ average twice in succession. Both use the same span of data. Can the second version meet a $2\,\mathrm{mN}$ error target that the first misses?

**Objects and dependencies.** Fix $W=0.020\,\mathrm{s}$ and reporting time $t$. For a real signal $z$ define its continuous moving average by

$$
(B_W z)(s)=\frac{1}{W}\int_0^W z(s-u)\,du.
$$

The input is $y(s)=F(s)+A\cos(2\pi f s+\phi)$ with fixed amplitude $A=2\,\mathrm{N}$, unknown constant $49\le f\le51$ in hertz and arbitrary fixed phase $\phi$. The real force $F$ is twice continuously differentiable on $[t-2W,t]$ with

$$
\left|\frac{d^2}{ds^2}\left(F(s)\right)\right|\le K,
\qquad K=30\,\mathrm{N/s^2}.
$$

Compare $(B_{2W}y)(t)$ and $(B_W(B_W y))(t)$ as estimates of $F(t-W)$. Explain which samples each version emphasizes. Give a guarantee for all allowed signals or exhibit an allowed failure. All integrals use time in seconds.

### E1-005 — A smaller gap and a moving tool

Two carriages on the stand move along parallel guides. The tool sits on carriage 1. A gauge between carriages reports relative travel. Tightening the tie between them makes the gauge reading smaller. Does this prove the tool will hold position relative to the bench?

**Objects and dependencies.** In a static test a force $F=100\,\mathrm{N}$ acts on carriage 1 alone. The real displacements $x_1,x_2$ are measured from the unloaded positions along the force direction. Each carriage has a linear spring of stiffness $k>0$ to the rigid bench. The tie is a linear spring of stiffness $c\ge0$ acting on the difference $x_1-x_2$. In equilibrium,

$$
k x_1+c(x_1-x_2)=F,\qquad k x_2-c(x_1-x_2)=0.
$$

At the original setting the tool travels $0.75\,\mathrm{mm}$ and the relative gauge reads $0.50\,\mathrm{mm}$. Treat these measurements as exact. Recover both stiffnesses. With $F$ and $k$ fixed, find how each displacement changes with $c$. Choose a tie to halve the gauge reading and determine whether any tie alone can bring the tool travel down to $0.415\,\mathrm{mm}$ or less.

### E1-006 — Where should the extra springs go?

The fixture can accept twenty identical spring modules. Each adds $10\,\mathrm{N/mm}$ in parallel at its mounting point. Either carriage can carry the tool. How should the modules be distributed to keep both travels within $0.415\,\mathrm{mm}$ for every load split?

**Objects and dependencies.** Two carriages slide along parallel guides. Each has a spring to the rigid bench, initially $100\,\mathrm{N/mm}$. A tie between them starts at $50\,\mathrm{N/mm}$. The bench springs must remain identical. Install all twenty modules, assigning $n$ to each bench spring and $20-2n$ to the tie, with integer $0\le n\le10$.

Use newtons and millimeters throughout. A fixed total force $F=100$ acts in the positive direction. The real fraction $\lambda\in[0,1]$ carried by carriage 1 is unknown. For final stiffnesses $k$ at each support and $c$ at the tie, the real static travels solve

$$
\begin{bmatrix}k+c&-c\\-c&k+c\end{bmatrix}
\begin{bmatrix}x_1\\x_2\end{bmatrix}
=F\begin{bmatrix}\lambda\\1-\lambda\end{bmatrix}.
$$

Find the allocation minimizing the largest travel over both carriages and all splits. Explain why it wins, check the target and decide whether the same allocation is best if the load is always shared equally.

## Hint ladders

### E1-001

1. If the fixture has any heat left when the next pulse starts, which measurement from the first test will be too small? Over a settled cycle, how much energy must leave?
2. For constant power $p$, the gap from $p/G$ decays exponentially. Track the temperature at the same switch on successive cycles.
3. Write $M_{n+1}=a+bM_n$ for successive peaks. What remains of a previous peak after a whole period? Set $M_{n+1}=M_n$ for the limiting value.

### E1-002

1. Imagine delivering the same energy in many small packets. At switch-off, which packets have had the most time to cool?
2. A packet of age $u$ retains the fraction $\exp(-Gu/C)$. Average this fraction over the pulse, then include pulses one or more periods older.
3. Compare the average of a decreasing function on $[0,d]$ with its value at $d$. For the uncertain conductance, compare the retained fractions packet by packet.

### E1-003

1. Sketch a rising straight line. At what time does its height equal the mean height of the segment? What happens to a sinusoid integrated over one whole cycle?
2. Pair samples equally far from the center of the interval. Which parts of the ramp and ripple cancel by symmetry?
3. Write $x=\pi fW$. The residual ripple amplitude is $A|\sin(x)/x|$. Test a permitted frequency slightly below nominal with a phase that makes the mean largest.

### E1-004

1. A sample near the middle can appear in many of the inner averages. How often can a sample at the very start appear? Follow a pure sinusoid through each averaging stage.
2. For two successive lags $u,v$ in $[0,W]$, the total age is $u+v$. Find its mean and its mean squared distance from $W$.
3. Bound the curvature error by $K/2$ times that mean squared distance. For the ripple, use $|\sin(\pi+\delta)|\le|\delta|$ and apply the single-stage attenuation twice.

### E1-005

1. If both carriages move together by the same amount, how much does the tie stretch? Which springs can then transmit force to the bench?
2. Add the two balances to eliminate the internal force. Subtract them to isolate the relative motion. Use the measured gap to recover the second travel.
3. The tool moves by the mean travel plus half the relative travel. Which term survives as the tie becomes arbitrarily stiff?

### E1-006

1. Imagine the load split equally, then move all the force to one carriage. Which motion changes and which part of the support system carries the same total force?
2. Add and subtract the two balance equations. The larger travel equals the mean plus half the absolute difference. Where is $|2\lambda-1|$ largest?
3. With $n$ temporarily continuous, compare the decrease of $1/k$ with the increase of $1/(k+2c)$. Check the two integers bracketing the minimum and the end allocations.

## Complete solutions

### E1-001

**Step 1 — SETUP.** At the limit the fixture loses heat at $G(18\,\mathrm{K})=7.2\,\mathrm{W}$. The input averages $6\,\mathrm{W}$ but reaches $12\,\mathrm{W}$. Even at the limit the temperature would still be climbing during a pulse. A mean below the limit could hide a peak above it.

**Step 2 — CHOICE.** For a settled cycle the stored energy returns to its starting value. Integrating the balance over that cycle, with $\theta_{\mathrm{per}}(t)$ the periodic rise, gives

$$
0=P_0d-G\int_0^T\theta_{\mathrm{per}}(t)\,dt,\qquad
\overline{\theta}(T)=\frac{P_0d}{GT}.
$$

At ten seconds this predicts $15\,\mathrm{K}$. The integral has lost the timing of the heating. To recover the peak we need just the temperature at switch-off and the heat carried into the next pulse.

**Step 3 — ALGEBRA.** During a constant input $p$ the equilibrium rise is $p/G$. With $\tau=C/G=10\,\mathrm{s}$ and elapsed time $u$ from a switch at $t_0$, the balance gives

$$
\begin{aligned}
\frac{d}{du}\left(\theta(t_0+u)-p/G\right)
&=-\frac{1}{\tau}\left(\theta(t_0+u)-p/G\right),\\
\frac{d}{du}\left(\exp(u/\tau)(\theta(t_0+u)-p/G)\right)&=0,\\
\theta(t_0+u)&=\frac{p}{G}+
\left(\theta(t_0)-\frac{p}{G}\right)\exp(-u/\tau).
\end{aligned}
$$

Each segment moves toward its own equilibrium. Starting from ambient, the rise stays between $0$ and $P_0/G$, increasing under power and decreasing during idle time. Thus the end of each pulse is the place to test.

**Step 4 — ALGEBRA.** Write $M_n$ for the peak of pulse $n$, starting at $n=1$. The first pulse contributes

$$
A=\frac{P_0}{G}(1-\exp(-d/\tau))=30(1-\exp(-0.5))\,\mathrm{K}
\approx 11.804\,\mathrm{K}.
$$

The next pulse starts at $M_n\exp(-(T-d)/\tau)$. Its initial warmth also decays during heating, so

$$
\begin{aligned}
M_1&=A,\\
M_{n+1}&=A+M_n\exp(-(T-d)/\tau)\exp(-d/\tau)\\
&=A+qM_n,\qquad q=\exp(-T/\tau).
\end{aligned}
$$

**Step 5 — DOMAIN.** For $T\ge d>0$, $0<q<1$. Successive peaks increase to the unique repeatable peak. Indeed,

$$
M_n=A\sum_{j=0}^{n-1}q^j=A\frac{1-q^n}{1-q},
\qquad M(T)=\lim_{n\to\infty}M_n=\frac{A}{1-\exp(-T/\tau)}.
$$

The same decay factor removes any initial difference between two runs, justifying the settled cycle in Step 2. At ten seconds $M(T)\approx18.674\,\mathrm{K}$. Both the cold test and the mean pass, yet repeated pulses exceed the limit.

**Step 6 — ALGEBRA.** Let $L=18\,\mathrm{K}$. Since $A<L$, there is room for some residual heat. The peak criterion becomes

$$
\begin{aligned}
M(T)\le L
&\iff \exp(-T/\tau)\le 1-A/L\\
&\iff T\ge -\tau\ln(1-A/L)\approx10.6648\,\mathrm{s}.
\end{aligned}
$$

This bound exceeds $d$. The shortest idle time is therefore about $5.665\,\mathrm{s}$. If the cold pulse alone reached or exceeded $L$, no finite idle time would suffice for repeated operation.

**Step 7 — CHECK.** At $T=d$ the input is continuous and the formula gives $M(d)=P_0/G=30\,\mathrm{K}$. For very long waits it returns the isolated peak $A$. At $T=11\,\mathrm{s}$ it gives $17.694\,\mathrm{K}$, so an integer-second timer can meet the requirement at the cost of throughput. [E1-002](ENGINEERING.md#e1-002--keeping-the-production-rate) keeps the ten-second cycle and changes how the heat is delivered.

### E1-002

**Step 1 — SETUP.** The settled cycle loses exactly $E$ to ambient. Thus the mean rise is $E/(GT)$ for every width. The timing still matters. With a short pulse, almost all the energy arrives close to switch-off. Spreading it out gives some of it time to leave before the peak.

**Step 2 — CHOICE.** Measure time backward from switch-off. An energy increment deposited $u$ seconds ago contributes its initial temperature increment multiplied by $\exp(-Gu/C)$. This weight follows directly from the balance. With $a=G/C$ and observation time $t$, multiplying by $\exp(as)$ at time $s$ gives

$$
\begin{aligned}
\frac{d}{ds}\left(\exp(as)\theta(s)\right)&=\exp(as)P(s)/C,\\
\theta(t)&=\frac{1}{C}\int_0^t P(s)\exp(-a(t-s))\,ds.
\end{aligned}
$$

Integration across the switches is valid piece by piece because $\theta$ is continuous. On each powered segment the rise moves toward $E/(Gd)$ from below, and it decays while idle. The peak occurs at switch-off, or at the end of the cycle for continuous input.

**Step 3 — ALGEBRA.** At a pulse end the newest energy has ages from $0$ to $d$. The preceding pulse has ages from $T$ to $T+d$. Counting back $j$ periods multiplies each contribution by $\exp(-ajT)$. From a cold start the partial sums increase to

$$
\begin{aligned}
M(d,G)
&=\frac{E}{Cd}\sum_{j=0}^{\infty}\exp(-ajT)\int_0^d\exp(-au)\,du\\
&=\frac{E}{C(1-\exp(-aT))}\,R(d,G),\\
R(d,G)&=\frac{1}{d}\int_0^d\exp(-au)\,du
=\frac{1-\exp(-ad)}{ad}.
\end{aligned}
$$

Here $E/C$ has units of kelvin. Both the mean retained fraction $R$ and the factor accounting for earlier pulses are dimensionless.

**Step 4 — DOMAIN.** For $G>0$ the series converges. Each energy increment of positive age retains less heat at larger $G$. Comparing the positive integrals term by term therefore locates the largest peak at $G=0.36\,\mathrm{W/K}$. At $G=0$ the fixture would gain $E/C$ each cycle with no steady value.

**Step 5 — CALCULUS.** To compare the discrete settings, allow $0<d\le T$ temporarily. At fixed $G$, increasing $d$ adds an older, cooler contribution to the average. For $0<d<T$,

$$
\begin{aligned}
\frac{\partial}{\partial d}\left(R(d,G)\right)
&=\frac{d\exp(-ad)-\int_0^d\exp(-au)\,du}{d^2}\\
&=\frac{\exp(-ad)-R(d,G)}{d}<0.
\end{aligned}
$$

The endpoint value of a strictly decreasing weight lies below its average. Continuity extends the ordering to $d=T$. At fixed power $P_0$, the factor $E/d$ would instead stay at $P_0$. Extending the pulse would add a positive integral without diluting the earlier input, so the peak would grow.

**Step 6 — DECISION.** Substitution in $M(d,G)$ gives the neighboring settings on each side of the limit.

| Conductance in $\mathrm{W/K}$ | Last failing width and peak | First passing width and peak |
|---|---|---|
| $0.40$ | $5\,\mathrm{s}$ at $18.674\,\mathrm{K}$ | $6\,\mathrm{s}$ at $17.844\,\mathrm{K}$ |
| $0.36$ | $8\,\mathrm{s}$ at $18.018\,\mathrm{K}$ | $9\,\mathrm{s}$ at $17.324\,\mathrm{K}$ |

The nominal choice leaves four seconds idle. Covering the specified conductance range leaves only one. Rounding the eight-second prediction to a whole kelvin before comparing would accept a failing setting.

**Step 7 — CHECK.** At $d=T$ the pulse fills the cycle and the expression reduces to $E/(GT)$, exactly the mean. At the lowest conductance this gives $16.667\,\mathrm{K}$, confirming that a solution is possible. If even continuous delivery exceeded the limit, changing the width alone could never work.

**Discussion.** In [D4-006](DIFFERENTIATION_MIXED.md#d4-006--an-integral-with-two-moving-endpoints), both ends of an interval move and the weights inside it change. Which terms account for entering and leaving the interval, and which describe changes to what was already inside?

### E1-003

**Step 1 — SETUP.** On a rising ramp, earlier samples are smaller than the force at the display time. Stretching the average farther into the past should make that discrepancy larger. The ripple can vanish even while this bias remains.

**Step 2 — CHOICE.** Pair each early sample with a late one. Their ramp deviations from the midpoint have equal magnitudes and opposite signs. With $m=t-W/2$ and $u=s-m$,

$$
\begin{aligned}
\frac{1}{W}\int_{t-W}^t F(s)\,ds
&=\frac{1}{W}\int_{-W/2}^{W/2}(F(m)+bu)\,du\\
&=F(m)=F(t)-bW/2.
\end{aligned}
$$

Only the stamp $m$ works for every slope. The permitted age $W/2\le0.020\,\mathrm{s}$ therefore limits the window to $40\,\mathrm{ms}$.

**Step 3 — TRICK.** The same pairing helps with the ripple. Set $\psi=2\pi f m+\phi$. The identity

$$
\cos(\psi+2\pi fu)+\cos(\psi-2\pi fu)=2\cos(\psi)\cos(2\pi fu)
$$

separates the phase at the center from the cancellation across the window. Thus

$$
\begin{aligned}
B_W(t)-F(m)
&=\frac{2A\cos(\psi)}{W}\int_0^{W/2}\cos(2\pi fu)\,du\\
&=A\cos(\psi)\frac{\sin(\pi fW)}{\pi fW}.
\end{aligned}
$$

**Step 4 — DOMAIN.** Here $fW>0$ counts cycles. Cancellation for every $\phi$ requires $\sin(\pi fW)=0$, since a phase with $\cos(\psi)=1$ is always possible. At $50\,\mathrm{Hz}$ this gives $W=n/50$ seconds for positive integers $n$. The age limit leaves exactly one or two cycles.

| Width | Age of the force estimate | Largest ramp error if stamped at $t$ |
|---|---|---|
| $20\,\mathrm{ms}$ | $10\,\mathrm{ms}$ | $4(0.010)\,\mathrm{N}=40\,\mathrm{mN}$ |
| $40\,\mathrm{ms}$ | $20\,\mathrm{ms}$ | $4(0.020)\,\mathrm{N}=80\,\mathrm{mN}$ |

**Step 5 — ALGEBRA.** Correcting the clock fixes the ramp error. At $49\,\mathrm{Hz}$ a cycle no longer fits the chosen window. Take $\phi=-2\pi f m$ for the width being tested. The two possible residual magnitudes are

$$
\begin{aligned}
2\frac{|\sin(0.98\pi)|}{0.98\pi}\,\mathrm{N}&\approx40.79\,\mathrm{mN},\\
2\frac{|\sin(1.96\pi)|}{1.96\pi}\,\mathrm{N}&\approx40.71\,\mathrm{mN}.
\end{aligned}
$$

Each is an allowed failure. Doubling the width nearly doubles both the uncancelled fraction of a cycle and the time over which it is averaged. Little improves near this cancellation frequency.

**Step 6 — CHECK.** For a very slow ripple, $fW$ tends to zero and the multiplier tends to one. Every sample then sees almost the same offset, as expected. At exactly $50\,\mathrm{Hz}$ a full cycle has zero signed area from any starting phase. A test at that one frequency would miss the failure. [E1-004](ENGINEERING.md#e1-004--two-readings-with-the-same-delay) changes how much weight each sample receives while keeping the same maximum delay.

### E1-004

**Step 1 — SETUP.** The long average weights every instant equally. In the two-stage version an instant near the center is included in almost every inner average, while an instant near an edge appears in very few. The two contributions to the error are imperfect cancellation of the ripple and distortion of the force itself.

**Step 2 — CHOICE.** A sample in the second version has passed through two delays. Calling them $u$ and $v$ gives a sample age of $u+v$. Thus

$$
(B_W(B_W y))(t)=\frac{1}{W^2}\int_0^W\int_0^W y(t-u-v)\,dv\,du.
$$

For age $r=u+v$, the allowed $u$ range is $\max(0,r-W)\le u\le\min(r,W)$. Integrating over that range gives the weight per second

$$
w(r)=\begin{cases}
r/W^2 & 0\le r\le W,\\
(2W-r)/W^2 & W<r\le2W.
\end{cases}
$$

The weight is triangular, with area one and center $W$. Both versions reproduce a straight ramp exactly at $m=t-W$. All these integrals have continuous integrands on compact intervals or rectangles, so changing the order of integration is valid.

**Step 3 — TRICK.** For the ripple alone, write $c(s)=\cos(2\pi f s+\phi)$ and $h(f)=\sin(\pi fW)/(\pi fW)$. Direct integration and the sine difference identity give

$$
\begin{aligned}
(B_W c)(s)
&=\frac{\sin(2\pi f s+\phi)-\sin(2\pi f(s-W)+\phi)}{2\pi fW}\\
&=h(f)c(s-W/2),\\
(B_W(B_W c))(t)&=h(f)^2 c(m).
\end{aligned}
$$

The first stage leaves a sinusoid of the same frequency. The second attenuates that remaining sinusoid by the same factor. A single long average instead multiplies $c(m)$ by $\sin(2\pi fW)/(2\pi fW)$.

**Step 4 — DOMAIN.** Throughout the specified band $0.98\le fW\le1.02$. Since $|\sin(x)|\le |x|$,

$$
|h(f)|=\frac{|\sin(\pi(fW-1))|}{\pi fW}
\le\frac{0.02}{0.98}.
$$

The two-stage ripple error is at most $2(0.02/0.98)^2\,\mathrm{N}<0.834\,\mathrm{mN}$ for every phase. For the long average, a constant force, $f=49\,\mathrm{Hz}$ and $\phi=-2\pi f m$ give $2|\sin(1.96\pi)|/(1.96\pi)$ newtons, over $40\,\mathrm{mN}$. This already rules out the long average.

**Step 5 — APPROXIMATION.** Curvature can bias even a perfectly centered reading. At offset $x$ from $m$, Taylor's theorem bounds the departure from the tangent by

$$
\left|F(m+x)-F(m)-x\left.\frac{d}{ds}\left(F(s)\right)\right|_{s=m}\right|
\le\frac{K}{2}x^2,\qquad |x|\le W.
$$

The triangular weight is symmetric, so the linear term integrates to zero. Its mean square time offset is

$$
\begin{aligned}
\int_0^{2W}(r-W)^2w(r)\,dr
&=\frac{2}{W^2}\int_0^W x^2(W-x)\,dx\\
&=\frac{2}{W^2}\left(\frac{W^4}{3}-\frac{W^4}{4}\right)
=\frac{W^2}{6}.
\end{aligned}
$$

**Step 6 — ALGEBRA.** The force bias is therefore at most $KW^2/12=30(0.020)^2/12\,\mathrm{N}=1\,\mathrm{mN}$. Even if the bias and ripple reinforce each other, the total is below $1.834\,\mathrm{mN}$. The two-stage version meets the target when stamped at $t-W$.

**Step 7 — CHECK.** For $F(s)=K(s-m)^2/2$, the true center value is zero and the triangular average is exactly $KW^2/12$. A uniform average gives $K\int_{-W}^W x^2\,dx/(4W)=KW^2/6$, twice as much. This numerical advantage depends on smooth force variation. A sudden impact falls outside the curvature assumption. The calculation also assumes continuous averages. A sampled implementation needs its own weights and timing check.

**Discussion.** In [I3-004](INTEGRATION_DOMAINS.md#i3-004--a-finite-aperture-integral-at-phase-matching), replace elapsed time by distance along an aperture. Which location plays the role of the time stamp? What spatial phase change would cancel a uniform signal?

### E1-005

**Step 1 — SETUP.** The relative gauge reads zero if both carriages move together. In that motion the tie has no extension and exerts no force. Even a very stiff tie could let the tool move with the rest of the fixture.

**Step 2 — CHOICE.** Imagine drawing a boundary around both carriages. The tie forces are internal and cancel in the total balance. For relative motion they act in opposite directions and reinforce each other in the difference. Adding and subtracting gives

$$
\begin{aligned}
k(x_1+x_2)&=F,\\
k(x_1-x_2)+2c(x_1-x_2)&=F.
\end{aligned}
$$

Thus the mean travel $m$ and gauge reading $g$ satisfy

$$
m=\frac{x_1+x_2}{2}=\frac{F}{2k},\qquad
g=x_1-x_2=\frac{F}{k+2c}.
$$

**Step 3 — ALGEBRA.** Initially $x_2=(0.75-0.50)\,\mathrm{mm}=0.25\,\mathrm{mm}$. The two balances now give

$$
\begin{aligned}
k&=\frac{100\,\mathrm{N}}{(0.75+0.25)\,\mathrm{mm}}=100\,\mathrm{N/mm},\\
k+2c&=\frac{100\,\mathrm{N}}{0.50\,\mathrm{mm}}=200\,\mathrm{N/mm},\\
c&=\frac{200-100}{2}\,\mathrm{N/mm}=50\,\mathrm{N/mm}.
\end{aligned}
$$

**Step 4 — CALCULUS.** Under the same load, varying the tie changes only the difference. Reconstructing each travel at fixed $F,k$ gives

$$
\begin{aligned}
x_1(c)&=\frac{F}{2k}+\frac{F}{2(k+2c)},&
x_2(c)&=\frac{F}{2k}-\frac{F}{2(k+2c)},\\
\frac{d}{dc}\left(x_1(c)\right)&=-\frac{2F}{2(k+2c)^2},&
\frac{d}{dc}\left(x_2(c)\right)&=\frac{F}{(k+2c)^2}.
\end{aligned}
$$

The loaded carriage moves less by exactly the amount the other moves more. At the original setting the first slope is $-100/200^2=-0.0025\,\mathrm{mm^2/N}$. Its magnitude decreases as the tie stiffens. Extending this initial slope to a large change would overstate the benefit.

**Step 5 — ALGEBRA.** Halving the reading requires doubling $k+2c$. Hence $100+2c=400$ in $\mathrm{N/mm}$, giving $c=150\,\mathrm{N/mm}$. Now

$$
x_1=(0.50+0.125)\,\mathrm{mm}=0.625\,\mathrm{mm},\qquad
x_2=(0.50-0.125)\,\mathrm{mm}=0.375\,\mathrm{mm}.
$$

**Step 6 — DOMAIN.** For all finite $c\ge0$ both denominators are positive and $x_1(c)>F/(2k)$. Even as $c$ tends to infinity the tool still moves $0.50\,\mathrm{mm}$ in the limit. The $0.415\,\mathrm{mm}$ requirement is impossible with this adjustment alone. A gauge referenced to the bench would reveal the remaining motion.

**Step 7 — CHECK.** With the new tie, the second bench spring carries $100(0.375)=37.5$ newtons, exactly the tie force $150(0.25)$. The first bench spring carries $62.5$ newtons. Their sum closes the original load balance. At the opposite extreme $c=0$, only the loaded carriage moves, by $F/k$. [E1-006](ENGINEERING.md#e1-006--where-should-the-extra-springs-go) allows the bench springs to change as well.

### E1-006

**Step 1 — SETUP.** Under equal loading the carriages move together, so putting modules into the tie buys nothing in that test. Under a load on one side the tie transfers part of the force to the other support. A design based on the equal-load test alone could miss the travel limit.

**Step 2 — CHOICE.** Both carriages must pass. The larger travel is the mean plus half the absolute difference. Adding the rows of the balance measures the first contribution, and subtracting measures the second. Thus

$$
\begin{aligned}
k(x_1+x_2)&=F(\lambda+1-\lambda)=F,\\
(k+2c)(x_1-x_2)&=F(\lambda-(1-\lambda))=F(2\lambda-1),\\
\max(x_1,x_2)&=\frac{F}{2k}+\frac{F|2\lambda-1|}{2(k+2c)}.
\end{aligned}
$$

**Step 3 — DOMAIN.** For $0\le n\le10$, the stiffnesses in $\mathrm{N/mm}$ are

$$
\begin{aligned}
k(n)&=100+10n,\qquad c(n)=50+10(20-2n)=250-20n,\\
D(n)&=k(n)+2c(n)=600-30n.
\end{aligned}
$$

Both $D(n)$ and $k(n)$ are positive. The determinant is $(k+c)^2-c^2=k(k+2c)>0$, so the travels are unique. Also $D(n)\ge k(n)$ and $|2\lambda-1|\le1$, so even the smaller travel is nonnegative. The largest possible travel occurs with all the load on either side. In millimeters it is

$$
X(n)=50\left(\frac{1}{k(n)}+\frac{1}{D(n)}\right).
$$

**Step 4 — CALCULUS.** Moving two modules from the tie to the supports increases $k$ by $10$ but decreases $D$ by $30$. Treating $n$ as continuous on the allowed interval compares the two effects at the current stiffnesses. This gives

$$
\begin{aligned}
\frac{d}{dn}\left(X(n)\right)
&=50\left(-\frac{10}{k(n)^2}+\frac{30}{D(n)^2}\right),\\
\frac{d^2}{dn^2}\left(X(n)\right)
&=50\left(\frac{200}{k(n)^3}+\frac{1800}{D(n)^3}\right)>0.
\end{aligned}
$$

The minimum occurs where the reduction in mean travel just offsets the increase in relative travel. The positive stiffnesses give the balance condition $D(n)=\sqrt{3}\,k(n)$.

**Step 5 — ALGEBRA.** Solving $600-30n=\sqrt{3}(100+10n)$ gives

$$
n_*=\frac{600-100\sqrt{3}}{30+10\sqrt{3}}\approx9.019.
$$

The slope increases through zero here. The best integer must be either $9$ or $10$. Substituting the actual module counts also shows how little margin is available.

| Modules per support | Modules on tie | Worst travel in $\mathrm{mm}$ |
|---|---|---|
| $0$ | $20$ | $50(1/100+1/600)=0.583333\ldots$ |
| $9$ | $2$ | $50(1/190+1/330)=0.414673\ldots$ |
| $10$ | $0$ | $50(1/200+1/300)=0.416666\ldots$ |

**Step 6 — DECISION.** Install nine modules on each support and two on the tie. The ideal model meets the target by about $0.000327\,\mathrm{mm}$. A display rounded to two decimal places cannot establish that margin. This model supplies no allowance for stiffness tolerances. If the split is always equal, the relative term vanishes and $50/k(n)$ is smallest at $n=10$, giving $0.250\,\mathrm{mm}$.

**Step 7 — CHECK.** With the chosen allocation and full load on side 1, $k=190$ and $c=70$. Eliminating $x_2$ directly from the second row gives $260x_2=70x_1$. The first row then yields

$$
x_1=\frac{100(260)}{260^2-70^2}\,\mathrm{mm}
=\frac{26000}{62700}\,\mathrm{mm}.
$$

This reproduces the maximum without separating the motions. In [D3-007](DIFFERENTIATION_FIELDS.md#d3-007--a-coupled-field-response), try loading both coordinates equally before changing just one. Which load excites the motion that loses its restoring force?
