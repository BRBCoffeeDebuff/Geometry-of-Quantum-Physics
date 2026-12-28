# 24C · Can the four-channel router be two distant detectors?

[Research record](README.md) · [Screen and frozen tests](remote-protocol.md) · [Actual apparatus in Note 12](../PhaseRouting/README.md#3-one-hamiltonian-for-the-decision-and-the-transfer) · 28 December 2026

## A failure without entanglement

Give Alice and Bob separately prepared systems. Alice chooses one analyzer and leaves it alone. Bob changes his. Alice has exactly 50/50 odds either way. Can the proposed geometric mechanism also leave the **amount arriving at Alice's detector** unchanged?

Try the simplest joint implementation. Give a single four-channel device the four joint probabilities. Keep all channels active. Label the first two channels “Alice plus” and the last two “Alice minus.” At the turn, hand Alice the sum of the deposits in each row. Do this on every trial, including those with action left at the center.

**This interpretation fails.** At the prescribed duration $T=8$, one proposed local port receives about 48.59% of the initial action scale in one setting and 47.87% in the other. Both of Alice's ports lose the same amount on average. The center keeps the difference. A sign-only summary normalized to what got through can hide the problem.

![Bob's two settings preserve Alice's two probability sums. Mean action in one of Alice's ports changes. The change depends on sweep duration.](remote.png)

The middle panel shows the calculated mean and an error allowance of 0.01 percentage point per setting. The other durations are numerical diagnostics. These are simulated **action fractions**, with no assumptions about photon counts. There are no laboratory measurements here.

The underlying device is one centralized oscillator with controls programmed using both settings. It can quite ordinarily respond to both. The contradiction appears if we claim Alice has a local reading of that response while Bob can change his setting outside her causal past. **Reject that extension of the model.** This supplies no evidence of physical signaling. It leaves the original centralized apparatus available for other uses.

## What has been held fixed?

Both inputs can be $|0\rangle$. Alice measures $X$. Bob measures $X$ or $0.6X+0.8Z$. Ordinary local measurement probabilities factor, giving the two tables on the left of the figure. An independent classical wave experiment with isolated arms also leaves Alice's readings unchanged. A local quantum instrument for Alice produces probabilities $\mathrm{tr}[(E_A\otimes I)\rho]$ after summing over Bob's complete readout, including all missed events. This holds for a local energy, time or joint time-and-sign readout. The unconditional distribution is unchanged, hence so is any bounded mean.

The central device instead uses these tables as its four normalized squared gains $p_i$. A single normalized complex sphere draw gives four shares $X_i$ uniform on the simplex. Draws are independent of settings. No cells are removed. Each link has identical real envelope $g(s)=0.2\sin^2(\pi s)$. Branch frequencies are $d_i=X_i/(X_i+p_i)$. The center frequency is $h(s)=-0.2+1.4s^2(3-2s)$. Start at the center and propagate

$$
\mathrm i\,\psi'(s)=T H(s)\psi(s),\quad 0\le s\le1,
\qquad H_{00}=h,\quad H_{ii}=d_i,\quad H_{0i}=H_{i0}=g .
$$

The remaining entries are zero. Fixed offsets do not affect these populations. By [Note 12's balance law](../PhaseRouting/README.md) the four normalized forward deposits are $q_i=|\psi_i(1)|^2$, and $q_0=|\psi_0(1)|^2$ is the central remainder. Our **additional readout premise** is that Alice can see $Q_+=q_1+q_2$ and $Q_-=q_3+q_4$ locally in units of a setting-independent $N$. No reset or adjustable decision time enters. $T$ is in the original sweep units. These symbols describe a proposed classical transfer and do not convert fractional action to clicks.

## Result at the preselected duration

| Bob's probabilities | Mean $Q_+$ | Mean $Q_-$ | Mean center |
|---|---:|---:|---:|
| 0.50, 0.50 | 0.485907 | 0.485907 | 0.028187 |
| 0.90, 0.10 | 0.478682 | 0.478682 | 0.042636 |
| 0.70, 0.30 held out | 0.485784 | 0.485784 | 0.028431 |

The equality of the two means in a row follows by exchange symmetry. The first two mean $Q_+$ values have [separate enclosures](enclosure.csv) of $[0.485807,0.486007]$ and $[0.478582,0.478782]$ under the numerical assumptions below. Thus the change in the proposed local mean is between **−0.007425 and −0.007025**. The corresponding change of the mean center has the opposite sign and twice the magnitude. The held-out line is a quadrature estimate only.

The same result applies to a singlet measured at relative axis dot products 0 and $-0.8$. The second table then has rows $(0.45,0.05)$ and $(0.05,0.45)$. Permuting the last two cells maps the product calculation to it exactly since the links and share distribution are exchangeable. No shift in the latent dimension or collapse timing is involved.

**A check on a shared analogue.** Use the primary two settings at $T=8$, interleaved independently of the source. Calibrate the four links, exponent and frequency law, share generator, turn timing, incident scale, offset constancy, center monitor and absolute response of each port independently. Measure every action, retain all launches and compare the difference of the two sample means of $Q_+$. The dominant risks are setting-dependent loss, miscalibrated detunings, a changed incident scale and finite precision in preparing the normalized shares. A passive simulator of the exact same central Hamiltonian makes the same prediction.

For a conservative prospective test, 4 million independent bounded readings per setting give a simultaneous 99% Hoeffding radius of $2\sqrt{\log(400)/(8\cdot10^6)}<0.00174$ for the difference. Require total systematic uncertainty at most 0.0005 per mean, including calibration of model inputs. Use an interval of radius 0.00274. Reject the specified extension if the interval misses the predicted range. Reject equality of the means for this shared apparatus if it excludes zero. If the support, independence or deterministic calibration budget fails, these counts do not justify inference. The count and budget are a sensitivity calculation made after seeing the simulation. The four other durations and the intermediate setting are diagnostics. A centralized experiment would test implementation accuracy only. There is no reason here to build a distant signaling experiment.

## Why the difference cannot be a numerical artifact at every speed

### A short-sweep proof independent of the propagation code

Let $D(T)$ be the biased minus balanced expectation of $Q_+$. Write $G=\int_0^1 g=1/10$ and take a time variable $s$ with probability density $g/G=1-\cos(2\pi s)$ on the sweep interval. Its variance is $V=1/12-1/(2\pi^2)$. This is integration over the pulse, unrelated to a detection-time hypothesis.

Remove the diagonal phases by the interaction picture. The first transition into $i$ has amplitude

$$
-\mathrm iT\int_0^1 g(s)e^{\mathrm iT\varphi_i(s)}\,ds,\qquad
\varphi_i(s)=d_i s-\int_0^s h(u)\,du .
$$

The next contribution to that arm involves three transitions, with leading term $+\mathrm iT^3 m G^3/6$, $m=4$, since there are $m$ choices of intermediate branch and time ordering gives $1/6$. Two transitions land back at the center. The squared modulus of the first integral uses the variance of $\varphi_i$. The cross term with the three-transition amplitude is independent of $d_i$ to order four. Real $H$ makes the probabilities even in $T$ by complex conjugation. Thus

$$
q_i=T^2G^2-T^4\left[G^2\mathrm{Var}(\varphi_i)+mG^4/3\right]+O(T^6).
$$

The real function $h(s)-1/2$ is odd about the midpoint. Its integral from zero to $s$ is even about the midpoint. The pulse density is symmetric. Hence $\mathrm{Var}(\varphi_i)=V(d_i-1/2)^2+\text{constant}$ where the constant cancels across settings.

The marginal of each share is $\mathrm{Beta}(1,3)$ even though the four are dependent. With natural logarithms,

$$
\begin{aligned}
f(p)&=\int_0^1 3(1-x)^2\left(\frac{x}{x+p}-\frac12\right)^2dx\\
&=\frac14-3p\left[(1+p)(1+3p)\log(1+1/p)-\frac52-3p\right],\\
D(T)&=-G^2 V\, [f(0.45)+f(0.05)-2f(0.25)] T^4+O(T^6).
\end{aligned}
$$

The bracket is between 0.06705 and 0.06706. [Exact rational checks](coefficient.py) bound the logarithm using $2\,\mathrm{atanh}(1/(1+2p))$ with 256 positive terms and a geometric tail. They also compare the result with independent quadrature. The coefficient is about $-2.19087\times10^{-5}$.

For an explicit remainder, subtract $I/2$ from $H$, which changes only a common phase. Its norm is bounded by $0.7+0.4=1.1$ from the diagonal and link parts. The density-matrix commutator has induced trace norm at most 2.2. Its time-ordered series bounds each degree $j$ contribution to any projected probability by $(2.2|T|)^j/j!$. The contrast has two terms. For $0<T\le10^{-3}$ the sum of all remaining terms divided by $T^4$ is at most

$$
\frac{2(2.2)^6\,10^{-6}}{720(1-0.0022/7)}<3.16\times10^{-7}.
$$

The leading coefficient magnitude exceeds $1.86\times10^{-5}$ even using $3<\pi<22/7$. Therefore $D(T)<0$ on this interval. Uniform absolute convergence of the commutator series on bounded complex $T$ also proves that the averaged contrast is analytic. Since it is not identically zero, its zeros are isolated at every finite duration. This argument alone gives no sign or useful effect size at a particular longer duration.

### The opposite limit

For fixed positive weights and almost every draw the ideal slow sweep transfers all action into the least-detuned arm. By the known selector law and dominated convergence, both means tend to $1/2$ in both settings, and the mean center tends to zero. That limit need not be monotone. For the exact selector at a fixed four-dimensional share count, the probability of winning cell $i$ and minimum score above $r\in[0,1]$ is $p_i(1-r)^3$ by translating and rescaling the remaining simplex. A clock reading only a common function of that score would pass this particular unconditional marginal test. Its physical availability is unproved. Fixed counts solved the earlier [active-mode clock problem](../PhaseRouting/FollowUp/experiments.md#unconditional-remote-audit) only for that ideal statistic. The finite transfer has a different dependence on detunings.

## Verification at $T=8$

[First design e36d7f6](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/tree/e36d7f6a0c74d17b332633a8481fa69b78a965f9) · [First results 81dcf5d](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/tree/81dcf5dc0d225d0c560c982684f118119d2bedb5) · [Bounded-error follow-up d7ef488](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/tree/d7ef48805b9688a4ecd30607583e621a4a0a1213)

### Numerical evidence first

The [new integrator](forward.cpp) solves the five complex amplitudes by classical fourth-order Runge–Kutta, subtracting the common frequency 0.5. It never selects an arm. The [independent comparison](remote.py) uses a dense Hamiltonian at the original frequency origin and adaptive DOP853. Over 12 seeded draws for each of five durations and four tables, the largest fine-step population difference was below $1.50\times10^{-9}$. [All comparisons](solver.csv).

Take $a$ the first row's total share, with density $6a(1-a)$, and independent uniform splits $b,c$. Then

$$
X=(ab,a(1-b),(1-a)c,(1-a)(1-c)).
$$

The Jacobian is $a(1-a)$, giving uniform simplex density 6. Tensor Gauss–Legendre orders 8, 14, 22 and 32 were varied separately from time resolution. At $T=8$ the last change in mean contrast was below $1.65\times10^{-10}$ for space and $8.65\times10^{-10}$ for the separate time refinement. These are convergence diagnostics. The following enclosure uses explicit bounds instead. [Grid results](router.csv) · [Contrasts](contrast.csv) · [Figure script](plot.py).

### Error budget for the primary setting pair

[enclose.py](enclose.py) uses the same RK formula with rationally approximated controls, 512 time steps and $64^3$ weighted points per setting. The enclosure assumes ordinary round-to-nearest IEEE binary64 for basic arithmetic, correctly implemented complex component operations, and the compilation switches in the script. It is an analytic error budget checked in code, not a machine-verified interval proof. Bounds are per mean.

**1. Cubature truncation.** Continue one variable at a time to the Bernstein ellipse for $[0,1]$ with parameter $\rho=1.33$ and keep the other two real. Each share is affine in that variable with endpoints in $[0,1]$ and real part at least $-\eta$, where $\eta=(\rho+\rho^{-1}-2)/4$. The detuning has no pole inside and

$$
|\Im d_i| \le \frac{p_i}{2(p_i-\eta)}
\le \frac{0.05}{2(0.05-\eta)}=M .
$$

Use the analytic continuation of the probability $\sum_{i=1}^2 \psi_i(z)\overline{\psi_i(\bar z)}$. Only the imaginary diagonal affects the squared-norm growth of the complexified evolution. Differentiating the norm gives $\|\psi(1,z)\|\le e^{8M}$. Thus the continued probability is bounded by $e^{16M}<e^{14}<(11/4)^{14}$, denoted above by the last upper bound $B$.

A degree $k$ Chebyshev truncation errs by at most $2B\rho^{-k}/(\rho-1)$, by summing coefficient bounds from the ellipse. Each one-dimensional positive quadrature has norm one, so the error is at most twice the uniform approximation error. The degree-two density factor in $a$ reduces guaranteed polynomial exactness from 127 to 125. The weights still sum to one. Telescope the three real-coordinate integrations to bound the total by $12B\rho^{-125}/(\rho-1)<1.70\times10^{-8}$.

**2. Time truncation.** For a complex step $z$ from any real starting time $s\in[0,1]$ with $|z|\le1/12$, the shifted center has modulus at most $0.7+2.1/12+4.2/12^2+2.8/12^3$. The off-diagonal star has norm at most $0.4\cosh^2(\pi/12)$. With $T=8$ the total generator norm is below 11. On this disk the exact propagator has norm below $e^{11/12}<3$. So does the RK step, since its four stage norms give the fourth-degree exponential majorant at $11/12$. The first five Taylor coefficients through degree four coincide by classical RK4 order, applied to the nonautonomous equation by adjoining $s'=1$. Cauchy's estimate bounds the one-step difference by

$$
\epsilon_s=6\,(12/512)^5/(1-12/512).
$$

The exact real-time evolution is unitary. Thus the numerical step operator norm is at most $1+\epsilon_s$ before rounding. Allow also $10^{-10}$ absolute wave-vector error per step for arithmetic as detailed below. Put $x=512(\epsilon_s+10^{-10})$. The accumulated state error is bounded by $(1+\epsilon_s+10^{-10})^{512}-1\le x/(1-x)=e_s$. This follows by induction from the recurrence for the error against the exact unit-norm solution. The probability error is at most $(2+e_s)e_s<4.46\times10^{-5}$.

**3. Inputs and rounding.** The following deliberately loose allowances make the floating assumptions auditable.

* Each Legendre root is bracketed by strict sign changes in disjoint rational intervals, using the integer recurrence for $j!\,b^jP_j(a/b)$. All 64 intervals are accounted for. On mapping to $[0,1]$ node error is below $10^{-15}$. The weights are $(1-z^2)/(64P_{63}(z))^2$ for a root $z$ on $[-1,1]$. The derivative bound $|P'_{63}|\le64^2$ by the Markov polynomial inequality and $|P_{63}|\le1$ bounds the weight error by $10^{-11}$ relative, checked at each node. The mapped nodes stay at least 0.0003 from an endpoint, so the density factor and weight products together have relative error below $10^{-9}$.
* The rounded products and complements in each share differ from exact-node shares by less than $4\times10^{-15}$. For $p\ge0.05$ the sensitivities of $x/(x+p)$ to $x,p$ are bounded by 20 and 5 on the unrounded domain. Including the representation of the four gains and arithmetic gives absolute frequency errors below $2\times10^{-13}$. The pulse samples use rational polynomials for the center and a degree-36 cosine about the midpoint for the links. Machin's identity with alternating arctangents bounds $\pi$. The cosine remainder is below $(22/7)^{38}/38!$. The converted entries differ by less than $2\times10^{-15}$.
* For clarity the code uses step $8/512$ and the shifted matrix before multiplying by 8. Each state entering a step has norm below 1.001 by the error recurrence. Each stage vector has norm below 2, since the shifted real matrix norm is at most 1.1 and the step is at most $1/64$. Even taking absolute intermediate component sizes below 32, each basic rounded real operation costs less than $4\times10^{-15}$ in absolute error. For a fixed input, a row of the slope uses at most 12 such operations per component with coefficients below one. Combining the five complex entries, frequency and pulse errors gives a slope error below $2\times10^{-12}$ in norm. An update of a fixed vector by a supplied slope or weighted final slopes costs below $10^{-12}$ in norm including the stored $dt/6$. More explicitly, propagate a stage-vector error $v$ to a slope error at most $1.1v+2\times10^{-12}$, then to the next vector error at most $10^{-12}+(1.1v+2\times10^{-12})/64$ relative to a step from the same input. Starting at zero for the first stage gives a local error below $10^{-10}$ with room to spare. This also closes the assumed norm bounds by induction.
* The code squares the first two components and uses positive-weight summation. Even naive forward addition at 262,144 points costs below $10^{-9}$ on these bounded nonnegative contributions under the usual binary64 error bound. It uses accurate summation. A separate $10^{-7}$ total allowance covers weights, final products and summation.

The combined per-mean budget is below 0.000045. The reported intervals use 0.0001 on either side of the six-decimal centers. This covers decimal rounding too. The assumptions exclude physical error in preparing the apparatus, which must be budgeted separately.

## Decision and simplicity check

A conventional local description removes Bob's choice by summing his exhaustive effects. It needs no hidden four-way gain table at Alice. The proposed joint star adds three independent shares, a center, four oscillators and a setting-dependent control law. It fails the unconditional local-action comparison already on a product input. Do not patch the failure by hiding trials, normalizing to successful transfers, choosing an isolated sweep duration or treating a threshold as a microscopic detector. Keep the star as an engineered joint device. A fundamental proposal must say which local variables couple to matter and preserve their full unconditional statistics.

The failure does not explain where a discrete record comes from. It narrows the next question. Can one retain a common phase geometry and local meters while giving an explicit mechanism for a record that survives the established Bell constraints?
