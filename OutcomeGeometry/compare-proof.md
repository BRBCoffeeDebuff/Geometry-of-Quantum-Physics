# 35T · When does the time minimum measure the same action as a transfer?

[Explanation](compare.md) · [Prior work and frozen tests](compare-protocol.md) · [Reproduction](README.md#replay)

## Precisely which quantities are linked?

Assume a finite set of distinct positive angular frequencies $\omega_j$, one populated spatial input and vacuum elsewhere. Use orthogonal normalized modes, integration over the whole pulse or a common period and a nondispersive balanced splitter pair. Let $\mu_j>0$ be the independently calibrated mean energy in each mode. In a classical calculation use the signed incident history $v$ with squared norm calibrated to energy. For a number state or thermal state use an **energy-matched comparison wave**. The quantum mean signed field can vanish, and it cannot simply be substituted for $v$.

Compare the pulse with itself delayed by $\tau$. The difference output has field $(v-v_\tau)/2$ and power fractions
$$
 d_j(\tau)=\frac{|1-e^{-i\omega_j\tau}|^2}{4}=\sin^2(\omega_j\tau/2).
$$
Require the **mean** energy arriving in that output by mode to be $\mu_jd_j$. This can be tested separately. Our previous quiet-filter results alone make no prediction about reuniting two occupied arms.

Use the [classical sheet](../ActionScale/boundary-proof.md) of the running integral of this difference field. Minimize integrated squared gradient in the extra smoothing coordinate with boundary data fixed. Each Fourier mode decays as $e^{-\omega_j u}$. Its primitive has squared norm $\mu_jd_j/\omega_j^2$. The two equal derivative contributions integrate to $\omega_j$ times that norm, giving
$$
 A(\tau)=\sum_j \frac{\mu_j}{\omega_j}d_j(\tau)=\tfrac14 A_{\rm sheet}(v-v_\tau).
$$
Here $A$ is an action. The factor $1/4$ belongs to the two balanced couplings, including wave normalization. The ideal line spectrum can also be treated as periodic with action per period.

Independently, apply [35S](order-proof.md#one-color) separately at each color. Each difference-output energy has the form $\epsilon_j M_j$ for an integer $M_j\ge0$ and an unknown step $\epsilon_j>0$. No assumption of a common ordered response **between colors** is made. Take $M=\sum M_j$. Assume a new weak tap of power fraction $q$ reports a genuine positive energy with probability $1-(1-q)^M$ conditional on all the levels. Separate taps with the established one-color blank law and conditionally independent quiet flags suffice. So does a known achromatic response to the total level. In the limit it suffices for simultaneous positive flags from different channels to have probability $o(q)$ with correct marginal laws. Alternatively count the **sum** of individual positive flags with resolved colors to avoid assuming anything about cross-color coincidences for the mean slope. This changes the finite score.

Let $B(q,\tau)$ denote the probability of the combined positive flag. The ratio $[1-(1-q)^M]/q$ converges to $M$ and is bounded by $M$. Integrability follows from mean calibration and finitely many colors. Thus
$$
 S(\tau)=\lim_{q\downarrow0} B(q,\tau)/q
 =\sum_j\frac{\mu_j}{\epsilon_j}d_j(\tau).
$$

**Comparison.** For a reference action $a>0$, $S(\tau)=A(\tau)/a$ at delays whose matrix $d_j(\tau_i)$ has full column rank **if and only if** $\epsilon_j=a\omega_j$ for every illuminated mode. Subtract the two expressions and apply linear independence. An open interval suffices because the even derivatives of orders $2,4,\ldots,2m$ at zero give a Vandermonde system in $\omega_j^2$ after factoring out nonzero constants. Equality on the interval extends by real analyticity here. A dark or omitted frequency cannot be inferred. A rank defect admits small nonzero changes to the positive reciprocal energies along the null space. Under the stated measurement assumptions only **first moments** enter the slope. No phase coherence between different frequencies or independent incident populations are necessary.

In particular this is a calibration test of a proposed link, with a converse. It is not a derivation of $S=A/a$ from minimization. One must have two independently measured sides. Calibrating incident joules by already multiplying the click count by $a\omega$ would make the exercise circular. Measuring $a$ with a reference mode consumes a calibration, and only the other modes then test universality. In standard optics mean photon number at the difference port follows directly from the linear transformation of the annihilation operators and the vacuum in the other input. Ideal weak detection measures that mean. This is [Fourier spectroscopy](compare-protocol.md#prior-work) in different units. A classical wave plus a Poisson instrument with mean proportional to that same action can copy the slope. A noiseless continuously divisible energy signal would register positive for every $q>0$ on any nonzero pulse in a threshold-free readout.

## Finite taps

At fixed delay, let $R(q)=B(q)/q$ and $F_3=\mathbb E[M(M-1)(M-2)]<\infty$. Since $R(q)=\mathbb E\int_0^1 M(1-vq)^{M-1}\,dv$ with the vacuum term zero, $0\le R''\le F_3/3$ by integrating $v^2$. Terms below level three have zero curvature. Integration over a square of side $q/2$ gives
$$
 0\le S-[2R(q/2)-R(q)]\le q^2F_3/12 .
$$
The upper constant is attained for distributions supported through level three. This extrapolation removes the leading pair error. For arbitrary finite-mean families there is no uniform small error from two fixed taps. Putting probability $1/K$ on level $K$ and the rest on vacuum keeps $S=1$ while both positive rates tend to zero. Any finite precision claim needs a tail bound or an alternative calibrated meter.

### Preselected two-color example

Set $(\omega_1,\omega_2)=(1,2)$ and $(\mu_1,\mu_2)=(1,2)$ in chosen units. At delays $\pi,\pi/2$ the fraction rows are $(1,0)$ and $(1/2,1)$. Thus $S(\pi)$ gives $\mu_1/\epsilon_1$ and $S(\pi/2)-S(\pi)/2$ gives $\mu_2/\epsilon_2$. Reference calibration fixes $a=1$. At the second delay, changing only $\epsilon_2$ from 2 to 4 changes the slope from 1.5 to 1. The [held-out rows](compare-controls.csv) include the degenerate delay $2\pi/3$, where swapping the altered mean populations gives identical slope.

Use $q=.2$. With an independent bound $F_3\le4$, the extrapolated means lie in $[1.486666\ldots,1.5]$ and $[.986666\ldots,1]$. For each setting take $n$ independent trigger records from fresh launches, keeping missed, dark, multiple and unreadable events, with a fixed binary assignment to unreadable flags. Randomize the order. Use
$$
 \widehat S=20\overline B_{.1}-5\overline B_{.2}.
$$
Choose the shared scale above $1.243333\ldots$ and doubled payment otherwise. Allow .02 total adverse bias in this extrapolated score **per model**. With $h=(1.486666\ldots-1)/2-.02$, the error is bounded by $\exp[-2nh^2/(20^2+5^2)]$. [19,620 launches per strength](compare-test.csv) suffice for .01 directional risk. The .02 budget means that equal absolute flag biases of .0008 would already exhaust it. Include intensity, bandwidth, phase, delay, path mismatch, efficiency, spectral uniformity, dark counts, missed events, afterpulses, recovery and timing in calibration. Independent power and meter checks, separate factorial-moment control or justified source restrictions are required. A bound on $M$ from resolved energy and a known minimum possible step can suffice. If these fail the risk claim is inapplicable. No other setting or source is assigned a decision.

## Attempts to fool the comparison

* At $\pi/2$ one of each color, two independent coherent modes, two thermal modes, or a fair choice of vacuum versus two of each give slopes 1.5. At strength one the probabilities differ, respectively $1$, $1-e^{-1.5}$, $2/3$, and $1/2$. The thermal and correlated examples have $F_3=11.25$ and $4.5$ and fail the preselected cap. Even the entire slope scan misses their different number laws and every relative spectral phase. A pure phase reversal within a mode leaves its self-delay spectrum unchanged.
* With coherent input, losing half the high-frequency detections **exactly** copies doubling that payment at fixed mean energy for every delay and strength. Both give $1-\exp[-q(d_1+d_2/2)]$. In general unknown efficiencies identify only $\eta_j/\epsilon_j$. Independent loss calibration, or actually collecting and weighing the missed energy, is essential.
* For one of each color take independent ordinary allocations to the difference port. Given both are there, use the same uniform random number to activate the two final taps with probability $q$ each. Every marginal test passes. The union has slope $d_1+d_2-d_1d_2$, equal to one at $\pi/2$. This invalidates a hidden conditional-independence assumption without changing either single-color response. Recording both flags separately can expose this.
* The upper frequency could have amount 4 and be described by an engineered counter. This is already incompatible with a calibrated common-scale model. The example isolates whether the delay scan can detect it. No quantum deviation is claimed.

## Numerical independence

The [solver](compare.py) minimizes a discrete vertical Dirichlet form using a tridiagonal linear system, exact Fourier differentiation in time and a zero top edge. At fixed mesh it checks depth truncation, then refines to 4096 layers at depth 16. The [sheet values](compare-sheet.csv) agree with spectral action to relative error below $10^{-4}$ away from zero. It independently propagates two balanced couplers and phases followed by repeated normalized mode-creation operations, averages over the given joint occupations and sums the resulting tap responses. [Input level cutoffs](compare-cutoff.csv) progress from 8 to 56 per mode, with analytic probability and slope checks to $10^{-9}$. [Strength refinement](compare-steps.csv) is separate from either numerical approximation. [Full records](compare-data.csv) include all preparations, zero delay and two held-out delays. No stochastic samples.
