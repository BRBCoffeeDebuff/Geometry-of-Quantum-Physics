# 88D · One speed fixes the leading error

[Index](README.md) · [Prior work and test design](zzlimit-protocol.md) · [Program](zzlimit.py) · [Data](zzlimit-data.csv) · [Pulse trials](zzlimit-trials.csv) · [Replay](README.md#replay)

**At high precision, one feature of the pulse determines the leading error.** At the crossing, how quickly does a small change in the hidden share move the wave to a distinguishable state? Measure this speed on the space of wave states, ignoring overall phase. A faster crossing leaves fewer ambiguous launches.

In the binary uniform experiment with $n$ identical single photons, the best average error is asymptotic to

$$
 \frac{C}{\lambda\sqrt n},\qquad C\ \text{numerically about }0.324 .
$$

Here $\lambda$ is that speed at the tie. The formula and a variational characterization of $C$ are proved below. The decimal is a numerical estimate. Three different experiments give the same scaled answer in the limit.

| Gains and duration | Speed | Exact-decision error at 4,095 copies, numerical | Error times speed times $\sqrt n$ |
|---|---:|---:|---:|
| 70/30, 4 | .91827 | .5512% | .32388 |
| 50/50, 4 | .73503 | .6885% | .32383 |
| 25/75, 2 | .28881 | 1.7507% | .32356 |

![Integrated error for the local sign problem and scaled errors for three independently programmed pulse settings](zzlimit.png)

## A common ruler for nearby states

Assume [88C's experiment](zzcopies.md). More generally it suffices to have a twice continuously differentiable normalized pure state near an interior binary boundary $p$, with nonzero projective speed $\lambda$, uniform share on the whole interval and a fixed binary measurement whose probability has the correct sign and margin at least $k_0 |x-p|$ for some $k_0>0$. The [88B array](zerotrace.md) supplies this last condition for the stated pulse and $0<T\le4$. It excludes faraway launches indistinguishable from the opposite side.

Use normalized real coherent displacements
$|u\rangle=e^{-u^2/2}\sum_{j\ge0}u^j|j\rangle/\sqrt{j!}$.
Let $C_R$ be the minimum integrated error for identifying the sign on $[-R,R]$ from one such state, using **length measure**, so the average error is $C_R/(2R)$. With $\rho_u=|u\rangle\langle u|$, binary decision theory gives

$$
 C_R=R-\frac12\left\|\int_0^R(\rho_u-\rho_{-u})\,du\right\|_1,\qquad
 C=\sup_{R>0} C_R.
$$

Enlarging the interval cannot decrease the minimum integrated cost. Measuring the real quadrature gives $Y\sim N(2u,1)$ in this convention. Its sign has integrated cost at most $Q=1/\sqrt{2\pi}$. Thus $C_R$ converges. The coherent state here describes a local statistical problem. No new oscillator is posited inside the star.

## Proof of the exact leading term

**Local reduction.** This is the one-parameter pure-state case of [local asymptotic equivalence](zzlimit-protocol.md). Here is a direct argument fixing the scale. Choose the phase so $v(p)=a$, $v'(p)=\lambda b$ with $a,b$ orthonormal. For $u=\lambda\sqrt n(x-p)$ in any fixed compact interval, the single state differs in norm by $O_R(n^{-1})$ from the normalized $a+u b/\sqrt n$. The trace distance of the two $n$-copy rays is at most $\sqrt n$ times that norm difference by the pure-state overlap formula. Map the normalized symmetric vector with $j$ occurrences of $b$ to number state $|j\rangle$. The resulting amplitudes of the approximate product are

$$
 (1+u^2/n)^{-n/2}\sqrt{\binom nj}\,(u/\sqrt n)^j .
$$

For each fixed $j$ they converge uniformly to the coherent amplitudes. Both number distributions have means bounded by $R^2$, giving uniform tail control by Markov. The isometry on this subspace preserves all decision probabilities in either direction by compression or arbitrary extension of the effects. Thus the compact-interval optimum for $n$ copies converges to $C_R$ in the rescaled variable. Restricting the full risk to this interval gives $\liminf \lambda\sqrt n R_n\ge C_R$ for every $R$.

**The missing tail argument.** Reserve $\lceil\epsilon n\rceil$ copies as a pilot, $0<\epsilon<1$. In the binary array decide early when the observed fraction differs from half by more than $k_0 R/(2\lambda\sqrt n)$. Otherwise use the compact optimum for the remaining copies on $|u|\le R$, where $u$ still refers to the original $n$. A wrong early answer at any $u$ has probability at most
$\exp[-2\epsilon (k_0/\lambda)^2(|u|+R/2)^2]$.
Beyond $R$, a deferral has probability at most
$\exp[-2\epsilon (k_0/\lambda)^2(|u|-R/2)^2]$.
These bounds follow from Hoeffding on the pilot alone. Their integrals over the indicated domains tend to zero as $R$ grows for fixed $\epsilon$. On the compact interval, independence means that deferral can only reduce the integrated contribution of the final measurement relative to using it unconditionally. The same local proof with the remaining copies gives limiting cost $C_{R\sqrt{1-\epsilon}}/\sqrt{1-\epsilon}$. Take the upper limit in $n$, then $R\to\infty$, then $\epsilon\downarrow0$. This gives $\limsup\lambda\sqrt n R_n\le C$ and completes the proof. No exchange of a pointwise approximation with an unbounded integral is required.

## Why neither familiar decision is exact

In [88C](zzcopies.md) the informed lower bound was $J\approx.31427$. In fact $J<C<Q$.

* Giving the magnitude permits the best binary test separately at every $u>0$. On the span of $|\pm u\rangle$, the positive and negative eigenvectors of $\rho_u-\rho_{-u}$ are $(e_u\pm o_u)/\sqrt2$, where $e_u,o_u$ are the normalized even and odd sums. To attain the optimum for every magnitude, one effect must have eigenvalue 1 on each positive vector and 0 on each negative one. These vectors for distinct positive $u,v$ have cross inner product $(\langle e_u,e_v\rangle-\langle o_u,o_v\rangle)/2$. The two overlaps are $\cosh(uv)/\sqrt{\cosh(u^2)\cosh(v^2)}$ and $\sinh(uv)/\sqrt{\sinh(u^2)\sinh(v^2)}$. Taking $v$ small at $u=1$ gives distinct limits. A finite-interval optimum exists by the signed-operator formula. Equality with the informed integral would force equality at every positive magnitude by continuity. Thus there is already strictly positive excess on one compact interval. Outside it even an unrestricted receiver cannot beat the informed cost.
* In the quadrature representation the wave is $(2\pi)^{-1/4}\exp[-(y-2u)^2/4]$. Integrating the signed outer products over both half-lines gives the kernel $\frac12 e^{-(y-z)^2/8}\operatorname{erf}((y+z)/(2\sqrt2))$. Mix the two normalized indicator functions on $[2,3]$ and $[-1,0]$ by a small real rotation of the positive half-line projector toward the negative indicator. Their cross matrix element is strictly positive. The integrated improvement has positive first derivative, twice that matrix element. The perturbation is finite rank on compact supports, so its signed integral is absolutely convergent, with no need to take a trace of the whole infinite-interval operator. This strictly improves the sign of the quadrature. It also beats the coefficient of the simple tangent majority scheme. The argument says nothing about the best adaptive sequence of individual measurements.

## Computing and testing the constant

A useful finite-window bracket comes from splitting a coherent state. Use fraction $\delta$ of the intensity for quadrature and decide early outside thresholds $\pm t$ with $t=\sqrt\delta R$. Otherwise apply the optimum for the attenuated window on the other output. With $H(t)=\phi(t)-t\Phi(-t)$ the integral of a standard normal tail, the wrong early decisions and the deferrals outside the window each cost at most $H(t)/\sqrt\delta$. Therefore

$$
 C_R\le C\le C_R/\sqrt{1-\delta}+2H(t)/\sqrt\delta .
$$

At $R=64$, $t=4.5$, the numerical endpoints are .32391 and .32474. The inequalities are rigorous. The endpoint evaluations have floating-point and quadrature uncertainty.

Run **python3 -B LocalExchange/zzlimit.py**. A symmetric quadrature gives the Gram kernel $e^{-(u-v)^2/2}$. Independently, in the number basis the signed integral couples only even $j$ to odd $k$, with block entries $\gamma((j+k+1)/2,R^2)/\sqrt{j!k!}$ using the lower incomplete gamma. Subtract the sum of block singular values from $R$. Cutting off at $N$ levels costs at most $2R\sqrt{\Pr(\operatorname{Poisson}(R^2)\ge N)}$ by projecting the pure vectors and bounding trace norms. The two methods through $R=16$ differed by under $3\times10^{-12}$. Doubling the quadrature order through 64 changed values by under $2\times10^{-12}$. The [pulse calculations](zzlimit-trials.csv) at 4,095 copies changed by under $2\times10^{-13}$ on doubling the nodes. These checks share no physical trial data. If the relative number phases are erased, both signs have exactly the same Poisson weights and error is 50% for every window.

**Small experiment.** For a separate coherent-state demonstration use one mode, real $u$ uniform on $[-1,1]$ relative to a calibrated reference, mean photon number $u^2$. At unit efficiency the best joint-mode binary measurement predicts .15750 error versus .19523 for the measured quadrature sign. A receiver would need coherent projection onto the positive eigenvectors of the signed integral, with control of number coherences, reference drift and truncation. A cutoff is bounded as above. For uniform loss replace $u$ by $\sqrt\eta u$ throughout. Randomize 10,000 independent launches per receiver. Reject no improvement if the error difference in the specified direction exceeds .01731 plus the certified differential bias, by one-sided Hoeffding at .05. Every trial receives a label. An actual implementation must model all missing signals, detector patterns and the reference energy. A null constrains that receiver. It does not refute the abstract optimum.

**What geometry earned.** One local speed replaces the full pulse calculation for the leading joint error. This works within conventional pure-state statistics. It gives no physical mechanism for reproducing the hidden launch, paying one action unit or selecting one irreversible outcome. Next examine whether a decision that can wait longer near a tie changes the resource law.
