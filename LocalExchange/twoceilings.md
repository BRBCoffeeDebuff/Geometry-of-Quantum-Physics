# 83S · Two ceilings for the same quiet port

[Index](README.md) · [Prior work and test design](twoceilings-protocol.md) · [Program](twoceilings.py) · [Data](twoceilings-data.csv) · [Models](twoceilings-models.csv) · [Programs](twoceilings-lp.csv) · [Crossings](twoceilings-roots.csv) · [Scale](twoceilings-trials.csv) · [Replay](README.md#replay)

**A source can be forced to be entangled even while a single apparatus could have made both records.** Those are two separate questions. The [previous comparison](pairlabel.md) can sometimes answer both at once. Here is a way to tell which question the data are strong enough to settle.

Imagine sorting the returning beams into two piles, labelled by the yes-or-no answer the original signal counter would have given. The counter is used only on the other trials, so this sorting is a hypothesis. In each pile suppose one exit at the final splitter is perfectly empty. We can reason backwards as if all the light came through the other port.

* If the original source was separable, a mixture of ordinary coherent waves can account for each pile. The possible frequencies of silence fall under a smooth curve.
* If all we ask is whether both jobs could have been done together, the beams in each pile may themselves be entangled. A beam with an exact number of photons is allowed at the occupied port in the reversed picture. The boundary is a line connecting a series of points, one per photon number.

![A smooth coherent bound and an upper polygon made of number states nearly coincide. Subtracting the prediction reveals a range where only one is exceeded.](twoceilings.png)

The distinction matters near the edge. In the worked example, vary the sensitivity of the signal counter used to **generate** the data. The competing explanations are never told how this counter works. We can reproduce the entire observed distribution, or rule out its reproduction, as follows.

| Sensitivity | Example double silence | Separable ceiling | Joint ceiling | Explanations still possible |
|---:|---:|---:|---:|---|
| 5% | 0.863979 | 0.867722 | 0.872506 | Both |
| 14% | 0.863979 | 0.861425 | 0.866409 | A joint apparatus with an entangled source |
| 18% | 0.863979 | 0.858734 | 0.863852 | Neither |
| 90% | 0.863979 | 0.819422 | 0.823391 | Neither |

At 18% the earlier square-root ceiling is 0.864058, so it misses the exclusion. At 5% the explicit separable simulation explains the same readings as an entangled pair processed by the usual conjugator. This comparison assumes perfect vacuum at the dark port. A finite string of silent launches cannot establish that premise.

## Two exact regions

Use [83R's local protocol](pairlabel.md), one isolated reference $R$, a signal $A$ and a fixed local channel $A\to B$ with independent auxiliary systems. Direct trials record a binary label $j$ from $A$ and reference silence at calibrated efficiency $y$. On other trials the outputs are $c=\sqrt s R-\sqrt\alpha B$ and $d=\sqrt\alpha R+\sqrt s B$ with $s=1-\alpha$ and $0<\alpha<1$. Assume $c$ exactly vacuum. Measure $d$ at intensity efficiency $t$. All calibrated counters here have independent photon loss and zero false clicks. Set $a=\alpha y$, with $0<t<a<1$. Write

$$
u_j=\Pr(j),\quad r_j=\Pr(R\text{ silent}\mid j),\quad
T=\Pr(\text{both return counters silent}).
$$

Ignore labels of probability zero. No energy limit, channel gain or specified source marginal is imposed. A **joint explanation** has positive branches on $RB$ whose traces and direct reference probabilities match the label data and whose sum gives the return statistics. We ask whether *some* compatible device and source can realize the data. This is distinct from reconstructing the actual joint state or the actual device on every input.

For $0<r\le1$ define $C(r)=r^{t/a}$. Define $F$ by joining the points

$$
((1-a)^n,(1-t)^n),\qquad n=0,1,2,\ldots
$$

with lines between neighbors. If any $r_j=0$, neither explanation exists. Otherwise, except when all $r_j=1$, the exact intervals are

$$
\begin{array}{ll}
\text{separable source}& \displaystyle \sum_j u_j r_j<T\le\sum_j u_j C(r_j),\\
\text{joint explanation}& \displaystyle \sum_j u_j r_j<T\le\sum_j u_j F(r_j).
\end{array}
$$

When all $r_j=1$ the only possible $T$ is one. The strict endpoints matter in infinite dimension. A pulse with unbounded possible energy still has a probability distribution on finite integers. A point at infinity would change the model.

### Proof for any joint explanation

Positivity forces each labelled branch to be in the same dark subspace. A general bright state in that branch has a probability law on $n$, and off-diagonal entries cannot affect either probability. Reversing the splitter gives a binomial distribution of reference photons at fixed $n$. Thus the direct and sampled silence probabilities are averages of $(1-a)^n$ and $(1-t)^n$ respectively. The points lie on a strictly concave power curve of exponent $\log(1-t)/\log(1-a)$. The upper hull is precisely the polygon $F$, attained by mixing adjacent numbers. At the matched tap $t=1-\sqrt{1-a}$ the smooth curve is $\sqrt r$. Replacing the polygon by that curve was a relaxation.

### Proof for separable sources

Each product term of a separable preparation can be assigned its direct-label probabilities and independently passed through the local channel. This gives separable branches, also for continuous mixtures by the [product integral representation](twoceilings-protocol.md). Every pure product component of a dark branch must itself be dark, since the failure probability is nonnegative. Such a product comes from a coherent bright wave mixed with vacuum. This [known splitter property](twoceilings-protocol.md) can be seen in the analytic representation of Fock vectors. The product must obey $f(z)g(w)=h(\sqrt\alpha z+\sqrt s w)$. Neither constant term can vanish since setting its variable to zero would make $h$ identically zero. After normalizing the constants, the entire function satisfies $H(v+w)=H(v)H(w)$ and hence is exponential. This proof needs no energy moments.

A coherent bright wave of mean $\mu$ gives $(e^{-a\mu},e^{-t\mu})$. The [known two-setting classical region](twoceilings-protocol.md) gives $C$ by concavity. A single intensity attains it. The coherent Poisson distribution is itself an allowed distribution on number states, so $C\le F$, strictly away from vacuum. This classical result applies to each hypothetical pile despite observing the bright counter only without its label.

### Why the bounds are sufficient for these data

In either case mix vacuum with a large finite number or intensity $N$ whose reference silence is below $r$. Fix the weights to hit $r$ exactly and let $N$ increase. The tap frequency approaches $r$ from above. No nonvacuum component can attain equality. Mix such a lower construction with the upper one at fixed $r$ to hit any interior value. Summing the two labelled intervals gives exactly the intervals above, since only the total $T$ must be reproduced.

A legitimate single-mode construction is available. Form the labelled $RB$ states by running the splitter backwards on each chosen bright preparation and vacuum. Encode $|j\rangle|n\rangle_B$ into $|2n+j\rangle_A$. The direct apparatus reads parity and the return device decodes and drops the label. These operations have a common instrument. The coding is local on the signal side and preserves separability in the coherent construction. It respects the one-mode premise and needs no hidden message, though it is a deliberately flexible device. A promise of a known signal counter, a maximum input energy, or a fixed calibrated channel would invalidate this sufficiency argument. The [mixture table](twoceilings-models.csv) supplies the weights for concrete examples.

## Checks, effect size and limits

Take $x=1/4$, $\alpha=x/(1+x)$, $y=0.9$ and $t=1-\sqrt{1-a}$. With the squeezed source and conjugator in [83R](pairlabel.md) put $g(v)=(1-x)/(1-xv)$. At nominal signal efficiency $z$, $u_0=g(1-z)$, $u_0r_0=g((1-z)(1-y))$, $u_1r_1=g(1-y)-u_0r_0$ and $T=1/(1+t(1+x)/(1-x))$. The [numerical crossings](twoceilings-roots.csv) with the two ceilings occur near 0.102902 and 0.177988. They apply to this family and these observations only. A smaller gap can be resolved at fixed direct probabilities only with increased precision. For the 14% example, even estimating $T$ alone to half the 0.002554 gap at one-sided size 1% by Hoeffding calls for about 1.42 million returns. This illustration omits direct uncertainty and failure of exact cancellation. A finite experiment needs a separate robust inequality.

Run `python3 -B LocalExchange/twoceilings.py` with the [recorded versions](README.md#replay). Deterministic linear programs at cutoffs 6, 20 and 80 recover the upper number envelope to $10^{-8}$ at the last cutoff. The 120 infeasible low-cutoff rows are retained. They reflect missing high sectors. The constructions are checked against Poisson sums, binomial attenuation and independent matrix exponentials at selected levels. Alternatives at $x=0.1,1/2,2/3$ and four tap strengths are sensitivity checks. No experiment or claim of priority is implied.

The geometry of two curves explains the difference between two inferences. Drawing the polygon already uses a discrete ladder. Its success here cannot explain the existence of that ladder.
