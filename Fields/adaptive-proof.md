# 26Q · A sharp resource distinction for continuous decisions

[Reader account](adaptive.md) · [Protocol and related work](adaptive-protocol.md) · [Numerical implementation](adaptive.py)

## 1. Experiment and result

Use the two definite path inputs $A,B$ with equal priors and the diagonal probes of [26O](watch-proof.md). The binary reader sees the available probe records and settings, never an input label or a further direct measurement of the path. The control may depend causally on the observed record. Assume that the channel obtained by ignoring **everything** except the paths has coherence multiplier $e^{-t}$ from launch at every time through a chosen deadline $T>0$. Time is in reference decay units. Arbitrary conditional rates are allowed in place of the stronger interval guarantee of 26O.

Write $R_t=2p_t-1$ for the posterior imbalance, a continuous martingale under the equal-prior record law starting at zero. Let $g_t\ge0$ be the local rate paid for monitoring, in units of the reference rate. The quantitative control premise is
$$
d[R]_t\le 2g_t(1-R_t^2)^2dt .
$$
For an efficient real Gaussian probe this holds with equality by [26O §2](watch-proof.md#2-from-loss-of-interference-to-the-rate-of-evidence). The converses below need only $d[R]_t\le2g_tdt$. The integrated cost is $\int_0^T g_tdt$, and the trial peak is $K=\operatorname{ess\,sup}_{0<t<T}g_t$ in time. No relation to a cost in joules is assumed.

Set $c=e^{-T}$ and $d=\sqrt{1-c^2}$. For any binary decision by $T$ define $D$ as the absolute difference in its yes rates on the two definite inputs. The following are conditional claims.

* The maximum over independent real Gaussian rate schedules is $\operatorname{erf}\sqrt T$.
* With adaptive stopping and rescheduling, the exact maximum $d$ is achieved by a continuous monitor, with finite expected integrated rate and almost surely finite peak. **Every** exact implementation in the stated continuous class has infinite expected peak.
* With $K\le L$ on every trial and $L\ge1$, the optimal shortfall from $d$ has order $1/L$ as $L\to\infty$ for every fixed $T>0$. The bounds do not determine the best constant or the optimal controller at a finite cap.

Here $T$ is a monitoring deadline, unrelated to the original sweep. The maximum $d<1$ concerns the quality of a binary decision. It never requires full certainty.

## 2. Why randomizing the clock independently is insufficient

The maximum yes difference for a given record experiment is its total variation distance, $\mathbb E|R_T|$. This follows immediately from the equal-prior mixture of the two record laws and is attained by the sign of $R_T$. The affinity of the same laws is $\mathbb E\sqrt{1-R_T^2}$. It is at least the unread coherence amplitude by Cauchy–Schwarz on the underlying record amplitudes. Therefore
$$
D^2\le(\mathbb E|R_T|)^2\le\mathbb E R_T^2\le 1-e^{-2T}.
$$
Equality requires $|R_T|=d$ almost surely. This is the usual two-path complementarity inequality. A single binary measurement with the corresponding overlap attains it by a jump.

An independent rate schedule with integrated strength $A$ gives a conditional contrast $\operatorname{erf}\sqrt A$ by the Gaussian likelihood test. Even providing the entire schedule to the reader cannot give more than its average. The curve $f(z)=\operatorname{erf}\sqrt{-\log z}$ is concave on $[0,1]$ because $f'(z)=-1/(\sqrt\pi\sqrt{-\log z})$ inside. Jensen and $\mathbb E e^{-A}=c$ give the first claim, with equality for constant strength. Infinite budgets on some paths are allowed by continuity at $z=0$. A random independent *jump* is outside this argument.

## 3. An exact adaptive construction

Put $a=\operatorname{arcosh}(1/c)$, so $\tanh a=d$. Use the intrinsic half log likelihood $X_v$ with equal priors, and freeze the measurement when $|X_v|=a$ for the first time, denoted by $\sigma$. This is the established [weak measurement construction](adaptive-protocol.md#closest-prior-results). The extra question is how to run the clock under the prescribed channel.

Under the fair reference probability $P_0$ the coordinate is a standard Brownian motion. Under definite path $A$ or $B$, up to $v\wedge\sigma$ the record likelihoods relative to $P_0$ are
$$
\exp[\pm X_{v\wedge\sigma}-(v\wedge\sigma)/2].
$$
The stopping rule is the same function of the observations for both inputs. These stopped exponential martingales are bounded by $e^a$. Real positive Kraus amplitudes are the square roots of the likelihoods. The unread coherence at intrinsic horizon $v$ is their integrated product
$$
C(v)=\mathbb E_0 e^{-(v\wedge\sigma)/2},\qquad
J(v)=e^{-v/2}P_0(\sigma>v),\qquad C'(v)=-J(v)/2 .
$$
The endpoint identity $C(\infty)=1/\cosh a=c$ follows by averaging the two martingales at exit. In particular simply running the ordinary clock and stopping early gives $C(2t)>e^{-t}$ for $t>0$. It fails the calibration.

Choose physical time by the **ensemble** rule
$$
t(v)=-\log C(v),\qquad
g(v)=\tfrac12\,dv/dt=C(v)/J(v)
$$
on still-active paths and zero on stopped paths. The clock is specified in advance, with stopping decided by the probe stream. It is increasing from 0 to $T$ in physical time. The active rate starts at 1 and increases without bound. Indeed $C/J\ge1$ and the logarithmic derivative of $C/J$ equals $(1-J/C)/2$ plus the nonnegative exit hazard under $P_0$. Every trial exits before $T$ almost surely, so each individual trajectory has a finite peak. This schedule implements the required unread channel for all inputs. A subsequent constant rate could extend it past the deadline.

At exit $R=\pm d$, and the sign gives contrast $d$. By symmetry the yes rates are $(1+d)/2$ and $(1-d)/2$. The actual time spent in intrinsic units has mean $a\tanh a$ under the equal-prior physical law by the known first-exit formula in 26O. The expected integrated rate is half of that, $ad/2$. The **fair reference** exit distribution is different. Confusing those measures gives the wrong cost.

## 4. Every exact implementation needs infinite mean peak

At fixed $T$, suppose $D=d$. Write $X=R_T$, $m=R_{T-\delta}$, $U=X-m$ for $0<\delta\le T$. These symbols are local to this argument. Since $X=\pm d$ and $\mathbb E[X\mid\mathcal F_{T-\delta}]=m$, the conditional variance is $V=d^2-m^2$. The known curve gives
$$
\mathbb E U^2=d^2-\mathbb E m^2\ge c^2(e^{2\delta}-1).
$$
The binary terminal support gives $\mathbb E[U^4\mid\mathcal F_{T-\delta}]=V(4d^2-3V)\ge d^2 V$. Hence the fourth moment is at least $2c^2d^2\delta$ despite the short interval.

For an upper estimate, stop the increment martingale when its quadratic variation reaches one, or at $T$ if earlier. Denote its terminal value by $M$ and its stopped variation by $B\le\min(1,2K\delta)$. Itô's fourth moment identity, Cauchy–Schwarz and Doob's $L^4$ inequality give
$$
\mathbb E M^4\le6(4/3)^2\sqrt{\mathbb E M^4\,\mathbb E B^2}.
$$
On the event of hitting the variation cutoff the unstopped increment is at most 2 in magnitude and $B=1$. Consequently
$$
2c^2d^2\delta\le\mathbb E U^4
\le 130\,\mathbb E\min(1,2K\delta)^2 .
$$
If $\mathbb E K$ were finite, division by $\delta$ and dominated convergence would give zero on the right in the limit. More quantitatively integrate against $d\delta/\delta^2$ from $\lambda$ to $T$. For fixed $K$ the right-hand integral without 130 is at most both $4K$ and $1/\lambda$. Thus
$$
\mathbb E\min(K,1/(4\lambda))\ge\frac{c^2d^2}{260}\log(T/\lambda).
$$
The conclusion concerns the **mean of each run's maximum**. It does not require a divergent rate at any fixed physical time on a typical trial. It uses interference data arbitrarily near the deadline. With the endpoint calibration alone one could choose a different speed profile.

## 5. A finite cap forces a gap

Let $\rho=d-D$. The terminal magnitude is near the optimal one in the precise sense $\mathbb E(|X|-d)^2\le2d\rho$ by §2. Set $A=\mathbb E U^2$ and $Q=\mathbb E U^4$. Then
$$
A\ge c^2(e^{2\delta}-1)-2d\rho .
$$
Take a conditionally independent copy $X'$ of $X$ given the information at $T-\delta$. For any real $x,y$,
$$
|x-y|^2\le 2[(|x|-d)^2+(|y|-d)^2]+|x-y|^4/d^2 .
$$
For equal signs use the first term. For opposite signs with distance at least $d$ use the last. For smaller opposite-sign distance, the first term alone is at least $(2d-|x-y|)^2$. Now $\mathbb E(X-X')^2=2A$ and $\mathbb E(X-X')^4=2Q+6\mathbb E[\mathbb E(U^2\mid\mathcal F_{T-\delta})^2]\le8Q$. Hence $2A\le8d\rho+8Q/d^2$.

If $K\le L$, Itô's identity gives $Q\le12L\delta A$ since the increment variance at intermediate times is no greater than $A$. Choose $\delta=d^2/(96L)<T$ for $L\ge1$. This gives $A\le8d\rho$, so
$$
\boxed{\rho\ \ge\ \frac{c^2(e^{2\delta}-1)}{10d}
\ \ge\ \frac{c^2d}{480L}.}
$$
This bound uses only the reported channel at two times and the variation constraint. With uncertain calibration those inputs need confidence bands. It is a conservative lower bound on the shortfall, not a precise apparatus prediction.

## 6. A controller with matching inverse-rate scaling

For $L>1$ follow §3 until the active rate reaches $L$ at intrinsic time $v_L$. Freeze the reported evidence, guess by its sign including all unfinished trials, and use ordinary unit-rate dephasing on **all paths** for the remaining duration $T-t(v_L)$. The latter record is ignored. This keeps the complete prescribed launch curve. It is a feasible construction, with no assertion of optimality at a particular $L$. Constant monitoring remains available if the construction performs poorly.

Let $P(v)$ be the active fraction under the physical equal-prior law. Under $P_0$ the density on paths still inside the interval is the killed Brownian kernel from the center
$$
k_v(y)=\frac1a\sum_{j=0}^\infty \cos(k_j y)e^{-k_j^2v/2},\qquad
k_j=\frac{(j+1/2)\pi}{a}.
$$
The physical subdensity is $e^{-v/2}\cosh y\,k_v(y)$. Write $b_j=1+k_j^2$ and $f_j=e^{-b_jv/2}$. Integration gives
$$
J(v)=\frac2a\sum_{j\ge0}\frac{(-1)^j f_j}{k_j},\qquad
C(v)=c+\frac2a\sum_{j\ge0}\frac{(-1)^j f_j}{k_j b_j},\qquad
P(v)=\frac{2\cosh a}{a}\sum_{j\ge0}\frac{(-1)^j k_j f_j}{b_j}.
$$
Already-stopped trials have magnitude $d$. The sign readout for the others loses
$$
d-D(v)=e^{-v/2}\int_{-a}^a(d\cosh y-|\sinh y|)k_v(y)\,dy
=\frac2a\sum_{j\ge0}\frac{f_j}{b_j}.
$$
For the last equality integrate on $[0,a]$ and use $d\cosh a=\sinh a$. The endpoint terms cancel. All series converge absolutely for $v>0$. At $v_L$, $J=C/L$, so $d-D\le dP\le d\cosh(a)/L$. The first term in each series gives the sharper limits for $k=\pi/(2a)$,
$$
L[d-D(v_L)]\longrightarrow\frac{c k}{1+k^2},
\qquad L\Pr(K>L)=L P(v_L)\longrightarrow\frac{k^2}{1+k^2}.
$$
The second equality describes the **uncapped ideal controller**. Thus its truncated mean peak grows logarithmically, the same order as the universal lower bound in §4. Together §§5–6 prove the optimal power of the uniform cap.

## 7. Numerical audit and laboratory interpretation

[Code](adaptive.py) · [Figure code](adaptive_plot.py) · [Costs and limits](adaptive-cost.csv) · [Finite probe chains](adaptive-steps.csv) · [Simulated counts](adaptive-rates.csv) · [Decision](adaptive-decision.csv)

* Two independent calculations evaluate the controller. One uses the cosine series. The second uses the absorbing-boundary method of images, summing Gaussian densities from sources at $4ja$ minus those at $(4j+2)a$ and integrating over the interval. The active fraction, contrast gap, coherence and active overlap agree within $10^{-9}$ in all 21 cases. The conditional remaining mean work is $(ad-y\tanh y)/2$ starting at $y$, integrated against the physical surviving density. At the primary cap, active monitoring stops at $t=0.415797$, with 18.41% still active. Including the final unread interval the mean integrated strength is 0.45607 against 0.43134 for the ideal controller. The constant monitor uses 0.5.
* At $T=0.5,L=1024$ the scaled gap is 0.28372 versus limiting 0.28363. The scaled tail is 0.67720 versus 0.67698. At cap **2** this design loses to constant monitoring at all three deadlines. Freezing a still ambiguous record too early wastes useful time. This failed variant is preserved. Neither the constants in the converse nor the switching design should be read as the finite-cap optimum.
* For a distinct numerical realization, send fresh two-state probes with controlled rotations computed by exponentiation as in 26O. Stop at the two grid endpoints and sum the quantum branch amplitude products for the unread coherence $C_n$ after each step. Set the physical step duration to $\log(C_n/C_{n+1})$ and disallow a proposed step if its active integrated strength divided by that duration exceeds $L$. The remaining interval pays for ordinary dephasing. This matches the curve at probe boundaries and at the deadline. A discrete record jumps, and the curve between probes is unspecified. At resolutions 16, 32, 64 and 128 the finite contrasts differ from the continuum prediction by $+0.0002683,-0.0001063,+0.0000062,-0.000000032$ respectively. The last switch still differs by about $6\times10^{-6}$ in time. This checks the limiting solution without treating a pulsed experiment as a continuous one.
* For sampling on each definite path, draw the number of survivors from the integrated image kernel. The two exit sides have likelihood ratio $e^{2a}$ on a definite positive drift input by reflection and the stopped likelihood. For active records, propose drifted Gaussian endpoints, accept according to the ratio of the killed to free Brownian kernel and score the sign. Seed 261700 gives 85,898 and 14,325 yes results in two independent ensembles of 100,000. No outcome was postselected.

**Experiment.** Use a calibrated two-path simulator with a dispersive readout. Randomize the definite path on test trials without feeding the setting to the controller. Separately apply coherent superpositions to monitor the unread amplitude and phase across the full interval. Verify path stability, the sign of the feedback, the strength calibration at the actual bandwidth, the path-independent schedule in the reference, the stopping rule, controller latency and resets. Use a fixed binary report for every launch, including an explicit convention for misses. A source side channel would let a device report the input perfectly without using the monitor. Missing or wrongly routed probes must be included in systematic calibration. The numerical peak is a bound on an information rate. Relating it to voltage, electrical power or total energy requires a hardware model.

**Single confirmatory design.** If the launch decay exponent is certified at most 0.505 at the primary deadline, independent Gaussian schedules give contrast at most $\operatorname{erf}\sqrt{0.505}=0.685097$. With separate bias bound 0.002 per rate subtract $2(\sqrt{\log(400)/(2N)}+0.002)$ from the observed difference. Reject the independent model only if this exceeds its upper limit. Simultaneous two-sided coverage is at least 99%. The simulation gives $0.71573-0.014947=0.70078$. For the ideal bounded prediction 0.717922, a sufficient size for at least 99% detection is 77,775 per input, obtained by allowing twice this radius evaluated at the design size. If independent calibration is statistical, its uncertainty must be budgeted too. A positive test could indicate feedback, a jump, calibration errors or a side channel. A null under adequate controls constrains this feedback implementation. Neither outcome independently distinguishes quantum theory.

Reproduce with the [pinned environment](README.md#reproduction)

~~~sh
export OPENBLAS_NUM_THREADS=1
python3 -B Fields/adaptive.py
python3 -B Fields/adaptive_plot.py
~~~
