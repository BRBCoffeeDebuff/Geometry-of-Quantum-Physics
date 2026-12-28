# 26O · A continuous record under a conditional coherence bound

[Reader account](watch.md) · [Literature and predeclared tests](watch-protocol.md) · [Simulation](watch.py)

## 1. Model and result

One excitation occupies a pair of paths with basis $A,B$. Only diagonal quantum nondemolition (QND) probes are allowed. They leave either basis input on its original path. The whole apparatus, including its adaptive actions, starts without side information about the input. Given an earlier record, the future probe interval is a common diagonal instrument on the two paths. This requires fresh probes or a valid conditional description on the path alone. It can fail with retained quantum memory. Classical settings in the monitor's record are allowed.

Let $p\in(0,1)$ be the initial $A$ population. Under the usual quantum probability rule, the record law is $pP_A+(1-p)P_B$, where $P_i$ is its law on definite input $i$. Let $p_t$ denote the resulting posterior. No actual pre-existing path variable is required to compute this mixture. Suppose $p_t$ has continuous trajectories. Do **not** assume Gaussian or independent signal increments.

**Conditional calibration.** For each history at time $s$, ignoring the next record through time $t$ multiplies the coherence of an arbitrary fresh input by a complex number $\lambda_{s,t}$ satisfying
$$
|\lambda_{s,t}|\ \ge\ \exp[-(G(t)-G(s))].
$$
Here $G$ is a known deterministic nondecreasing continuous function with $G(0)=0$ and finite on each bounded interval. For a rate $\Gamma$ in inverse seconds, $G(t)=\Gamma t$ is dimensionless. The condition concerns amplitude, and must apply to the future records used by the decision test. A single launch-to-end visibility does not establish it. In fact the proof needs only the corresponding lower bound on the conditional affinity below.

**Claim.** All posterior paths can be represented, in distribution or on an enlarged space, as the following stopped or slowed process
$$
p_t=\frac{1+\tanh X_{u(t)}}{2},\qquad dX_v=dB_v+\tanh X_v\,dv,\qquad
X_0=x=\tfrac12\log\frac p{1-p},\qquad 0\le du\le 2\,dG.
$$
Here $B$ is a standard Brownian motion in the new time. The new time can depend on the record. In particular,

1. The full distribution of the first time to reach either confidence boundary is delayed relative to running this process at the maximum clock $2G(t)$.
2. No endpoint 0 or 1 is reached in finite laboratory time. If $u(t)\to\infty$ almost surely, eventual selection of $A$ has probability $p$. A monitor with no information may never decide.
3. For any yes event based on the record by a fixed time $t$, including stopping, randomization or reporting a miss, set $q_i=P_i(\mathrm{yes})$. With $\Phi$ the standard normal cumulative distribution,
$$
q_A\le\Phi(\Phi^{-1}(q_B)+2\sqrt{2G(t)}),\qquad
|q_A-q_B|\le\operatorname{erf}\sqrt{G(t)}.
$$
The bounds are sharp in the ideal continuous model. A later direct measurement of the system is not part of the record. An extra signal cannot be appended without recalibrating the bound.

## 2. From loss of interference to the rate of evidence

At a given history write $l_i(y)$ for the conditional densities of the next record segment on path $i$, relative to any common dominating measure. For discrete outcomes replace the integral by a sum. Diagonal Kraus amplitudes $k_{i\alpha}(y)$ give $l_i=\sum_\alpha |k_{i\alpha}|^2$, with $\alpha$ accounting for unobserved alternatives. Cauchy–Schwarz gives
$$
|\lambda_{s,t}|=
\left|\int\sum_\alpha k_{A\alpha}\overline{k_{B\alpha}}\,dy\right|
\le\int\sqrt{l_A l_B}\,dy .
$$
Equivalently, complete positivity bounds the two-by-two multiplier on each outcome by its diagonal. This holds for an entire interval, including adaptive settings. The next posterior is $p_t=p_sl_A/[p_sl_A+(1-p_s)l_B]$ where the denominator is nonzero. With $b(p)=\sqrt{p(1-p)}$,
$$
\mathbb E[p_t\mid\mathcal F_s]=p_s,\qquad
\mathbb E[b(p_t)\mid\mathcal F_s]=b(p_s)\int\sqrt{l_A l_B}\,dy .
$$
Thus $p_t$ is a bounded martingale and $e^{G(t)}b(p_t)$ is a submartingale. The first identity already contains a probability measure. These identities are also valid for a classical binary inference problem satisfying the affinity bound.

Localize to $\epsilon\le p_t\le1-\epsilon$ on a finite time interval. Since $b''=-1/(4b^3)$, Itô's rule gives the predictable finite variation part of the latter process as
$$
e^G\left(b\,dG-\frac{d[p]}{8b^3}\right).
$$
It must be increasing by uniqueness of the submartingale decomposition. Here $[p]$ is quadratic variation. As measures, $d[p]\le8b^4dG$. This rules out even singular excess variation if $G$ is absolutely continuous. Smoothness of the conditional signal model was unnecessary.

Put $x(p)=\operatorname{atanh}(2p-1)$ and $du=d[p]/(4b^4)$. Then $dx=dp/(2b^2)+(2p-1)du$. The local martingale has quadratic variation $u$. Apply the Dambis–Dubins–Schwarz time change, continuing with independent Brownian noise beyond any terminal clock value. Flat clock segments cause no motion. The drift $\tanh x$ is bounded and Lipschitz, so the solution exists for every finite clock value. Letting the localization intervals increase to the interior shows no endpoint can be reached while $G$ is finite. One can equivalently bound the supremum of the stopped log odds over each fixed horizon by $|x|+2G$ plus the absolute Brownian maximum over $[0,2G]$, uniformly in the localization.

The **geometric content** is the distinction between the angle $\theta=\arcsin\sqrt{p}$ of a normalized real amplitude pair and $x=\log\tan\theta$, half its log odds. The latter stretches both poles to infinity. It measures evidence. It is neither physical propagation time nor an additional spacetime axis. A driftless Brownian motion in $\theta$ stopped at the endpoints instead gives upper probability $2\theta_0/\pi$, by optional stopping. This is Brownian motion along a fixed meridian, distinct from isotropic motion on a whole sphere. The efficient law in ordinary time with constant $\Gamma$ requires
$$
d\theta=\sqrt{2\Gamma}\,b\,dW-\Gamma b\cos(2\theta)\,dt.
$$
A flat random walk in the angle has neither that slowing nor that drift. A driftless motion in $p$ gives the right eventual probabilities if absorbed, but constant interior variance all the way to a pole violates the finite rate bound.

## 3. The comparison at a deadline

In the fast clock, a fixed binary variable $H=\pm1$ with positive probability $p$ for $+1$ and observations $Y_v=Hv+B'_v$ generates exactly the law of $X_v=x+Y_v$. Indeed the log likelihood ratio is $2Y_v$ and the posterior mean of $H$ is $\tanh X_v$. Subtracting its integrated conditional mean from $Y$ gives a continuous martingale of quadratic variation $v$, hence a Brownian innovation. This is also the Brownian change of measure with density $e^{-v/2}\cosh(x+B_v)/\cosh x$.

Write $P^*_v=(1+\tanh X_v)/2$. It is a bounded martingale in the time-changed filtration. The original clock value $u(t)$ is a bounded stopping time there, using the right-continuous inverse clock in the time-change theorem. For any convex call function $(z-K)_+$, optional sampling gives
$$
\mathbb E(p_t-K)_+\le\mathbb E(P^*_{2G(t)}-K)_+ .
$$
Another proof avoids stopping-time conventions. Solve the backward equation with terminal convex payoff for the fast diffusion $dP^*=2P^*(1-P^*)dB$. Its value as a function of the prior is convex, since each payoff times its observation density is the perspective of the convex payoff applied to the two prior-weighted likelihoods. For a smooth convex approximation the backward Itô drift along a slower posterior is nonpositive by the variation bound. Localize, pass to the limit by bounded convergence, and approximate the kink.

For a record decision $0\le f\le1$ the expectation of $f(p_t-K)$, meaning the product $f\cdot(p_t-K)$, is $p(1-K)q_A-K(1-p)q_B$. It is bounded by the call value. The fast experiment attains this value by thresholding its posterior. As $K$ varies in $[0,1]$ these are all supporting lines with nonnegative slope for the best yes rates. At $v=2G(t)$ the two observation laws are normal with means $\pm v$ and variance $v$. Eliminating the threshold gives the normal comparison in §1. The largest vertical separation is at observation zero, $2\Phi(\sqrt v)-1$. Complement the output for the opposite sign. Continuity covers $v=0$ and extreme false-positive probabilities. The comparison uses the **full unconditional** probabilities on the definite inputs.

## 4. Confidence is a first passage, certainty is a limit

Let $0<\epsilon<\min(p,1-p)$ and $a=\tfrac12\log((1-\epsilon)/\epsilon)$. Let $\sigma$ be the fast first exit from $(-a,a)$ and $\tau$ the corresponding physical first exit. Any earlier crossing on the slower clock necessitates one on the fast clock, path by path. Thus
$$
\Pr(\tau\le t)\le\Pr(\sigma\le 2G(t)).
$$
This compares all deadlines and allows nonterminating records. The same argument holds separately for each side of the first exit. For constant $\Gamma>0$ the fastest mean is
$$
\frac{a\tanh a-x\tanh x}{2\Gamma}.
$$
Indeed the generator $\mathcal L=\tfrac12\partial_x^2+\tanh x\,\partial_x$ sends $x\tanh x$ to 1. Stopping first at a bounded time shows the exit mean is finite and gives the formula, equivalent to [Wiseman and Ralph Eq. 16](watch-protocol.md#literature-before-calculation). If exit occurs almost surely, the upper-exit probability is $(p-\epsilon)/(1-2\epsilon)$ by the martingale identity. If information continues indefinitely, $Y_v/v\to H$ almost surely in the representation above, and optional conditioning gives final disagreement probability $\epsilon$ with the first side selected. This is the probability of a different **final sign**, not the probability of crossing the threshold again.

For reproducibility set $k_n=n\pi/(2a)$ and $u=2\Gamma t$. The Brownian heat kernel with absorbing walls on $(-a,a)$ is
$$
\frac1a\sum_{n\ge1}\sin[k_n(x+a)]\sin[k_n(y+a)]e^{-k_n^2u/2}.
$$
Multiply by $e^{-u/2}\cosh y/\cosh x$ to obtain the killed fast diffusion. Integrate against the future probabilities of exiting either side. For example, the upper probability times $\cosh y$ is $\sinh(y+a)/(2\sinh a)$. For $u>0$ define
$$
d_n=\frac{\cosh a}{a\cosh x}\frac{k_n\sin[k_n(x+a)]}{1+k_n^2}
e^{-(1+k_n^2)u/2},\qquad w=\frac{p-\epsilon}{1-2\epsilon}.
$$
The probabilities of lower exit by $u$, upper exit by $u$ and no decision by $u$ are respectively
$$
1-w-\sum_n d_n,\qquad w-\sum_n(-1)^{n+1}d_n,\qquad 2\sum_{n\ {\rm odd}}d_n .
$$
For unequal endpoints replace the sine interval by the actual interval and use the corresponding left and right hyperbolic cosines in the two sums. The [code](watch.py) verifies the mean by an independent integral of survival.

## 5. Realization and failed alternatives

A path controls a real rotation of a fresh probe by $\pi/4-\phi$ on $A$ and $\pi/4+\phi$ on $B$. Read the rotated probe in its real basis. With $\sin(2\phi)=\tanh h$, a sign $r=\pm1$ has path likelihoods
$$
l_A(r)=\frac{e^{rh}}{2\cosh h},\qquad l_B(r)=\frac{e^{-rh}}{2\cosh h}.
$$
Its Kraus amplitudes are the positive square roots. The posterior coordinate increments by $rh$. The summed off-diagonal multiplier is $\operatorname{sech}h$. Choose a step of duration $\Delta t=\log(\cosh h)/\Gamma$. On a definite path the increments are independent with mean $\pm h\tanh h$, variance $h^2\operatorname{sech}^2 h$ and size tending to zero. Their rates tend to $\pm2\Gamma$ and $2\Gamma$. The triangular-array Brownian limit gives the fast process by mixing the two signs. Equivalently a Gaussian probe with path means $\pm v$ and variance $v=2\Gamma\Delta t$ has affinity $e^{-v/2}$ and composes exactly at every subdivision. Measurement along the imaginary quadrature of the same two-state probes gives equal outcome probabilities for both paths with compensable relative phases. Ignoring either readout gives the same density matrix. Reversing all the joint unitaries before any record leaks out restores the full state. A calculation with an unread monitor traces out the probes.

**Where the probability rule enters.** The rotations alone produce a sum over orthogonal record strings. The chance of a string with signed sum $m$ in $n$ probes is assigned as its squared norm,
$$
\frac{p\,e^{hm}+(1-p)e^{-hm}}{(2\cosh h)^n}.
$$
A fair reference law instead assigns $2^{-n}$. The ratio is the path reweighting needed for the physical process. In continuous time this is precisely the hyperbolic-cosine change of measure in §3. A fair raw signal with the same log-odds update gives a recurrent random walk. For each finite symmetric band it reaches a boundary, but its posterior candidate does not converge to a final sign. At late fixed times its mass tends in distribution to equal weights at the poles. This differs from using a fair Brownian **innovation** together with the physical drift $\tanh X$. No rotation or angular distance selected the path measure. The classical fixed-sign inference model reproduces every record statistic for these unchanged paths. It does not by itself assign an interference amplitude to a later recombination.

**Drop continuity.** A single rotation with $\cos(2\phi)=e^{-G}$ gives an optimal sign contrast $\sqrt{1-e^{-2G}}$. Its posterior jumps and can violate the continuous bound. Alternatively perform a perfect path measurement at the first tick of an independent rate-$\Gamma$ Poisson process. This has exact finite selection almost surely and the same unconditioned coherence law. On the no-tick branch coherence is intact. With ticks the path mixture has no coherence. The unconditional contrast by time $t$ is $1-e^{-\Gamma t}$, counting every no-tick trial. Drop informativeness instead and the phase-only reading has zero contrast. With $\Gamma=0$ the continuous record cannot reveal anything. These are quantum instruments, all within ordinary measurement theory.

## 6. Checks and an actual output statistic

[Implementation](watch.py) · [Branch trees](watch-tree.csv) · [Grid refinement](watch-chain.csv) · [Mean integration](watch-quadrature.csv) · [Sample counts](watch-sample.csv) · [Alternatives](watch-control.csv) · [Plot source](watch_plot.py)

The code exponentiates the controlled rotation, propagates the two-component amplitudes on all strings to depths 5 and 12, then compares reduced coherences, likelihoods and posteriors. Maximum discrepancy below $2\times10^{-15}$. The fair reference control gives mean 0.6481 instead of 0.75 after five steps with $h=0.5$. A second method propagates the two basis populations through an absorbing lattice using only the measured probe matrices. Linear backward equations give the mean time and upper exit probabilities. The independent continuum calculation uses the killed kernel. Grid and statistical uncertainty are separate.

* At 128 steps per half-width the aligned primary and first holdout have maximum probability errors $2.87\times10^{-6}$ and $1.14\times10^{-4}$, respectively, and mean errors below $6.1\times10^{-5}$. Survival integration agrees with the analytic mean to $10^{-10}$. Doubling the spectral truncation from 100 to 200 terms passes the $10^{-10}$ check at the three deadlines.
* The held-out 70/30 case overshoots the intended thresholds 0.05 and 0.95, reaching 0.049818 and 0.950903. Its nominal probability discrepancy is 0.004286 and mean discrepancy 0.004406. This prompted an **additional** diagnostic, keeping the original results. Using the actual lattice boundaries and last completed step in the continuum formula reduces those differences to 0.000031 and 0.000013. This comparison does not repair a threshold error in a physical apparatus.
* The separate 80,000-launch simulation uses seed 261500, 32 steps per half-width and binomial draws of transitions in each occupied bin. Counts in lower, upper and unresolved classes were 7,700, 57,139 and 15,161. Their standard errors as fractions are 0.00104, 0.00160 and 0.00139. The illustrative individual records in the plot use seed 261501 with 24 steps per half-width. Grid nodes are never counted as independent experiments.

**Rejection design.** On randomized definite $A,B$ inputs with the same detector and calibrated upper budget $G=0.5$, predeclare a binary output on the monitor stream by the deadline. Score every launch, including a no-signal code and any ambiguous records using the same fixed rule. Estimate $q_A-q_B$ on independent ensembles of size $N$. With an externally certified bias budget 0.002 per mean, simultaneous 99% intervals have radius $t_N=\sqrt{\log(400)/(2N)}+0.002$ by Hoeffding and a union bound. Reject if the measured difference minus $2t_N$ exceeds $0.68268949\ldots$. An excess of 0.05 is detected with at least 99% probability for $N=27{,}173$ per input since $4t_N<0.05$. This is a conditional power calculation. A single strong probe would give an excess of 0.11237.

Phase calibration requires separate coherent test inputs and visibility quadratures with matched paths and resets. Bound probe strength for **each allowed setting and history**, clock duration and any direct leakage of the input to the reader. Independent statistical calibration consumes additional error probability. A finite bandwidth binary detector or unobserved intermittent pulses can invalidate continuity or the conditional guarantee. Check misses, path switches, background rates, detector recovery, side channels and drift. A single drop in ensemble interference cannot certify the calibration. The claimed sensitivity applies only if these checks support the budgets. Violation rules out the conjunction of these assumptions, not ordinary quantum mechanics.

Reproduce with [pinned versions](README.md#reproduction) in the repository root

~~~sh
export OPENBLAS_NUM_THREADS=1
python3 -B Fields/watch.py
python3 -B Fields/watch_plot.py
~~~
