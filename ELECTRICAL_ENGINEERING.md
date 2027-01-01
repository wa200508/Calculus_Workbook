# E2 · Electrical engineering decisions in a receiver

## Problems

### E2-001 — A perfect match on the bench

A radio-frequency (RF) receiver reflects no power at $100\,\mathrm{MHz}$. During a frequency sweep the reflected power barely moves at first. Does that mean the input impedance is insensitive to frequency?

**Objects and dependencies.** A lossless line of real impedance $R=50\,\Omega$ sees a series combination of the same resistance, $L=250\,\mathrm{nH}$ and a tunable $C>0$. Use phasors with time factor $\exp(\mathrm{i}\omega t)$, where $\omega=2\pi f>0$. At the load plane the complex voltage reflection coefficient and real reflected fraction of incident power are

$$
\begin{aligned}
Z(\omega)&=R+\mathrm{i}X(\omega),\qquad X(\omega)=\omega L-\frac{1}{\omega C},\\
\Gamma(\omega)&=\frac{Z(\omega)-R}{Z(\omega)+R},\qquad
p(\omega)=|\Gamma(\omega)|^2.
\end{aligned}
$$

Tune $C$ for the stated match, then hold all components fixed. For fractional detuning $u=(f-f_0)/f_0$ with $f_0=100\,\mathrm{MHz}$, find the first nonzero terms of the reflected voltage ratio and power fraction. Would a $101\,\mathrm{MHz}$ tone return more than one part in a thousand of its power? Check the approximation against the exact circuit.

### E2-002 — One capacitor for the entire band

The receiver must now reflect at most 10 percent of the incident power from $90$ to $110\,\mathrm{MHz}$. A technician proposes tuning at $100\,\mathrm{MHz}$ and ordering capacitors with a one percent tolerance. Can a different nominal value rescue a failing design?

**Objects and dependencies.** A real $50\,\Omega$ line drives a series $RLC$ input with fixed $R=50\,\Omega$ and $L=250\,\mathrm{nH}$. The nominal capacitance $C_0>0$ is the design variable. Each unit has constant actual capacitance $C=C_0(1+e)$ with unknown real $|e|\le\eta<1$. For angular frequency $\omega\in[a,b]$, where $a=2\pi(90\,\mathrm{MHz})$ and $b=2\pi(110\,\mathrm{MHz})$, the reactance and reflected power fraction are

$$
X(\omega,C)=\omega L-\frac{1}{\omega C},\qquad
p(\omega,C)=\frac{X(\omega,C)^2}{4R^2+X(\omega,C)^2}.
$$

Find the nominal capacitance minimizing the largest reflected fraction over the band and tolerance range. Compare with the proposed center match for $\eta=0.01$. Decide whether any nominal value works at $\eta=0.02$.

### E2-003 — A tone that lands in the passband

A real analog-to-digital converter (ADC) samples a receiver output at $25\,\mathrm{kHz}$. A $24\,\mathrm{kHz}$ tone leaks into the analog input. Can the team wait until after sampling to remove it without disturbing an arbitrary $1\,\mathrm{kHz}$ signal?

**Objects and dependencies.** Each candidate filter section has a series resistor $R>0$, a shunt capacitor $C>0$ and an unloaded output across the capacitor. With sinusoidal voltage phasors at frequency $f>0$, the capacitor current is $\mathrm{i}2\pi f C V_{\rm out}$. An ideal source drives either one section or two separated by an ideal unity buffer. The ADC draws no current. Each real time constant $\tau=RC$ may vary independently by up to five percent of its common nominal value $\tau_0$.

Require voltage gain magnitude at least $0.98$ at $1\,\mathrm{kHz}$ and at most $0.10$ at $24\,\mathrm{kHz}$. Find the feasible nominal interval for each design. Would $2.1\,\mathrm{k}\Omega$ and $10\,\mathrm{nF}$ work under the specified product tolerance?

### E2-004 — The missing buffer

Removing a buffer saves current. The two filters have the same resistor and capacitor values as before. Why might a measured passband change, and can the team recover it by scaling both time constants together?

**Objects and dependencies.** An ideal sinusoidal source $V_0$ drives a resistor $R$ to node 1, then a second $R$ leads from node 1 to node 2. Each node has capacitance $C$ to ground. The output at node 2 is unloaded. For complex voltage phasors $V_1,V_2$, capacitor currents to ground are $\mathrm{i}2\pi f C V_j$ for $j=1,2$. The two sections have identical, exact $R,C>0$.

For $\tau=RC=21\,\mu\mathrm{s}$ find the magnitudes of $H(f)=V_2/V_0$ at $1$ and $24\,\mathrm{kHz}$. Determine whether any common $\tau>0$ can achieve at least $0.98$ at the lower frequency and at most $0.10$ at the higher one. Compare the low-frequency loss with that of two isolated sections.

### E2-005 — A source panel under the probe

A computational electromagnetics (CEM) solver replaces a small charged patch by its total charge at the center to speed up potential calculations. How far above the patch must a probe be for this approximation to have at most one percent relative error?

**Objects and dependencies.** Model one electrostatic source panel as a disk of radius $a>0$ with prescribed uniform positive surface charge density $\sigma$ in a homogeneous medium of permittivity $\epsilon>0$. Hold all three fixed. The probe lies on the axis at height $h>0$ above the center. The potential vanishes at infinity. Each area element contributes

$$
dV=\frac{\sigma\,dS}{4\pi\epsilon\sqrt{r^2+h^2}},
$$

where $r$ is radial distance from the center. Determine the exact real potential $V(h)$, its value as $h\downarrow0$ and the distance rule using the exact potential as the error denominator. Give a form suitable for large $h/a$. For $a=2\,\mathrm{mm}$, test $h=8$ and $10\,\mathrm{mm}$.

### E2-006 — A mesh that loses the electric field

A solver gives a plausible potential at the center of a charged panel but predicts almost no normal electric field just above it. Is a finer uniform mesh enough to make the prediction reliable as the probe approaches the panel?

**Objects and dependencies.** A disk of radius $a>0$ carries prescribed uniform charge density $\sigma>0$ in a medium of permittivity $\epsilon>0$. These real quantities are fixed. At axial height $h>0$ use the dimensionless radius $s=r/a$ and height $u=h/a$. The upward field $E_z(h)$ in units of $\sigma/(2\epsilon)$ is

$$
F(u)=\frac{2\epsilon}{\sigma}E_z(au)
=\int_0^1\frac{us}{(s^2+u^2)^{3/2}}\,ds.
$$

The code divides the radius into $N$ equal widths and uses the midpoint in each. Compare the two orders of limits $u\downarrow0$ and $N\to\infty$. At $u=0.001$ test $N=100$ against a one percent relative error target. Find a radius enclosing 90 percent of the field contribution and propose a coordinate that resolves the missing contribution.

### E2-007 — A quieter trace and a weaker tone

A receiver removes the nominal carrier and averages the remaining complex samples. A longer average makes the noise trace quieter. Can it also erase the tone?

**Objects and dependencies.** The in-phase and quadrature (I/Q) voltages form complex samples at $F_s=64\,\mathrm{kHz}$. After mixing, the samples are

$$
z_n=A\exp(2\pi\mathrm{i}\,\Delta f\,n/F_s)+e_n,\qquad 0\le n<N.
$$

The initial voltage $A\ne0$ is complex. The residual frequency $\Delta f$ is real and constant over the record, with $|\Delta f|\le250\,\mathrm{Hz}$. The independent complex errors have zero mean and $\mathbb E|e_n|^2=\sigma^2>0$.

Choose $N$ from $16,32,64,128$ to minimize the noise variance in the average. The magnitude of its expected value must retain at least $95$ percent of $|A|$ throughout the frequency range. Which time does its phase represent?

### E2-008 — A strong neighbor in the spectrum

The wanted tone now sits exactly at the center of the measurement bin. A neighboring tone has ten times its voltage amplitude. An engineer suggests giving less weight to the ends of the record. Will that keep the neighbor's contribution below $0.30$ times the wanted amplitude?

**Objects and dependencies.** Take $N=32$ complex samples at $F_s=64\,\mathrm{kHz}$. One bin spans $F_s/N$. Let $A,B$ be fixed complex voltages with $|B|=10|A|>0$. For integer $0\le n<N$ let

$$
z_n=A+B\exp(2\pi\mathrm{i}xn/N)+e_n,\qquad
T=\frac1N\sum_{n=0}^{N-1} w_n z_n .
$$

The errors are independent with zero mean and $\mathbb E|e_n|^2=\sigma^2$. Compare $w_n=1$ with the periodic taper $w_n=1-\cos(2\pi n/N)$. Test a separation of $4500\,\mathrm{Hz}$, then move the neighbor to exactly one bin away. Compare the noise variances at equal gain for the wanted tone.

### E2-009 — A noisy channel worth keeping

Two calibrated receiver channels measure the same voltage. The second has more noise and picks up twice as much interference from a shared supply. Is there any reason to keep it connected?

**Objects and dependencies.** Use numerical voltages in millivolts and variances in squared millivolts. For a fixed unknown real signal $s$ the simultaneous readings are

$$
X_1=s+Z+n_1,\qquad X_2=s+2Z+n_2 .
$$

The real random variables $Z,n_1,n_2$ are independent and have zero mean. Their variances are $4,1,1$, respectively. A digital combiner can use any fixed real coefficients.

Find the linear estimate with minimum variance among estimates unbiased for every $s$. Compare it with the best nonnegative combination and with exact rejection of $Z$. How would the design change if the supply contribution were an unknown constant during the experiment?

### E2-010 — A calibration that drifts

A switch connects one readout either to a signal or to a zero reference. The signal path is noisier. How much of a 64-slot record should the reference occupy? The technician proposes taking all reference readings at the end.

**Objects and dependencies.** There is one real reading per equally spaced slot $j=0,\ldots,63$. Values are in millivolts. A signal reading is $s+b_j+e_j$ and a reference reading is $b_j+e_j$, with $s$ constant. Independent zero-mean errors have standard deviation $3$ on signal and $1$ on reference. The switch settles within each slot. Report the difference between the two sample means.

First take $b_j=b_0$ and minimize the variance over the integer number $n$ of signal slots. Then let $b_j=b_0+d j$ for unknown real $b_0,d$. Calculate the bias of the proposed order at $d=0.010$ millivolts per slot. Keep the optimal counts and give an explicit schedule that cancels every linear drift.

### E2-011 — One alarm in a hundred channels

A single channel passes a false-alarm test at one percent. The receiver scans 100 channels and lights one indicator if any channel crosses threshold. With no signal anywhere, how often will the light come on?

**Objects and dependencies.** In each channel use a real voltage estimate $Y$ in millivolts. Assume Gaussian errors with known standard deviation $\sigma=0.50\,\mathrm{mV}$. The mean is zero under noise alone and $s=2.50\,\mathrm{mV}$ in a channel with a known positive signal. Declare a detection if $Y>t$. For the scan, assume independent channel errors and a common real threshold $t$.

Find the threshold that maximizes the probability of detecting the signal in its own channel subject to a one percent false-alarm limit, first for a single test and then for an entire noise-only scan. Compare detection probabilities. Give a conservative scan design if independence is uncertain. You may use a normal quantile calculator.

### E2-012 — A threshold set by nearby bins

The receiver now measures power. Its noise level changes between records, so a fixed voltage scale is unreliable. A designer substitutes the average of 16 empty frequency bins for the true mean noise power in a threshold formula. Does the one percent false-alarm claim survive?

**Objects and dependencies.** Let $Y=I^2+Q^2$ be a squared voltage, called power in normalized units. The real in-phase and quadrature components are independent centered Gaussians, each of variance $P/2$ under noise alone. The unknown real $P>0$ is constant within a record. In the signal case the total components remain independent centered Gaussians, each with variance $10P/2$, modeling a fluctuating signal.

The $M=16$ reference powers $Y_1,\ldots,Y_M$ follow the noise-only model independently of one another and of $Y$ in both cases. Set $T=M^{-1}\sum_{j=1}^M Y_j$. For one test, choose $k>0$ in $Y>kT$ so the false-alarm probability is $0.01$ for every $P$. Find the detection probability and compare with the threshold multiplier for known $P$.

## Hint ladders

### E2-001

1. What does a power meter discard when it squares the magnitude of the reflected voltage? Sketch the signs of the net reactance on either side of the match.
2. At resonance the two reactances cancel. Express each in units of $\omega_0 L$ using $\omega=\omega_0(1+u)$.
3. The numerator of $\Gamma$ vanishes at $u=0$ while the denominator tends to $2R$. Compute the complex slope before squaring the magnitude.

### E2-002

1. A smaller capacitor has more negative reactance. Which combination of frequency and component error gives the lowest net reactance?
2. Bound $X$ between two corner values. As you increase the nominal capacitance, which corner improves and which deteriorates near the optimum?
3. Equalize the negative of the lowest reactance and the highest reactance. For a power check, solve $X^2/(4R^2+X^2)\le0.10$ for $|X|$.

### E2-003

1. Write the phases of the two tones at sample number $n$. Can a change of phase make the two sample sequences identical?
2. Current through the resistor charges the capacitor. Solve the current balance for the voltage ratio. What does an ideal buffer let you multiply?
3. The largest time constant hurts the passband. The smallest lets more interference through. Solve the two constraints at those opposite extremes.

### E2-004

1. Imagine charging the second capacitor. Through how many resistors must its current flow?
2. Write the current balance at node 2 first. Then use it to express the source voltage entirely in terms of the output.
3. With $x=2\pi f\tau$, the squared magnitude of the denominator is $(1-x^2)^2+9x^2$. Solve the two gain constraints as inequalities in $x^2$.

### E2-005

1. The center is the nearest point to the probe. Which way should the error go if all the charge is moved there?
2. Count the charge on a ring of radius $r$ and thickness $dr$. Its circumference supplies the factor needed to integrate the kernel.
3. Multiply the difference of the two square roots by the corresponding sum. Form the ratio of the point potential to the exact result before solving for distance.

### E2-006

1. For each fixed nonzero sample radius, what happens to its contribution as the height tends to zero? Which radii are moving out of reach of the mesh?
2. Integrate only to radius $s=b$ first. The accumulated fraction reveals how the contributing region shrinks with $u$.
3. Try $q=1-u/\sqrt{s^2+u^2}$. What does a step of equal size in $q$ mean for the field? Invert this map at 90 percent of its final value.

### E2-007

1. Draw arrows for the first, middle and last samples. What stays aligned if the frequency error vanishes?
2. Measure the drift in cycles over $N$ sample intervals. Sum a geometric progression, then rotate the sum to the midpoint of the record.
3. Pair samples equidistant from the midpoint. Over the specified range each pair loses forward projection as the drift grows. Compare this loss with the variance of the average.

### E2-008

1. Apply each set of weights to a constant. Does a change in the output come from changing the gain of the desired tone?
2. Multiplication by a cosine produces two frequency shifts. Add the three complex responses before taking the magnitude.
3. At one bin of separation, one of the shifted tones is constant. For the noise calculation, square the individual weights before adding.

### E2-009

1. What must the two coefficients add to if a constant input is to pass unchanged?
2. Follow the shared supply term through the combiner. Combine its two amplitudes before computing its variance.
3. After imposing unit signal gain, there is only one free weight. Compare its optimum with the weight that nulls the shared pickup.

### E2-010

1. Subtracting the means removes a constant offset. How does the variance of each mean depend on the number of observations that went into it?
2. Give the next slot to the path where it buys the larger reduction in variance. Where are the two marginal reductions equal in a continuous model?
3. A ramp evaluated at the mean slot equals the mean of the ramp samples. Which slot pairs have their midpoint at the center of the record?

### E2-011

1. Count a scan with no false alarms. What has to happen in every channel?
2. If the noise tail above threshold is $p$, the chance of a quiet scan is $(1-p)^{100}$ under independence.
3. Express the threshold in noise standard deviations. Under the signal model the standardized mean moves five units to the right. For dependent channels, bound the probability of a union by a sum.

### E2-012

1. Draw the region $I^2+Q^2>y$ in the voltage plane. A change to polar coordinates leaves only the radius in the exponential.
2. Hold the reference value fixed until you know the conditional probability of crossing the threshold. Then average over the reference readings.
3. The exponential of a sum factors into a product. For one noise power integrate $\exp(-k y/(MP))$ against its density, then use independence.

## Complete solutions

### E2-001

**Step 1 — SETUP.** Above the match the inductor contributes more positive reactance and the capacitor contributes less negative reactance. Both changes move the impedance in the same direction. A power meter discards the sign of that motion.

**Step 2 — ALGEBRA.** With $\omega_0=2\pi f_0$ the denominator of $\Gamma$ has real part $2R>0$. A zero therefore requires

$$
\omega_0 L=\frac{1}{\omega_0 C},\qquad
C=\frac{1}{\omega_0^2 L}\approx10.1321\,\mathrm{pF}.
$$

Let $B=\omega_0 L\approx157.080\,\Omega$. The reactance as a function of tuning error is

$$
x(u)=X(\omega_0(1+u))=B\left(1+u-\frac{1}{1+u}\right)
=B\frac{2u+u^2}{1+u}.
$$

**Step 3 — CHOICE.** A voltage measurement retains direction in the complex plane. We can predict what a network analyzer sees and then ask what survives in a power reading. Write $g(u)=\mathrm{i}x(u)/(2R+\mathrm{i}x(u))$. The quotient rule gives

$$
\begin{aligned}
\frac{d}{du}\left(x(u)\right)&=B\left(1+\frac{1}{(1+u)^2}\right),\\
\frac{d}{du}\left(g(u)\right)&=\frac{2R\mathrm{i}}{(2R+\mathrm{i}x(u))^2}
\frac{d}{du}\left(x(u)\right).
\end{aligned}
$$

At $u=0$ these slopes are $2B$ and $\mathrm{i}B/R$ respectively. The impedance moves even at the bottom of the power dip.

**Step 4 — TRICK.** Since $g(0)=0$, the linear voltage term supplies the entire quadratic power term. As $u\to0$,

$$
g(u)=\mathrm{i}\frac{B}{R}u+O(u^2),\qquad
|g(u)|^2=\frac{B^2}{R^2}u^2+O(u^3).
$$

The sign reversal across the match disappears when the leading voltage term is multiplied by its conjugate. The power slope is zero.

**Step 5 — DOMAIN.** The physical range is $u>-1$. The expansion is local to the match. At the match the complex slope exists but the reflected wave has zero amplitude and no defined phase. A phase reading there cannot determine the side of resonance.

**Step 6 — CHECK.** At $101\,\mathrm{MHz}$, $u=0.01$ and $B/R=\pi$. The quadratic estimate is $0.00098696$. Direct substitution instead gives

$$
x(0.01)=B\frac{0.0201}{1.01}\approx3.12604\,\Omega,\qquad
\frac{x(0.01)^2}{4R^2+x(0.01)^2}\approx0.00097626.
$$

The tone passes. A tuner seeking the direction of correction could use the imaginary part of the reflection coefficient near the match. [E2-002](ELECTRICAL_ENGINEERING.md#e2-002--one-capacitor-for-the-entire-band) asks where to place the dip when the edges matter.

### E2-002

**Step 1 — SETUP.** Tuning the center to zero uses the only adjustable component. The design question is whether moving the dip can trade excess margin at one edge for a reduction at the other.

**Step 2 — CHOICE.** Reflected power grows strictly with $|X|$ because $z/(4R^2+z)$ has positive derivative $4R^2/(4R^2+z)^2$ for $z=X^2\ge0$. It suffices to track the two extreme reactances. Holding the other input fixed gives

$$
\frac{\partial}{\partial\omega}\left(X(\omega,C)\right)=L+\frac{1}{\omega^2 C}>0,\qquad
\frac{\partial}{\partial C}\left(X(\omega,C)\right)=\frac{1}{\omega C^2}>0.
$$

The lowest frequency and smallest capacitor give the most negative candidate. The highest frequency and largest capacitor give the opposite extreme.

**Step 3 — ALGEBRA.** Denote those values by

$$
X_-(C_0)=aL-\frac{1}{a C_0(1-\eta)},\qquad
X_+(C_0)=bL-\frac{1}{b C_0(1+\eta)}.
$$

The worst magnitude is $\max(-X_-(C_0),X_+(C_0))$. Its first argument strictly decreases with $C_0$ and its second strictly increases. Their crossing solves

$$
\begin{aligned}
X_-(C_0)+X_+(C_0)&=0,\\
L(a+b)C_0&=\frac{1}{a(1-\eta)}+\frac{1}{b(1+\eta)},\\
C_*&=\frac{b(1+\eta)+a(1-\eta)}{Lab(a+b)(1-\eta^2)}.
\end{aligned}
$$

**Step 4 — DOMAIN.** Both corner values tend to negative infinity as $C_0$ decreases to zero and to positive limits as $C_0$ increases without bound. There is exactly one crossing, with the larger error decreasing before it and increasing afterward. This proves global optimality. The condition $\eta<1$ keeps every actual capacitor positive.

**Step 5 — ALGEBRA.** The acceptance inequality reduces to $0.90X^2\le0.40R^2$, or $|X|\le2R/3=33.333\ldots\,\Omega$. Using unrounded capacitances gives

| Choice | Nominal pF | Worst magnitude in ohms | Reflected fraction |
|---|---|---|---|
| Center match, 1 percent | $10.13212$ | $34.9242$ | $0.10871$ |
| Balanced, 1 percent | $10.24572$ | $32.9695$ | $0.09804$ |
| Balanced, 2 percent | $10.25904$ | $34.5199$ | $0.10647$ |

The one percent parts work with the balanced nominal value. Even the optimum fails at two percent. These conclusions assume a continuously selectable nominal capacitance and exact $R,L$.

**Step 6 — CHECK.** At zero tolerance $C_*=1/(Lab)$, so the matched angular frequency is $\sqrt{ab}$. The two errors then reduce to $L(a-b)$ and $L(b-a)$. The geometric center appears because the capacitive reactance varies inversely with frequency.

### E2-003

**Step 1 — SETUP.** The ADC retains only the values at $t_n=n/(25\,\mathrm{kHz})$ for integer $n$. A cosine of phase $\phi$ at the interfering frequency gives

$$
\cos(2\pi n\,24/25+\phi)
=\cos(2\pi n-2\pi n/25+\phi)
=\cos(2\pi n/25-\phi).
$$

Those samples could come from the wanted tone alone. No digital rule on these samples can separate two arbitrary contributions. The interference must be reduced before the ambiguity arises.

**Step 2 — CHOICE.** The capacitor current grows with frequency for fixed output voltage. Supplying that current requires a larger resistor drop. With $\omega=2\pi f$, balance of the two currents gives

$$
\frac{V_{\rm in}-V_{\rm out}}{R}=\mathrm{i}\omega C V_{\rm out},
\qquad
H_1(f;\tau)=\frac{V_{\rm out}}{V_{\rm in}}=\frac{1}{1+\mathrm{i}\omega\tau}.
$$

A buffer supplies the following section's current without drawing any from the preceding node. The individual voltage ratios then multiply.

**Step 3 — CALCULUS.** For one stage the magnitude is $g(f,\tau)=(1+\omega^2\tau^2)^{-1/2}$ and

$$
\frac{\partial}{\partial\tau}\left(g(f,\tau)\right)
=-\frac{\omega^2\tau}{(1+\omega^2\tau^2)^{3/2}}<0.
$$

A product of positive gains therefore reaches its smallest value with every time constant at $1.05\tau_0$, and its largest with every one at $0.95\tau_0$.

**Step 4 — ALGEBRA.** For $m$ equal stages at a tolerance extreme, gain $G$ means

$$
G=(1+\omega^2\tau^2)^{-m/2}
\quad\Longrightarrow\quad
\tau=\frac{\sqrt{G^{-2/m}-1}}{\omega}.
$$

Let $\omega_p=2\pi(1\,\mathrm{kHz})$ and $\omega_s=2\pi(24\,\mathrm{kHz})$. The allowable interval must satisfy both

$$
\frac{\sqrt{0.10^{-2/m}-1}}{0.95\omega_s}
\le\tau_0\le
\frac{\sqrt{0.98^{-2/m}-1}}{1.05\omega_p}.
$$

| Sections | Lower bound in microseconds | Upper bound in microseconds |
|---|---|---|
| One | $65.9822/0.95\approx69.455$ | $32.3178/1.05\approx30.779$ |
| Two buffered | $19.8944/0.95\approx20.942$ | $22.7364/1.05\approx21.654$ |

**Step 5 — DOMAIN.** One stage has no feasible interval. Two buffered stages admit the proposed $2100(10^{-8})\,\mathrm{s}=21\,\mu\mathrm{s}$. The tolerance applies to each product $RC$. Separate five percent component tolerances could give a wider product range.

**Step 6 — CHECK.** With both time constants at $22.05\,\mu\mathrm{s}$ the passband gain is $1/(1+(2\pi\,1000\cdot22.05\cdot10^{-6})^2)\approx0.98117$. At $19.95\,\mu\mathrm{s}$ the high-frequency gain is approximately $0.09950$. The stopband has little margin. [E2-004](ELECTRICAL_ENGINEERING.md#e2-004--the-missing-buffer) tests the assumption that allows the gains to multiply.

### E2-004

**Step 1 — SETUP.** Removing the buffer forces the first resistor to carry both capacitor currents. At zero frequency the capacitors draw no current, so both circuits still have unit direct-current gain. A continuity test alone would miss the difference.

**Step 2 — CHOICE.** Work backward from a specified output. With $x=2\pi f\tau$, the second node needs current $(V_1-V_2)/R=\mathrm{i}x V_2/R$. Hence $V_1=(1+\mathrm{i}x)V_2$. The first node must supply that current in addition to its local shunt current.

**Step 3 — ALGEBRA.** Multiplying the first balance by $R$ gives

$$
\begin{aligned}
V_0-V_1&=\mathrm{i}x V_1+(V_1-V_2),\\
V_0&=(1+\mathrm{i}x)V_1+\mathrm{i}x V_2\\
&=((1+\mathrm{i}x)^2+\mathrm{i}x)V_2=(1-x^2+3\mathrm{i}x)V_2.
\end{aligned}
$$

Thus the squared inverse gain is

$$
|H(f)|^{-2}=(1-x^2)^2+9x^2=1+7x^2+x^4.
$$

At $21\,\mu\mathrm{s}$, the two $x$ values are approximately $0.13195$ and $3.16673$. Substitution gives voltage magnitudes $0.94400$ and $0.07630$. Only the high-frequency requirement passes.

**Step 4 — TRICK.** For small $z$, $(1+z)^{-1/2}=1-z/2+O(z^2)$. At $x\to0$, the loaded gain is $1-7x^2/2+O(x^4)$, while the buffered gain is $1/(1+x^2)=1-x^2+O(x^4)$. Loading multiplies the leading loss by $3.5$. Both gains have zero slope at the origin, so measuring just that slope misses the effect.

**Step 5 — DOMAIN.** Let $y=x^2\ge0$. The polynomial $1+7y+y^2$ has derivative $7+2y>0$. For a target $0<G<1$ the single admissible crossing is

$$
\begin{aligned}
y^2+7y+1-G^{-2}&=0,\\
y(G)&=\frac{-7+\sqrt{49+4(G^{-2}-1)}}{2},\\
\tau(G,f)&=\frac{\sqrt{y(G)}}{2\pi f}.
\end{aligned}
$$

The passband demands $\tau\le12.210\,\mu\mathrm{s}$. The stopband demands $\tau\ge17.605\,\mu\mathrm{s}$. No common scaling works, even before component spread.

**Step 6 — CHECK.** The buffered squared inverse gain is $(1+x^2)^2$. Subtracting it from the loaded value gives $5x^2$, positive at every nonzero frequency. This agrees with the extra current demanded from the first resistor. Restoring isolation is one tested remedy. A design with unequal sections would need a fresh calculation.

### E2-005

**Step 1 — SETUP.** The point model places every charge element at distance $h$. Every element away from the center actually lies farther away. The approximation must overestimate the potential. Far above the disk, the distances become nearly equal.

**Step 2 — CHOICE.** Points around one ring all contribute through the same distance. Summing their area first replaces a two-dimensional panel by a radial integral. The ring carries charge $2\pi\sigma r\,dr$, so

$$
V(h)=\frac{\sigma}{2\epsilon}\int_0^a\frac{r}{\sqrt{r^2+h^2}}\,dr.
$$

With $w=r^2+h^2$, $dw=2r\,dr$. The integral is

$$
\frac12\int_{h^2}^{a^2+h^2} w^{-1/2}\,dw
=\sqrt{a^2+h^2}-h.
$$

**Step 3 — DOMAIN.** For $h>0$ the kernel is smooth. At $h=0$ the area factor cancels the radial singularity for $r>0$. The integral from a small radius $\delta$ to $a$ is $a-\delta$, so the potential at the surface is finite and equals the limit $\sigma a/(2\epsilon)$. This is a prescribed panel density. A conducting disk with specified voltage would require solving for its charge distribution.

**Step 4 — TRICK.** Far from the panel, subtracting two nearly equal lengths loses precision. Multiplication by the conjugate sum gives

$$
V(h)=\frac{\sigma}{2\epsilon}
\frac{(\sqrt{a^2+h^2}-h)(\sqrt{a^2+h^2}+h)}{\sqrt{a^2+h^2}+h}
=\frac{\sigma a^2}{2\epsilon(\sqrt{a^2+h^2}+h)}.
$$

**Step 5 — ALGEBRA.** The point potential is $V_p(h)=\sigma\pi a^2/(4\pi\epsilon h)$. The common factors cancel. Since the error is positive,

$$
\begin{aligned}
\frac{V_p(h)-V(h)}{V(h)}
&=\frac{\sqrt{1+(a/h)^2}-1}{2},\\
\sqrt{1+(a/h)^2}\le1.02
&\iff (a/h)^2\le0.0404\\
&\iff h\ge a/\sqrt{0.0404}\approx4.97519a.
\end{aligned}
$$

The solver can use the point model from about $9.9504\,\mathrm{mm}$ upward. At $8\,\mathrm{mm}$ the error is about $1.539$ percent. At $10\,\mathrm{mm}$ it falls to $0.9902$ percent.

**Step 6 — CHECK.** The prefactor $\sigma/(2\epsilon)$ has units of volts per meter. Multiplying it by a length gives volts. As $h/a$ grows, the denominator in Step 4 approaches $4\epsilon h$ in ratio, giving the expected potential of the total charge. The distance rule applies to potential. [E2-006](ELECTRICAL_ENGINEERING.md#e2-006--a-mesh-that-loses-the-electric-field) tests what happens when the output is its normal derivative.

### E2-006

**Step 1 — SETUP.** For fixed $s>0$ the field integrand tends to zero with height. But at $s=u$ it equals $1/(2^{3/2}u)$. A region shrinking in width like $u$ can still carry a finite contribution. A probe close to the panel tests the mesh near the axis.

**Step 2 — CHOICE.** To locate the important rings we need the accumulated field up to an arbitrary radius $b$, where $0\le b\le1$. At fixed $u>0$,

$$
\begin{aligned}
\frac{d}{ds}\left(\frac{-u}{\sqrt{s^2+u^2}}\right)
&=\frac{us}{(s^2+u^2)^{3/2}},\\
J(b,u)&=\int_0^b\frac{us}{(s^2+u^2)^{3/2}}\,ds
=1-\frac{u}{\sqrt{b^2+u^2}},\\
F(u)&=J(1,u)=1-\frac{u}{\sqrt{1+u^2}}.
\end{aligned}
$$

The one-sided limit is one. In physical units the field approaches $\sigma/(2\epsilon)$ from above the panel.

**Step 3 — DOMAIN.** For every fixed positive integer $N$, all midpoints $s_j=(j+1/2)/N$ are positive. Each summand therefore tends to zero. Conversely, at fixed $u>0$ the continuous integrand admits convergent midpoint sums. Consequently

$$
\begin{aligned}
F_N(u)&=\frac1N\sum_{j=0}^{N-1}\frac{us_j}{(s_j^2+u^2)^{3/2}},\\
\lim_{N\to\infty}\lim_{u\downarrow0}F_N(u)&=0,\qquad
\lim_{u\downarrow0}\lim_{N\to\infty}F_N(u)=1.
\end{aligned}
$$

The calculation says nothing about assigning a single normal field on the charged sheet itself.

**Step 4 — ALGEBRA.** At $u=0.001$, $N=100$, the first sample lies at $0.005$, five heights away in radial distance. Writing $z=Nu=0.1$ cancels the powers of $N$ and gives

$$
F_{100}(0.001)=\sum_{j=0}^{99}
\frac{0.1(j+1/2)}{((j+1/2)^2+0.01)^{3/2}}\approx0.469276.
$$

The exact value is $0.999000$ to six decimals. The relative error is about $53.0$ percent. The first ring alone contributes $J(0.01,0.001)=1-1/\sqrt{101}\approx0.90050$ in the exact integral.

**Step 5 — ALGEBRA.** Set $q=J(s,u)$. Then $dq$ is exactly the field integrand times $ds$. Solving for the radius gives

$$
1-q=\frac{u}{\sqrt{s^2+u^2}},\qquad
s=u\sqrt{(1-q)^{-2}-1}.
$$

At $q=0.9F(u)$ this gives $s\approx0.00986$ for the test height. Thus 90 percent comes from within a physical radius of about $9.86h$. Equal steps in $q$ divide the field contribution equally. The transformed integral is $\int_0^{F(u)}1\,dq$, exact even with one midpoint for this uniform disk. A varying density would still have to be sampled.

**Step 6 — CHECK.** The axial potential is $V(h)=\sigma(\sqrt{a^2+h^2}-h)/(2\epsilon)$. Differentiating at positive height gives

$$
-\frac{d}{dh}\left(V(h)\right)
=\frac{\sigma}{2\epsilon}\left(1-\frac{h}{\sqrt{a^2+h^2}}\right),
$$

which reproduces the field and its sign. For a triangular panel, I4-006 asks where the same concentration invalidates a pointwise limit.

### E2-007

**Step 1 — SETUP.** Let $x=N\Delta f/F_s$ be the drift in cycles over $N$ sample intervals. For the average $\bar z$,

$$
\mathbb E\bar z=A D_N(x),\qquad
D_N(x)=\frac1N\sum_{n=0}^{N-1}\exp(2\pi\mathrm{i}xn/N).
$$

The desired arrows turn by a fixed angle per sample. Independent errors have no preferred direction in the mean. Their cross terms vanish, giving

$$
\mathbb E|\bar z-\mathbb E\bar z|^2
=\frac{1}{N^2}\sum_{n=0}^{N-1}\mathbb E|e_n|^2=\frac{\sigma^2}{N}.
$$

**Step 2 — CHOICE.** The longest feasible record will win on noise. To check the signal, rotate the arrows together until the first and last make opposite angles with the real axis. The sideways components then cancel in pairs.

**Step 3 — TRICK.** Put $r=\exp(2\pi\mathrm{i}x/N)$. Multiplying the sum by $1-r$ cancels all interior terms. Using $1-e^{2\mathrm{i}u}=-2\mathrm{i}e^{\mathrm{i}u}\sin u$ gives

$$
D_N(x)=\frac{1-r^N}{N(1-r)}
=\exp\!\left(\mathrm{i}\pi x\frac{N-1}{N}\right)
\frac{\sin(\pi x)}{N\sin(\pi x/N)}.
$$

**Step 4 — DOMAIN.** For $x$ an integer multiple of $N$, the original average gives $D_N=1$. Other integer drifts give zero. Here $|x|\le1/2$, so no null occurs. The sine ratio is positive by continuity at zero. The phase of the mean is the signal phase at $(N-1)/(2F_s)$, midway between the first and last samples.

**Step 5 — ALGEBRA.** For $a_n=2\pi(n-(N-1)/2)/N$ the rotated mean response is the real average of $\cos(a_n x)$. On $0\le x\le1/2$ each term has slope

$$
\frac{d}{dx}\left(\cos(a_n x)\right)=-a_n\sin(a_n x)\le0
$$

since $|a_n x|<\pi/2$. The response is even. Thus the edge $|x|=N/256$ gives the minimum for each record. In increasing order of $N$ the retained fractions are

$$
0.99361,\qquad 0.97452,\qquad 0.90034,\qquad 0.63664.
$$

Choose $N=32$. The variance is $\sigma^2/32$ and the midpoint is $242.1875\,\mu\mathrm{s}$ after the first sample.

**Step 6 — CHECK.** At zero drift all four records retain the full tone. At $250\,\mathrm{Hz}$ a record of $256$ samples would trace a full circle and cancel it exactly. In [E2-008](ELECTRICAL_ENGINEERING.md#e2-008--a-strong-neighbor-in-the-spectrum) that cancellation becomes useful when the turning arrows belong to another tone.

### E2-008

**Step 1 — SETUP.** A bin is $2000\,\mathrm{Hz}$ wide, so the first separation is $x=2.25$. Write $D(x)=N^{-1}\sum_{n=0}^{N-1}\exp(2\pi\mathrm{i}xn/N)$. Equal weights give $\mathbb E T=A+B D(x)$. Measure the unwanted contribution by $|B D(x)|$, independently of its phase relative to $A$.

**Step 2 — CHOICE.** The taper is a constant minus a cosine. Resolve the cosine into two rotating waves. Each moves the neighbor by one bin, so we can use three copies of the same response.

**Step 3 — TRICK.** With $u=2\pi n/N$, multiplication gives

$$
(1-\cos u)e^{\mathrm{i}xu}
=e^{\mathrm{i}xu}-\tfrac12 e^{\mathrm{i}(x-1)u}-\tfrac12 e^{\mathrm{i}(x+1)u}.
$$

The tapered response is $W(x)=D(x)-[D(x-1)+D(x+1)]/2$. A full turn sums to zero, so $D(\pm1)=0$ and $W(0)=D(0)=1$. Both estimates preserve the wanted voltage.

**Step 4 — ALGEBRA.** For these noninteger arguments sum the geometric series using $D(x)=(1-e^{2\pi\mathrm{i}x})/[32(1-e^{2\pi\mathrm{i}x/32})]$. This gives

$$
\begin{aligned}
D(1.25)&\simeq0.14231+0.11106\mathrm{i},\\
D(2.25)&\simeq0.08521+0.05396\mathrm{i},\\
D(3.25)&\simeq0.06292+0.03167\mathrm{i},\\
W(2.25)&\simeq-0.01741-0.01741\mathrm{i}.
\end{aligned}
$$

The respective contributions in units of $|A|$ are $10|D|\simeq1.009$ and $10|W|\simeq0.246$. Only the taper meets the requirement at this separation.

**Step 5 — DOMAIN.** At one bin, $D(1)=D(2)=0$ but $D(0)=1$. The taper moves half the unwanted amplitude directly into the measurement, giving $W(1)=-1/2$. The contributions are now zero and $5|A|$. An exact null is valuable only to the extent that the frequency separation stays there.

**Step 6 — CHECK.** Independence gives $\mathbb E|T-\mathbb E T|^2=\sigma^2\sum_n w_n^2/N^2$. For the taper,

$$
\sum_{n=0}^{N-1}(1-\cos u_n)^2
=\sum_{n=0}^{N-1}\left(\tfrac32-2\cos u_n+\tfrac12\cos(2u_n)\right)
=\tfrac32 N,\qquad u_n=2\pi n/N .
$$

The cosines complete one and two turns. The noise variance rises from $\sigma^2/N$ to $3\sigma^2/(2N)$. Reducing leakage at $2.25$ bins costs half again as much noise power. The force loggers in E1-004 also give different rejection at the same delay by changing the weights.

### E2-009

**Step 1 — SETUP.** For real weights $w,v$, $\mathbb E(wX_1+vX_2)=(w+v)s$. Unit signal gain requires $v=1-w$. Thus

$$
\widehat s=wX_1+(1-w)X_2
=s+(2-w)Z+w n_1+(1-w)n_2.
$$

**Step 2 — CHOICE.** The second channel also measures the disturbance. Subtracting some of that reading can remove pickup while increasing the contribution from its private noise. Track the three independent sources separately. Counting the two copies of $Z$ as independent would lose the cancellation.

**Step 3 — ALGEBRA.** The variance at fixed $s$ is

$$
\begin{aligned}
V(w)&=4(2-w)^2+w^2+(1-w)^2\\
&=6w^2-18w+17=6(w-3/2)^2+7/2,\\
\frac{d}{dw}\left(V(w)\right)&=12w-18.
\end{aligned}
$$

The positive square gives the unique minimum at $w=3/2$. The estimate $1.5X_1-0.5X_2$ has variance $3.5\,\mathrm{mV}^2$. It keeps half the original supply amplitude and pays $2.5\,\mathrm{mV}^2$ in private noise.

**Step 4 — DOMAIN.** Nonnegative weights restrict $w$ to $[0,1]$. The variance decreases up to the right endpoint. Use channel 1 alone for variance $5\,\mathrm{mV}^2$, compared with $17\,\mathrm{mV}^2$ for channel 2 alone. Exact rejection requires $w=2$. The supply disappears, but $2n_1-n_2$ also has variance $5\,\mathrm{mV}^2$.

If $Z=z$ is fixed and unknown, the bias at a given $z$ is $(2-w)z$. Unbiasedness for all $s,z$ forces exact rejection. The statistical optimum depended on being able to average over supply fluctuations.

**Step 5 — CHECK.** The difference $X_1-X_2$ contains no signal. Any further weight change adds a multiple of this difference. At the optimum the covariance of the error with that direction is

$$
\operatorname{Cov}\left(\tfrac12 Z+\tfrac32 n_1-\tfrac12 n_2,
-Z+n_1-n_2\right)=-2+\tfrac32+\tfrac12=0.
$$

An adjustment by $h(X_1-X_2)$ can therefore only add $6h^2$ to the variance. In [E2-010](ELECTRICAL_ENGINEERING.md#e2-010--a-calibration-that-drifts) a single channel must measure its own disturbance at other times.

### E2-010

**Step 1 — SETUP.** Let $S$ and $R$ be the signal and reference slot sets, of sizes $n$ and $64-n$. Write the estimate and its expectation as

$$
\widehat s=\frac1n\sum_{j\in S}Y_j-\frac1{64-n}\sum_{j\in R}Y_j,
\qquad
\mathbb E\widehat s=s+\bar b_S-\bar b_R ,
$$

where $Y_j$ denotes the reading. A constant offset cancels. Independent errors contribute variance

$$
V(n)=n\frac{9}{n^2}+(64-n)\frac{1}{(64-n)^2}
=\frac9n+\frac1{64-n}.
$$

**Step 2 — CHOICE.** Moving one slot to the signal side improves that mean and worsens the reference mean. Balance the two rates of change before checking the integer counts. Equal time would make sense for equal noise levels.

**Step 3 — ALGEBRA.** Continue the expression to a real allocation $0<x<64$. At a stationary point,

$$
\begin{aligned}
\frac{d}{dx}\left(V(x)\right)&=-\frac9{x^2}+\frac1{(64-x)^2}=0,\\
\frac3x&=\frac1{64-x},\qquad 3(64-x)=x .
\end{aligned}
$$

Both denominators are positive. The second derivative $18/x^3+2/(64-x)^3$ is positive everywhere on this interval. The continuous minimum $48$ is feasible. Use $48$ signal readings and $16$ references. The variance is $9/48+1/16=0.25\,\mathrm{mV}^2$, down from $10/32=0.3125\,\mathrm{mV}^2$ at equal allocation.

**Step 4 — DOMAIN.** With a ramp the bias becomes $d(\bar j_S-\bar j_R)$. In the proposed order the mean slots are $47/2=23.5$ and $(48+63)/2=55.5$. The bias is $-32d=-0.320\,\mathrm{mV}$ for the stated drift. A later, higher reference makes the reported signal too low.

**Step 5 — ALGEBRA.** Pair each slot $j$ in the first half with $63-j$. Every pair has mean slot $31.5$. Assign eight pairs to the reference using

$$
\{4k+1,\ 62-4k\},\qquad k=0,1,\ldots,7.
$$

Use the other 24 pairs for the signal. Each mean now samples the same average offset $b_0+31.5d$. The error variances and counts are unchanged.

**Step 6 — CHECK.** The first reference pair is $(1,62)$ and the last is $(29,34)$. The schedule has one reference in each block of four. It removes every affine drift and keeps the $0.50\,\mathrm{mV}$ standard deviation. Quadratic drift depends on mean squared times, which this symmetry alone does not equalize.

### E2-011

**Step 1 — SETUP.** Write the upper tail of a standard normal variable as

$$
Q(z)=\int_z^\infty\phi(u)\,du,\qquad
\phi(u)=\frac{1}{\sqrt{2\pi}}e^{-u^2/2}.
$$

With $z=t/\sigma$, a noise-only channel crosses with probability $p=Q(z)$. In an active channel the probability is $P_D=Q(z-s/\sigma)=Q(z-5)$.

**Step 2 — CHOICE.** Increasing $t$ reduces both probabilities. In fact the fundamental theorem of calculus gives

$$
\frac{d}{dt}\left(Q((t-s)/\sigma)\right)
=-\frac1{\sigma}\phi((t-s)/\sigma)<0.
$$

The smallest allowed threshold gives the largest detection probability. A quiet scan requires every channel to be quiet. For $m$ independent noise channels,

$$
P_{\rm FA,scan}=1-(1-p)^m .
$$

**Step 3 — ALGEBRA.** Set that expression equal to $0.01$ and solve for the allowable tail probability and threshold.

$$
p_m=1-0.99^{1/m},\qquad z_m=Q^{-1}(p_m),\qquad t_m=\sigma z_m .
$$

For a numerical evaluation, bisect $[0,5]$ for each $z_m$. At a midpoint $u$, increase the lower endpoint if $Q(u)>p_m$ and decrease the upper endpoint otherwise. Use $Q(u)=\tfrac12\operatorname{erfc}(u/\sqrt2)$. After 24 steps the bracket is narrower than $3\times10^{-7}$.

**Step 4 — ALGEBRA.** With voltages in millivolts the results are

$$
\begin{array}{c|cccc}
m&p_m&z_m&t_m&Q(z_m-5)\\ \hline
1&0.0100000&2.32635&1.16317&0.99625\\
100&0.000100498&3.71776&1.85888&0.90012
\end{array}
$$

These last probabilities refer to the active channel. A false indication elsewhere in the scan does not count as finding the signal.

**Step 5 — DOMAIN.** Shared interference can invalidate the product for a quiet scan. The union bound still gives $P_{\rm FA,scan}\le100p$. Taking $p=0.0001$ therefore suffices, with $t=0.50\,Q^{-1}(0.0001)\simeq1.85951\,\mathrm{mV}$ for the stated marginal noise distribution.

**Step 6 — CHECK.** Reusing the single-channel threshold gives $1-0.99^{100}\simeq0.634$ under independence. The light would come on in most empty scans. The scale $\sigma$ was known here. In [E2-012](ELECTRICAL_ENGINEERING.md#e2-012--a-threshold-set-by-nearby-bins) the reference itself fluctuates.

### E2-012

**Step 1 — SETUP.** Let $B$ denote the mean power in the test bin, either $P$ or $10P$. Multiplying the two Gaussian densities gives the joint density $(\pi B)^{-1}\exp(-(i^2+q^2)/B)$ at voltage coordinates $(i,q)$. A threshold $y\ge0$ selects the exterior of a circle.

**Step 2 — CHOICE.** Integrate around the circle first. Every angle has the same density at a fixed radius. The area element is $r\,dr\,d\theta$, so

$$
\Pr(Y>y)=\frac{2}{B}\int_{\sqrt y}^\infty r e^{-r^2/B}\,dr
=\int_{y/B}^\infty e^{-u}\,du=e^{-y/B},
\qquad u=r^2/B .
$$

For known $P$, the noise probability above $kP$ is $e^{-k}$, giving $k_0=\ln 100\simeq4.60517$.

**Step 3 — TRICK.** For a measured reference, fix $T$ first. Independence makes the conditional tail $e^{-kT/B}$. Its average is

$$
\Pr(Y>kT)=\mathbb E \prod_{j=1}^M e^{-kY_j/(MB)}
=\left(\mathbb E e^{-kY_1/(MB)}\right)^M.
$$

The noise density is the negative derivative of its tail. The single factor is

$$
\int_0^\infty \frac1P e^{-[1/P+k/(MB)]y}\,dy
=\frac{1/P}{1/P+k/(MB)}=\frac{1}{1+kP/(MB)}.
$$

**Step 4 — ALGEBRA.** For noise alone $B=P$, so the scale cancels. With $M=16$ the naive choice gives $(1+k_0/16)^{-16}\simeq0.01747$. Solve instead

$$
(1+k/M)^{-M}=0.01,\qquad
k=M(100^{1/M}-1)\simeq5.33634.
$$

At $B=10P$ the resulting detection probability is $(1+k/160)^{-16}\simeq0.59160$. With known noise power this probability would be $e^{-k_0/10}\simeq0.63096$ at the same false-alarm rate. A low reference occasionally lowers the threshold enough to admit noise. The convexity of $e^{-kT/P}$ makes those excursions outweigh equally large upward fluctuations.

**Step 5 — DOMAIN.** This is a one-bin guarantee. Correlation between tapered frequency bins can invalidate the product, and a strong neighbor can contaminate the reference. A deterministic tone changes the Gaussian mean and would require a different signal calculation.

**Step 6 — CHECK.** As $M$ increases, set $h=1/M$. Then $k=(e^{h\ln 100}-1)/h\to\ln 100$ by the derivative at zero. An increasingly stable reference recovers the known-power threshold.

## Application references

- For the RF reflection convention, see Michael Steer, [Scattering Parameters](https://eng.libretexts.org/Bookshelves/Electrical_Engineering/Electronics/Microwave_and_RF_Design_III_-_Networks_%28Steer%29/02%3A_Chapter_2/2.3%3A_Scattering_Parameters). Here the reference impedance is real.
- For the axial disk field, see Oregon State University, [The electric field of a uniform disk](https://books.physics.oregonstate.edu/GSF/disk2.html). The disk here represents a prescribed numerical source panel.
- For the complementary error function used in the Gaussian tail calculation, see [NIST Digital Library of Mathematical Functions, Section 7.2](https://dlmf.nist.gov/7.2).
