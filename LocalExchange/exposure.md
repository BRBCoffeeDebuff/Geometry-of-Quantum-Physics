# 63C · The minimum time a mark must be at risk

[Index](README.md) · [Prior work and test design](exposure-protocol.md) · [Program](exposure.py) · [Data](exposure-data.csv) · [Controls](exposure-tests.csv) · [Steps](exposure-steps.csv) · [Profiles](exposure-series.csv) · [Replay](README.md#replay)

How long does a gap measurement put the original mark at risk? Stop identical copies at times picked uniformly over the experiment. Multiply the fraction with the bit down by the experiment's duration. This estimates an **integrated absence**, without having to watch one bit continuously.

For two frequencies one unit apart, a perfect answer requires at least **one time unit** of this exposure on average. The [square pulse](borrow.md) spends $3\pi/8=1.1781$ units. A known smooth pulse approaches one. It takes much longer on the clock. A truncated version with duration 24 spends 1.000119 units and has final bit loss $5.69\times10^{-6}$ in the simulation.

![A square and a hyperbolic secant pulse give different areas under the absence curve. The second plot compares the limiting curve to direct finite evolutions](exposure.png)

## Lower bound from overlap

Use a stable bit with projection $P$ onto bit down. The unknown gap is the **only** difference in the two dynamics. Subtract each marked energy as a scalar. In angular frequency units the Hamiltonians are $K(t)-d_jP$, $d_2-d_1=\Delta>0$. Include any probe, purification and reference in a common initial unit vector. Let $K$ be a common bounded piecewise continuous Hamiltonian, including any timed control. This is broader than [strict conservation](borrow.md).

Let $p_j(t)=\|P\psi_j(t)\|^2$, $E_j=\int p_j\,dt$ in units of time and $E=(E_1+E_2)/2$. Write $D$ for the absolute probability difference on one common final event. The [known overlap method](exposure-protocol.md) gives
$$
\boxed{1-\sqrt{1-D^2}\le \Delta\sqrt{E_1E_2}\le\Delta E.}
$$
Indeed $c=\langle\psi_1,\psi_2\rangle$ starts at 1 and
$$
\dot c=i\Delta\langle P\psi_1,P\psi_2\rangle .
$$
Integrate, apply Cauchy–Schwarz in space and time, and use $D\le\sqrt{1-|c|^2}$ from pure-state trace distance. The inequality does not require final restoration. Equal frequencies give no signal. A device given a tag identifying the gap could write the answer with zero time in the down sector. The proof specifically needs the common control.

For finite duration and positive $D$, equality with the **mean** cost is impossible. The exact slack is
$$
\Delta E-(1-\operatorname{Re} c(T))=
\frac{\Delta}{2}\int\|P\psi_2-iP\psi_1\|^2\,dt .
$$
Equality requires $P\psi_2=iP\psi_1$ almost everywhere. Hence $\|\psi_2-\psi_1\|^2\ge 2p_1$. With $v=1-\operatorname{Re}c$ we would have $\dot v=\Delta p_1\le \Delta v$ and $v(0)=0$. Integrating rules out any positive $v$. This explains the role of the long tails below.

## How the smooth limit is reached

Use the same reference arm $r$, active arm $b$ and excited state $e$ as in 63B. Assign the active arm initial probability $w$ and set $h=(d_1+d_2)/2$, $\beta=\Delta/2$. Take the exchange $g(t)=\beta\,\mathrm{sech}(\beta t)$ from $-\infty$ to $+\infty$. The pulse and its detuning phase are [standard Rosen–Zener physics](exposure-protocol.md). In the active block with diagonal $0,\delta=h-d$ and off-diagonal $g(t)$ put $u=\delta/\beta=\pm1$. Starting with unit bright amplitude, the solution is
$$
A(t)=\frac{iu-\tanh(\beta t)}{1+iu},\qquad
B(t)=\frac{-i\,\mathrm{sech}(\beta t)}{1+iu}.
$$
Differentiate to check $i\dot A=g B$, $i\dot B=g A+\delta B$ and $(A,B)\to(1,0)$ initially. The two final active amplitudes are $+i,-i$. Including the reference, the two output vectors have overlap $1-2w$. The fixed plus projection of 63B gives
$$
D=2\sqrt{w(1-w)},\qquad
p_j(t)=\frac{w}{2}\mathrm{sech}^2(\beta t),\qquad
\Delta E_1=\Delta E_2=2w.
$$
For $0\le w\le1/2$ the lower bound is exact on this infinite line. Extra active weight hurts beyond half. At $w=0.8$ the same ideal signal 0.8 costs four times as much as at $w=0.2$. The degree of freedom that does no sensing provides the phase reference.

**Cutoff check.** Start with an empty auxiliary at $-L/\beta$. Its vector differs from the analytic input there by $O(e^{-L})$, uniformly propagated by unitarity. Ending at $L/\beta$ changes the final vector by $O(e^{-L})$ relative to the ideal output, up to the common marked phase. On the window the integrated probability error is $O(Le^{-L}/\beta)$ and the excluded area is $O(e^{-2L}/\beta)$. Exact restoration and perfect discrimination at a finite duration do not follow. The time-dependent coupling still needs an external control.

## Test and failure cases

Run **python3 -B exposure.py** here. [Direct integration](exposure-data.csv) begins with zero auxiliary amplitude at each finite start. A separate run initialized on the ideal solution tests the differential equations. The [midpoint exponential check](exposure-steps.csv) at 131,072 intervals agrees in state and integral to $5\times10^{-10}$ for $L=6$. [32 additional six-state drives](exposure-tests.csv) at seed 630301, with exact eigenbasis integration of the occupation, respect the overlap bound. A deliberately gap-dependent rotation in the marked subspace violates the common-control premise and gives full difference at zero cost.

For the primary $L=6,w=0.5$ design the difference is 0.9999943. A 10% increase in amplitude cuts it to 0.97209. Moving the probe energy to 0.9 gives unequal exposures 0.74359 and 1.34244. One alternative alone need not pay a unit. The limiting **perfect** cost is the reference value one, whereas the actual finite signal requires only 0.99663 by the bound.

Use independent samples of each gap for three event rates, uniform-time absence, final absence and the final plus result. Keep every trial. Check initialization, clock, pulse, signs, auxiliary energy and readout independently, including any losses in the systematic error. At 50,000 trials per rate and absolute bias at most 0.001, reject a calibrated pulse if any error exceeds $0.001+\sqrt{\log(12000)/(2N)}=0.010692$ rounded up. The six-rate probability of a sampling false rejection is at most 0.001. To test the inequality directly take the smallest allowed difference and largest allowed integrals. **The planned precision fails** to resolve the area gain against the square value with this conservative rule. The duration multiplies the error to 0.257 time units. Even 650,000 trials per rate would only reduce this to 0.0886, just under half the separation. The systematic floor alone prevents verifying a loss near six per million. These are design calculations.

This is a bound on reversible occupation derived from ordinary quantum evolution. A mode array gives the same integrated powers. The dimensionless product of a frequency difference with an integral of a probability has no units of action and supplies no quantized energy rule.
