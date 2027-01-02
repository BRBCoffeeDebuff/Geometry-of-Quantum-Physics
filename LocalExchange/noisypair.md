# 87U · Even the easier decision has an error floor

[Index](README.md) · [Prior work and test design](noisypair-protocol.md) · [Program](noisypair.py) · [Data](noisypair-data.csv) · [Trials](noisypair-trials.csv) · [Replay](README.md#replay)

**Even a helper who knows the two possible launches can make mistakes.** Imagine the helper tells you the shares, the two branches they could belong to and every other setting. You only have to decide which way round the two are. If the two meters differ by less than the typical noise, even this easier comparison is unreliable.

At 30/30/40, $T=4$ and independent Gaussian errors of standard deviation .001 of initial action, the simulated average error of that assisted decision was **8.16%** with a Monte Carlo standard error of .23 percentage points. The proved, deliberately conservative floor is **.0727%**. These numbers answer different questions. In 4,096 launches the largest noisy deposit chose the wrong hidden minimum 3,697 times. More precise readings need not improve an incorrect rule.

![Error in a paired assignment and conservative floors versus two simulated decoders](noisypair.png)

The exact crossing in [87T](sameall.md) motivated the test. This bound comes from whole regions of hard assignments. It does not assign a positive probability to that single crossing.

## What an instrument reports

Supply a hidden uniform simplex draw and independently calibrated gains. From a central launch read $|U_{i0}|^2$ plus independent, centered real Gaussian errors of standard deviation $\sigma$ on each normalized channel, including the center. Freeze the decoder before testing. Score against the true minimum known to a separate preparation instrument. No access to the draw, phase, timing or other records is allowed in a power-only decoder. Keep all trials and count missing decisions as errors. Shot noise, imbalance and correlated errors would require their own likelihood. This model describes an engineered analog trial.

For a swapped pair $i,j$ with equal gains the only means that change are the two exchanged powers. Given the two equiprobable alternatives, the optimal comparison is the sign of the noisy difference, with orientation determined by the known means. Its conditional error is

$$
 \Phi\left(-\frac{|q_i-q_j|}{\sqrt{2}\sigma}\right).
$$

The helper can always imitate any unaided rule. Its minimum error therefore bounds every power-only rule from below. See the [Gaussian and sorting prior](noisypair-protocol.md).

## How close can the readings be?

Let $S,S'$ be independent times on the scaled interval with density $2\sin^2\pi s$. Write $c(s)$ for the **actual** center amplitude, with all its back-reaction, and $a=.2T/\sqrt m$. With angles stripped off,

$$
 q_i=a^2\left|\mathbb E[c(S)e^{-iT d_i(1-S)}]\right|^2 .
$$

The same function $c$ applies to both leaves in a run. Treat the argument $d$ as a dummy frequency in this integral. This does not vary the full sweep. Differentiate the squared modulus using its double integral. Unitarity bounds the absolute derivative by $a^2 T\mathbb E|S-S'|$. For a second bound the imaginary part of $c(S)e^{iTdS}\overline{c(S')e^{iTdS'}}$ is at most $1.6T|S-S'|$ in magnitude, since the center equation gives $|(ce^{iTds})'|\le T(1.2+.4)$. Thus

$$
 |q_i-q_j|\le K |d_i-d_j|,\qquad
 K=\frac{.04T^3}{m}\min(.256,.105T).
$$

Here $\mathbb E(S-S')^2=2(1/12-1/(2\pi^2))$. Its square root is below .256, and 1.6 times this second moment is below .105. The initial test draft used one variance in the second bound, missing a factor of two. The sampled data failed to catch it. The corrected bound and rerun use two variances throughout.

## Average over genuinely uncertain assignments

In each case the paired event has probability $P$, the variable $Z$ conditional on it has density $k(1-z)^{k-1}$ on $[0,1]$, and $|d_i-d_j|\le bZ$.

* For $(.30,.30,.40)$ pair the first two when either wins. Otherwise give away the answer. Write their ordered shares as $t,t+z$. Either wins precisely for $0\le t<.30(1-z)$ up to ties. The two orders and uniform density give mass $4\,dt\,dz$. Thus $P=.60$, $Z=z$, $k=2$ and $b=1/.30$ by the slope of $X/(X+.30)$.
* For $m$ equal gains hide only the assignment of the two smallest shares. Order the shares increasingly. The successive increments from zero multiplied by $m,m-1,\ldots,1$ sum to one and are uniform on a simplex by a constant Jacobian. In particular $Z=(m-1)(X_{(2)}-X_{(1)})$ has the claimed law with $k=m-1$. Here $P=1$, $b=m/(m-1)$. Exchange symmetry gives equal prior weights.

The Gaussian density is bounded by its maximum. The error is thus at least $P\mathbb E[(1/2-AZ)_+]$ with $A=.283 Kb/\sigma$ since $1/(2\sqrt\pi)<.283$. Putting $h=\min(1,1/(2A))$, exact integration gives

$$
 \Pr(\mathrm{error})\ \ge\
 P\left[\tfrac12-\frac{A}{k+1}\left(1-(1-h)^{k+1}\right)\right].
$$

## Checks and decisions

Run **python3 -B LocalExchange/noisypair.py** with [the independent adaptive solver](resolveall.py), seed 8721. Rational evaluation of the conservative floor agreed with quadrature to $10^{-12}$. Batched RK4 at 32 and 64 steps per duration unit differed by less than $5.5\times10^{-9}$ in power and direct adaptive checks by less than $3.3\times10^{-10}$. These errors are separate from Gaussian readout and Monte Carlo uncertainty. The table reports both the sample mean of conditional errors and a realization of the noisy decisions. The extra-label control has zero errors and violates the information restriction.

Use the **lower** binomial tail at the conservative bound with level $.05/6$ per comparison, one fixed rule tested on independent new launches. A cutoff of −1 means even zero errors cannot reject at that sample size. The primary setting needs at least 6,581 trials to reject with zero errors. At $T=1$ with the same gains the floor is .099245, and at most 360 errors among 4,096 would reject. Use a separately certified lower bound on the actual noise standard deviation, or allocate calibration error and recompute. If noise or preparations drift, the binomial test need not apply.

A rejection challenges the joint preparation, apparatus, noise or information assumptions. Ordinary waves predict the same bounds. The extra observation worth testing next is the relative angle of the two branch waves.
