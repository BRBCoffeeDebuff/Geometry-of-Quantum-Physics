# 65L · A timestamp needs energy outside the measured store

[Index](README.md) · [Prior work and test design](timeleft-protocol.md) · [Program](timeleft.py) · [Data](timeleft-data.csv) · [Mesh](timeleft-mesh.csv) · [Beat bound](timeleft-price.csv) · [Trials](timeleft-trials.csv) · [Replay](README.md#replay)

Imagine drawing a horizontal line for every amount of energy a meter might retain. A flash can supply that amount only if its frequency is high enough. On each line, move the origin to that threshold. **Only the spread above the threshold can sharpen the time reading.** Shifting the whole line merely changes a phase that a measurement of intensity cannot see.

For example, let the source supply energy $A\omega$ at angular frequency $\omega$. If the meter keeps 99% on average, the spread of its timestamps must be at least $137.6/\bar\omega$ under the assumptions below. That is nearly 22 periods at the mean frequency. If the energy calibration is supplied by a one-photon model, $A=\hbar$ has already been assumed.

![Two spectral contributions start at distinct energy thresholds. Shifting them to their own origins gives identical distributions of reported time.](timeleft.png)

There is a specific limitation. The bound needs **no excess payment at any frequency**. An instrument that sometimes borrows energy and pays it back in the average can escape it. Also, this comparison concerns one real-valued timestamp that follows arbitrary delays. The two-level instrument in [65K](balanceprobe.md) answers a binary question about a relative phase. It has no such clock.

## Claim

Use a normalized action amplitude $\psi\in L^2(0,\infty)$ with finite mean angular frequency $\bar\omega$. Delays multiply it by $e^{i\omega s}$. A normalized positive operator valued measure gives one pair $(E,t)$ on each trial, with $E\ge0$ and $t$ real. The **time marginal** translates by $s$ on every input. The energy marginal is diagonal, with probabilities $\int|\psi(\omega)|^2 K_\omega(dE)d\omega$. The calibrated law is supported on $[0,A\omega]$ for almost every $\omega$, for fixed independently supplied $A>0$. This is stronger than nonnegative mean absorption. Timing controls can be external but may supply no uncounted energy to this store. No covariance of the joint law, prescribed filter shape or independence of the two reports is required.

With $\sigma_t$ the standard deviation of all reported times, let $a=2.33810741046\ldots$ be the magnitude of the first negative Airy zero. For finite $\sigma_t$,
$$
 \boxed{(A\bar\omega-\bar E)\,\sigma_t
     \ \ge\ 2(a/3)^{3/2} A=1.37608354334\ldots\, A.} \tag{1}
$$
Both sides are actions. The term outside the store may include outgoing radiation, energy in other stores or dissipation. It need not be heat. The constant comes from an [established half-line uncertainty calculation](timeleft-protocol.md). Here we justify subtracting the **mean measured amount** even when that amount is variable and the joint measurement has no assumed time symmetry.

## A single residual spectrum proves the result

By [64W, steps 1–2](paymentclock.md), there is a common finite measure $\nu$ with $K_\omega(dE)=k_\omega(E)\nu(dE)$ off a common null set. For any $h>0$ the first Fourier coefficient at that shift satisfies
$$
 |\mathbb E e^{iht}|
 \le \int d\omega\,d\nu(E)\,
 |\psi(\omega)\psi(\omega+h)|\sqrt{k_\omega(E)k_{\omega+h}(E)} .
$$
This is positivity applied separately to energy bins and then refined. Only the time marginal was used to identify a shift. In particular, we have not assumed that the conditional time distribution given $E$ follows a delay.

Put $x=\omega-E/A$ and form
$$
 f(x)=\left(\int |\psi(x+E/A)|^2 k_{x+E/A}(E)\,d\nu(E)\right)^{1/2}
$$
with zero extension at negative incident frequencies. Nonnegative integration and translation in $\omega$ give $\|f\|_2=1$. The support condition makes $f$ zero at negative $x$ almost everywhere. Its mean with weight $f^2$ is $m=\bar\omega-\bar E/A$. This auxiliary distribution is built from calibrations. There is no claim that measuring a color on a coherent pulse leaves its time distribution intact.

Cauchy–Schwarz over $E$ at each $x$ gives
$$
 |\mathbb E e^{iht}|\le\int f(x)f(x+h)\,dx,\qquad
 \left\|\frac{f(\cdot+h)-f}{h}\right\|_2^2
 \le \frac{2(1-|\mathbb E e^{iht}|)}{h^2}\longrightarrow \sigma_t^2.
$$
By Plancherel and Fatou the weak derivative has squared norm at most $\sigma_t^2$. The zero extension thus has a continuous representative with $f(0)=0$. A jump at threshold would have infinite derivative cost.

For each $c>0$ the lowest Dirichlet eigenvalue of $-d^2/dx^2+c x$ on the half-line is $a c^{2/3}$ by rescaling the decaying Airy solution. Hence
$$
 \sigma_t^2\ge\|f'\|_2^2\ge a c^{2/3}-c m .
$$
A normalized ordinary density on the positive half-line has $m>0$. Maximizing at $c=(2a/(3m))^3$ gives (1). The only geometry required is a translation of each spectrum followed by the length of a vector of amplitudes.

### Sharpness with two possible deposits and overlapping spectra

In units $A=1$ let $g(x)$ be the normalized positive ground state proportional to $\operatorname{Ai}(x-a)$ for $x>0$, zero otherwise. For $E_1=1,E_2=2.5$ and weights $p_1=.35,p_2=.65$, choose
$$
 \psi(\omega)=\sqrt{\sum_j p_j g(\omega-E_j)^2},\qquad
 K_\omega(j)=p_j g(\omega-E_j)^2/\psi(\omega)^2 .
$$
Where the denominator vanishes assign a zero receipt. Use the positive square-root filters and Fourier readout of [64W, Eq. (2)](paymentclock.md). Each output amplitude is $\sqrt{p_j}e^{-iE_j t}\widehat g(t)$, so its time density after normalization is the same. Scaling the ground state at its variational minimum gives $\|g'\|^2=a/3$ and $m=2a/3$. This attains (1). A common delay just moves both peaks. This ideal positive measurement need not have a causal realization as a finite passive optical network. It is an existence proof at the stated level.

### Two failures of weaker hypotheses

* A flat time pointer $t=0$ has zero spread, even on delayed inputs. It violates translation covariance.
* Even if the mean retained energy equals $A\omega$ **at every frequency**, the inequality can fail. Set $A=1$ and let $K_\omega$ round randomly to the two nearest bracketing integers, with linear weights giving mean $\omega$. On any smooth normalized wave supported strictly inside $(1,2)$ both square-root filters have finite derivative cost and give a translating clock of finite spread. The mean difference is exactly zero. The upper receipt exceeds the supply in some runs. A reservoir, an inaccurate label or a different contact must be present.

## A bounded test that does not estimate a variance

Very late reports make a direct variance estimate unreliable. At beat $h$ and price $\lambda>0$, the same argument bounds
$$
 |\mathbb E e^{iht}|-\lambda m/h
 \le \sup_{\|u\|=1}\Big(\sum_{n\ge0}u_n u_{n+1}-\lambda\sum_{n\ge0} n u_n^2\Big)
$$
over nonnegative real sequences. To see this, write $x=r+nh$ for $0\le r<h$, drop the nonpositive cost of $r$ and apply the sequence bound at each $r$. This is the familiar [mean-number phase problem](timeleft-protocol.md). It gives a supremum for variable spectra by taking a narrow packet at the bottom of each interval with amplitudes $u_n$ and zero receipt.

Set $h=1,\lambda=1/2$. Cut before site 8 and bound the cross term $u_7 u_8$ by half each square. The tail has upper bound $1+.5-8/2=-2.5$ per unit norm. In the eight by eight prefix use diagonal $-n/2$, last diagonal raised by .5 and adjacent entries .5. Positivity of .373098 times the identity minus this matrix follows by exact rational elimination in the [program](timeleft.py). The prefix without the raised end exceeds .373097 by the same check. [Other truncations](timeleft-price.csv) test the tail estimate.

**A shorter and tighter check for the selected source.** Use equal in-phase bands $[1,1.1]$ and $[2,2.1]$ with uniform action density in each. The mean is 1.55. At each matched low frequency $w$ let $v(w)$ be the probability of $E\le w$ on the high input $w+1$. The entire low law lies there, so the affinity is at most $\sqrt v$. The high input leaves at least one energy unit outside the store with probability $v$. Averaging over the low band, the beat is at most $\langle\sqrt v\rangle/2$ and $m\ge\langle v\rangle/2$. Therefore
$$
 \mathbb E Z\le\langle \sqrt v/2-v/4\rangle\le .25,
 \qquad Z=\cos t+(\min(E,2.1)-1.55)/2 . \tag{2}
$$
This sharpens the spectral bound for this source. Partition each band into $k$ matched intervals. For each pair pay the **lower edge of the low interval** and apply the canonical time readout within the pair. It gives .5 for the cosine and score $.25-.025/k$, approaching the limit. The clock is allowed long tails. The two-band experiment checks (2) under the same assumptions, not a direct measurement of the sharp constant in (1).

## Reproduction and rejection

Run **python3 -B timeleft.py** in this directory, seed 65012. A direct Fourier sum for the two shifted profiles gives product 1.380153 at 32 bins per unit and 1.376211 at 1,024. The [independent finite-difference eigensolve](timeleft-mesh.csv) gives 1.37608347 at the fine step. Extending the incident cutoff from 11 to 21 changes the fine Fourier product by less than $10^{-7}$. A delay of 1.7 is recovered within $10^{-8}$. The programmed fixed-time pointer fails that shift. A powered device retaining the whole **average** energy on every launch gives essentially zero product with finite timing variance.

Use 50,000 independent triggers. Independently calibrate the input spectrum and delay response, the action-to-energy scale, meter gain, heat, external power, time origin, recovery and dark counts. Include late reports using their beat phase. Score a missing or invalid reading at the minimum $-1.775$, record all such cases and bound their effect, drift and other aggregate bias by .01. Reject the specified model for mean $Z>.305$. Its range has length 3.05. The false rejection bound is $\exp[-2(50000)(.045/3.05)^2]<3.6\times10^{-10}$ plus calibration risk. The alternative pays 1.55 on both bands with ideal time readout, giving .5. The missed rejection bound is below $e^{-367}$. Even using the source-independent .373098 ceiling with the same .055 margin resolves this control.

At 320 spectral cells per band the [simulated scores](timeleft-trials.csv) are .24404 for 20 bins and .50260 for the powered control. The Fourier sum checks the expected statistic to $10^{-10}$ at three mesh sizes. Independent continuous draws use the folded density $(1+\cos t)/(2\pi)$ for matched rectangles. The primary rejection uses (2) once. The other meshes, choices of $k$ and broader bound are checks.

These are ordinary quantum probabilities. The wave amplitudes also give normalized intensity profiles. Conservation in the mean, a freely powered amplifier or a second clock can violate a premise of the comparison. We have no inference of a universal action from it. The question that the attaining construction leaves open is whether the frequency thresholds themselves are physically realizable with causal contacts.
