# 89X · What one omitted frequency can hide

[Index](README.md) · [Prior work and test design](oneomitted-protocol.md) · [Program](oneomitted.py) · [Data](oneomitted-data.csv) · [Counterexamples](oneomitted-examples.csv) · [Spectral controls](oneomitted-checks.csv) · [Optimization](oneomitted-trials.csv) · [Precision](oneomitted-budget.csv) · [Replay](README.md#replay)

[The exact classification](randompair.md) says that if every smaller sample agrees perfectly with the two-frequency clock model, only the probability of an even total remains to be checked. Experiments never establish exact equality. How reliable is the same procedure with small errors?

**A large difference can hide behind a very small one.** For 256 photons there are two preparations with perfectly fair parity and trace distance 0.02491 after any one photon is left out. With all the photons their distance is 0.47509. Trace distance is the largest change in the probability of an event. In this example, measuring the full frequency total achieves it.

![An alternating change to the frequency total is nearly erased by losing a single label. The full states get farther apart as the smaller samples get closer.](oneomitted.png)

There is a useful instrument lesson. If the detector already records the full count to calculate parity, **save the count**. Here is how much additional confidence it can buy and what else must still be measured.

## The two-frequency comparison

After a common time average on $N\ge3$ labeled photons, count the number $S$ in the higher line. Write $p_s=\Pr(S=s)$ and $u_s=2^{-N}\binom Ns$. The shared-clock reference $\Omega_N$ is the mixture of normalized uniform strings $|B_{N,s}\rangle$ of weight $s$ with law $u$. Let $V$ denote total variation and $\mathcal D$ trace distance. Three observables are

* $b=|\Pr(S\text{ even})-1/2|$,
* $\delta=V(Mp,v)$ for $v_i=2^{1-N}\binom{N-1}{i}$, where $M$ drops one label uniformly,
* $\beta$, the mean probability of failing the projection onto the fully symmetric subspace on the $N-1$ retained photons after that random omission.

In particular $(Mp)_i=(N-i)p_i/N+(i+1)p_{i+1}/N$. This identity holds for arbitrarily correlated input, because the omitted label is chosen uniformly. Fix that choice independently of all readings. If each smaller reduction has trace distance at most $\eta$ from the reference then $\delta,\beta\le\eta$. Neither measuring a total nor knowing the permutation symmetry of a density matrix guarantees support inside the symmetric subspace.

For the time-averaged input $\rho$, we obtain

$$
\boxed{\quad
\mathcal D(\rho,\Omega_N)\le
\sqrt{\frac{N-1}{N-2}\beta}+
\min\{V(p,u),\ b+K_N\delta\}.\quad}
$$

Use whichever count statistic is available. Cap at one. The multiplier $K_N$ below is sharp for the histogram part even at fair parity and $\beta=0$. The leakage term costs a square root in general. These are bounds on the full averaged state and therefore on every clock-invariant test.

## A counterexample with the correct parity

Take even $N=2m$ and prepare uniform coherent states within each total, with probabilities

$$
p_s=u_s\{1+(-1)^s\operatorname{sign}(s-m)\} .
$$

Reflection $s\mapsto N-s$ preserves parity and reverses the perturbation. The new law therefore sums to one and parity remains fair. Both inputs stay inside the fully symmetric subspace. Tracing one photon sends a pure uniform string of weight $s$ to a mixture of uniform strings at weights $s$ and $s-1$ with probabilities $(N-s)/N,s/N$. Thus the smaller trace distance equals the variation of the smaller count law. Neighboring signs cancel everywhere except the two edges touching $m$. Direct substitution gives

$$
V(p,u)=(1-u_m)/2,\qquad \delta=u_m/2.
$$

Since $u_m\sim\sqrt{2/(\pi N)}$, every proper reduction approaches its reference by contractivity of partial trace. The full distance tends to one half. This disproves any stability estimate independent of $N$ that tends to zero with all smaller errors, even with an exact parity check.

## Exact price of forgetting one count

Let $S$ now have the reference distribution $u$. Define

$$
g_s=(-1)^s(p_s/u_s-1),\qquad
H_i(s)=\frac{(-1)^i}{v_i}\left(\mathbf1_{\{s>i\}}-\Pr_u(S>i)\right)
$$

for $0\le i<N$. The finite formula is

$$
K_N=\max_{0\le i<j<N}\mathbb E_u|H_i(S)-H_j(S)|.
$$

To prove it put $w_i=(-1)^i v_i(g_{i+1}-g_i)$. The identities
$u_i(N-i)/N=u_{i+1}(i+1)/N=v_i/2$ give
$(Mp)_i-v_i=-w_i/2$. Thus $\sum_i w_i=0$ and $\delta=\sum_i|w_i|/4$. Also $b=|\mathbb E_u g|/2$ and $V(p,u)=\mathbb E_u |g|/2$. Telescoping the increments and removing their mean gives

$$
g_s-\mathbb E_u g=\sum_{i=0}^{N-1}w_i H_i(s).
$$

Pair the positive mass of $w$ with its negative mass. This writes $w$ as nonnegative multiples of differences of coordinate vectors, with total multiplier $\sum |w_i|/2$. Apply the triangle inequality and the stated bound follows. This is a discrete two-edge version of a weighted absolute-deviation estimate. The [prior screen](oneomitted-protocol.md) includes the continuous one-cut result of Steinerberger.

For sharpness take $g$ proportional to $H_i-H_j$ at a maximizing pair. Its mean is zero. Its signed increments $w$ sum to zero, so the induced law has unit mass by the same dropout identity. A small enough nonzero multiplier preserves positivity. The ratio $V(p,u)/\delta$ is exactly $K_N$. Uniform coherent vectors in each sector realize the law. The counterexample above need not maximize this ratio at fixed finite size.

The growth is at most of order $\sqrt N$. Indeed with $F_i=\Pr_u(S\le i)$, $K_N\le4\max_i F_i(1-F_i)/v_i$. By reflection take $i\le(N-1)/2$. Then $u_i/v_i\le1$ and
$u_{i-h}/u_i\le\exp(-h^2/(N+1))$ for $0\le h\le i$, by multiplying the binomial ratios $(i-j)/(N-i+j+1)$ and using $1-x\le e^{-x}$. Summing gives $F_i/v_i\le1+\sqrt{\pi(N+1)}/2$. The even-size construction attains the order of growth.

## Certifying the symmetric subspace

For a weight $0<s<N$, identify the Hilbert space with complex functions of binary strings of weight $s$ with uniform measure. The fully symmetric direction is the constant function. The projector onto symmetry of every site except $j$ retains just functions of the omitted bit. This two-dimensional space is spanned by the constant and the centered bit normalized to unit norm, $v^{(j)}$.

The centered bits have pairwise inner product $-1/(N-1)$. They sum to zero and are related by permutations. Their Gram matrix has eigenvalue $N/(N-1)$ on the zero-sum coefficient space and zero on constants. The average of the $N$ subset projectors therefore has eigenvalue one on the fully symmetric direction, $1/(N-1)$ on the centered-bit span and zero on the remaining space. The endpoint weights are already symmetric.

Consequently the whole-block probability outside the symmetric subspace is at most $(N-1)\beta/(N-2)$. Apply the [blockwise trace bound of 89W](randompair.md) with one target vector per weight to prove the boxed result. A small coherent rotation from each interior constant toward one centered bit gives quadratic failure but linear trace error, with exactly the reference total histogram. The code also constructs a state supported on those centered bits at interior totals. At $N=8$ it has a perfect histogram and trace distance 0.9921875. This is why one needs the symmetry measurement even if every total is kept.

## Readout and reproduction

Run **python3 -B LocalExchange/oneomitted.py** in the [pinned environment](README.md#replay), seed 89024. A separate linear program uses signed perturbations of the original histogram subject to zero sums in both parity sectors and a variation constraint after the random erasure. Enumerating the output event sets removes the absolute values in the maximized distance. It agrees with the two-edge formula through $N=8$ within $10^{-7}$. Independently constructed matrices average over all omission choices inside each weight sector. Their spectra and trace inequalities passed at $10^{-9}$. Representative coefficients are 7.0796 at $N=40$ and 19.1224 at $N=256$. Ties in the maximizing edge indices are unimportant.

For the registered design, $N=40$ and three independent groups of $n=100000$ identically prepared blocks supply the full totals, erased totals, and symmetry flags. The full totals also supply parity. The erased histogram could be computed by random omission from the full data in a redesigned experiment. The third group requires a coherent symmetry test, with the other 39 photons preserved. Measure its response independently on known symmetric and orthogonal states. Budget all lost triggers, wrong line assignments, imperfect heralds and calibration errors within 0.0002 per observable. A nominal erasure is an intentional uniform choice. An accidental loss need not be uniform.

For a histogram of $k$ cells, add $\sqrt{(k\log2+\log(1/\alpha))/(2n)}+0.0002$ to the empirical variation by a union bound over events. For parity use $\sqrt{\log(2/\alpha)/(2n)}+0.0002$. For zero observed symmetry failures take $1-\alpha^{1/n}+0.0002$. With $\alpha=0.0025$ each, all four claims hold simultaneously at confidence at least 99%. At ideal frequencies rounded to whole counts and zero observed flags the erased-total and parity bound is **0.11594** rounded up. Retaining the full total gives **0.02969**. Only the latter excludes distance 0.10. These are illustrative ceilings under demanding calibration assumptions, without experimental observations.

The simplest conventional prediction is binomial sampling in the two-frequency basis. The inverse argument identifies the otherwise hidden error that can alternate between neighboring totals. Our proof uses the fact that for a binary string, knowing its total fixes its entire histogram. That premise fails already for three frequencies. No result selects an individual event or fixes the action deposited.
