# 31T · Earliest transmission from a finite rejection record

[Start with the two-tick example](reject.md) · [Prior work and preregistered comparison](reject-protocol.md) · [Reproduction index](README.md)

## The finite problem

One complex, energy-normalized incident amplitude per tick. A device starts empty. It is linear, causal, passive for pulse trains, and invariant under a shift of time. The rejected modes have vector impulse coefficients $d_0,\ldots,d_n$ through tick $n+1$. The accepted modes are disjoint. There can be more unobserved exits. All timing is relative to the reference propagation fronts, with no contribution from a later input at an earlier tick.

On indices $0,\ldots,n$ write $T$ for convolution by the rejected impulse, truncated at $n$. Only the quadratic form $B=T^\dagger T$ is observed. A unit pulse train $x$ gives a total rejected fraction $x^\dagger Bx$ by the deadline. The prompt accepted fraction from a single flash is $q$. Put $M=I-B$.

**Result.** For compatible data the set of possible $q$ is precisely $[0,Q]$, where

$$
Q=\min_{x_0=1}x^\dagger M x
=\min_{x_0=1}\left\|M^{1/2}x\right\|^2
=M_{00}-M_{0r}M_{rr}^{+}M_{r0}.
$$

Here $r=1,\ldots,n$ and $+$ denotes the Moore–Penrose inverse. This is a squared distance from one column to the span of the others. The minimization is [Arlinskii's Theorem 6.5](https://arxiv.org/pdf/1109.4020) for scalar input. The central extension in Theorem 6.17 supplies the extremal interpretation. Below is an elementary proof with a construction that uses the measured energy form. We claim no new Schur theorem.

**What needs measuring.** For $L=n+1$ ticks, $L^2$ preparations suffice. Single ticks give the diagonal. For each $j<k$ use $(e_j+e_k)/\sqrt2$ and $(e_j+i e_k)/\sqrt2$. Subtract half the sum of the two diagonals to get $\mathrm{Re}\,B_{jk}$ and $-\mathrm{Im}\,B_{jk}$. The coefficient Gram matrix follows without access to the individual rejected fields,

$$
d_j^\dagger d_k=B_{n-j,n-k}-B_{n-j+1,n-k+1},
$$

with out-of-range entries zero. This is the difference of two overlapping sums. Factor the positive matrix to obtain possible $d_j$, unique up to an output isometry on the occupied span. Its rank must fit the number of available modes. Also require $M\ge0$. If the first test fails, a positive contraction $B$ alone cannot certify stationarity. For example $\operatorname{diag}(.20,.60)$ is a contraction but an identical later launch cannot give more rejected energy with less time to collect it. A switch can produce that record.

## Proof and construction

1. **Bound.** For any train $x$ the first accepted energy is $|x_0|^2 q$ by causality and linearity. It and all rejection through the deadline together cost at most $\|x\|^2$. This gives the minimum as an upper bound even without stationarity, provided the response to the first pulse is fixed. For positive $M$, the cross term annihilates $\ker M_{rr}$, so completing the square gives the stated formula and a minimizer with $Mx=Qe_0$.
2. **A cancellation identity.** Regard the minimizing $x$ and $y=Tx$ as vector polynomials in the delay variable $z$ (scalar for $x$). With $S$ one truncated right shift, $TS^k x=S^k y$. Therefore
   $$
   \langle S^k x,x\rangle-\langle S^k y,y\rangle
   =\langle S^k x,Mx\rangle=Q\,1_{\{k=0\}} .
   $$
   These are all the nonnegative autocorrelation lags. On the unit circle,
   $$
   |x(z)|^2-\|y(z)\|^2=Q .
   $$
3. **No unstable inverse for $Q>0$.** The identity rules out a unit-circle zero. Suppose $x$ has a zero $\alpha$ strictly inside, necessarily nonzero since $x_0=1$. Write $x=(1-z/\alpha)u$ and $v=(1-\bar\alpha z)u$. Then $v_0=1$ and $x=-A v/\alpha$ with $A=(z-\alpha)/(1-\bar\alpha z)$ of unit modulus on the circle. Thus $\|x\|^2=\|v\|^2/|\alpha|^2$. Multiplication by $A$ before truncation is isometric and causal, hence $\|Tx\|^2\le\|Tv\|^2/|\alpha|^2$. This would give $Q\ge Q/|\alpha|^2>Q$.
4. **Attainment.** The rational column with rejected component $y(z)/x(z)$ and accepted component $\sqrt Q/x(z)$ is stable and causal. Its boundary norm is one, so convolution conserves total pulse energy. Since $x_0=1$ the quotient reproduces every specified rejected tap. Its immediate accepted amplitude is $\sqrt Q$. This constructs a passive input-output map directly. For a finite conservative realization one can also use the usual Schur cascade below. At equality an input $x$ spends all available energy in the named records. All later accepted terms and all rejected terms beyond $n$ must vanish on this input. This forces the same quotients up to output isometries.
5. **Singular case.** If $Q=0$, take a minimizing $x$ of least polynomial degree. An interior zero permits the replacement $v$ from step 3 with zero residual energy. In fact for $|\alpha|<1$ both $v$ and $x$ then lie in $\ker M$. A linear combination with first entry one cancels their leading terms, contradicting minimal degree. Unit-circle zeros can be canceled from $y/x$ because every component of $y$ vanishes to at least the same order there by the circle identity. Thus $y/x$ alone gives a causal isometric rejected column, with zero accepted energy. For any compatible device this input expends its whole energy by the deadline at rejection. The entire accepted transfer must vanish since $x_0=1$. This covers even a perfect reflector with one tick of delay.
6. **All smaller values.** Mix the accepted wave with a delayed copy in distinguishable submodes in proportions $\lambda$ and $1-\lambda$ in power. The first value is now $\lambda Q$. If just one accepted mode is available, multiply its transfer by $(c-z)/(1-cz)$ for $0\le c<1$ with $c^2=\lambda$. Its modulus is one on the circle. The case $\lambda=1$ needs no change. No rejected measurement changes, even at later times.

The argument establishes compatibility for the two matrix tests with sufficient output space. It does not guarantee a prescribed microscopic material, thickness or bound on internal memory.

## A network check independent of the bound

The [solver](reject.py) sends pulses through a cascade. At stage $j$ let $\gamma_j$ be a column of norm at most one and $\delta_j=\sqrt{1-\|\gamma_j\|^2}$. For a forward scalar $v$ and a returning column $r$ the instantaneous mixer is

$$
\begin{pmatrix} y\\v'\end{pmatrix}
=
\begin{pmatrix}
\gamma_j & I-\gamma_j\gamma_j^\dagger/(1+\delta_j)\\
\delta_j & -\gamma_j^\dagger
\end{pmatrix}
\begin{pmatrix}v\\r\end{pmatrix}.
$$

The columns are orthonormal by multiplication. The forward rail goes immediately into the next stage, the returned vector takes one tick to reach the preceding stage. The end return starts and remains zero. This is a choice of relative delays after removal of a common front time. The simulation checks energy in both exits and in every delay at every step. The prompt power is $\prod_j\delta_j^2$ since no return has arrived. No optimized pulse or eigenvalue is used to evolve the network.

For two ticks put $a=\|d_0\|^2,b=\|d_1\|^2,c=d_0^\dagger d_1$. For $a<1$,

$$
Q=1-a-b-\frac{|c|^2}{1-a},\qquad x_1=\frac{c}{1-a}.
$$

In the example $a=.5,b=.125,c=.25$. One flash gives only $1-a-b=.375$. Coherence reduces this by .125 to .25. Orthogonal echoes have $c=0$ and no improvement. With $x_1=.5$ the optimal polynomial is $1+.5z$, and $y=(1+z)/\sqrt2$. Thus two stages with $\gamma_0=\gamma_1=1/\sqrt2$ attain the bound. The [pulse table](reject-pulses.csv) gives .75 for the reversed pair's upper bound and .50 for an uncontrolled phase averaged uniformly, the same as the quadrature example here. If both channels count the same energy, even a direct unattenuated route measured twice would give a false violation. The disjointness condition is essential.

[Data](reject-data.csv) reconstruct $B$ from simulated energy measurements and compare the resulting minimum to direct real-coordinate minimization using the mixer as a black box and to a cascade truncated in depth. The complex five-stage and two-mode four-stage examples give .2646578025 and .2828868075 respectively at their full tested depths. The spectral identity and a 512-tick comparison between reconstructed filters and physical mixers agree within $10^{-9}$, and the separate optimizer within $10^{-6}$. The tiny negative $-2.5\times10^{-32}$ in the delayed perfect reflector is floating-point residual. [Controls](reject-delays.csv) include an extra stage with $\gamma_2=.8$, giving .09 with identical first two rejection taps. The output delay changes .25 to zero and leaves all rejection taps fixed.

**Ill conditioning.** [Tail checks](reject-refine.csv) at the nearly reflecting pair leave $1.96\times10^{-5}$ of the input circulating even after 512 ticks. That energy cannot be assigned to absorption. The first two ticks suffice algebraically. Yet the complement matrix has condition number about 200,000. A [perturbation](reject-noise.csv) of $+10^{-7}$ in a measured diagonal destroys passivity, and the opposite shift raises the inferred maximum by a factor of about 251. Fitting a nearly singular matrix without error intervals would be misleading.

## A two-setting test

For a **fixed** pair with first-slot weight $w=.8$, write $s$ for its observed rejection by tick two. Then $wq+s\le1$. No matrix inversion or search over the data is needed. In single-photon mechanics the reduced early input is a mixture with weights $w$ for one photon and $1-w$ for vacuum. With a silent vacuum and causal readout, first acceptance has probability $wq$. A rejected photon on that launch is mutually exclusive. The same bound follows directly from ordinary probability. A passive classical device gives the corresponding energy fractions. Neither derivation requires physical distance minimization.

Count all independent launch triggers, randomizing one flash versus the specified pair. Use an independent reference clock and bypass runs to calibrate the first weight, disjoint outputs, dark counts, input photon number, port leakage, switching transients, dead time and gate edges. Require the combined adverse shift of each ideal rate, including the first-weight error converted to an equivalent probability, to be at most .005. Uncounted exits weaken the upper test. Previously stored energy, extra photons, an early response to the second pulse, or a label leaking from the source could invalidate the comparison. Keep coincidences and misses in the raw record. The ideal single-photon experiment has at most one detection. This test needs high enough collection for the stated power.

Use 131,072 launches per setting. Reject the common model and calibration only if

$$
.8(\hat q-.010)+(\hat s-.010)>1.
$$

Hoeffding and a union bound give $4\exp[-2(131072)(.005)^2]=.005700$ as a bound on any sampling overrun. For $q=.33,s=.80$ even the adverse simultaneous allowances leave a lower .31 against a ceiling .275. This bounds miss probability by the same number for the designated alternative, conditional on sensitivity and independent trials. [Design](reject-design.csv) and [binomial simulations](reject-test.csv) include a smaller exploratory run and simultaneous 99% ranges for eight counts. The large run passes for the attaining example and rejects for the switched control. Such a control can arise by changing the device between settings. Neither result distinguishes quantum theory from classical energy propagation with the stipulated readout.

Reproduce via [the index](README.md) with reject.py then reject_plot.py, seeds 3120001–2 and one BLAS thread. The two-setting inequality is the simplest useful part. Complete tomography answers a different question about *all* possible completions. Only the latter needs time-translation invariance.
