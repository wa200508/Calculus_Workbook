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

## Hint ladders

### E1-001

1. If the fixture has any heat left when the next pulse starts, which measurement from the first test will be too small? Over a settled cycle, how much energy must leave?
2. For constant power $p$, the gap from $p/G$ decays exponentially. Track the temperature at the same switch on successive cycles.
3. Write $M_{n+1}=a+bM_n$ for successive peaks. What remains of a previous peak after a whole period? Set $M_{n+1}=M_n$ for the limiting value.

### E1-002

1. Imagine delivering the same energy in many small packets. At switch-off, which packets have had the most time to cool?
2. A packet of age $u$ retains the fraction $\exp(-Gu/C)$. Average this fraction over the pulse, then include pulses one or more periods older.
3. Compare the average of a decreasing function on $[0,d]$ with its value at $d$. For the uncertain conductance, compare the retained fractions packet by packet.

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

**Step 7 — CHECK.** At $T=d$ the input is continuous and the formula gives $M(d)=P_0/G=30\,\mathrm{K}$. For very long waits it returns the isolated peak $A$. At $T=11\,\mathrm{s}$ it gives $17.694\,\mathrm{K}$, so an integer-second timer can meet the requirement at the cost of throughput. E1-002 keeps the ten-second cycle and changes how the heat is delivered.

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
