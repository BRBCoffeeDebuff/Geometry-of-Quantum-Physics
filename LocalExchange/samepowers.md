# 70X · All powers agree but a bounded reading differs

[Index](README.md) · [Prior work and test design](samepowers-protocol.md) · [Program](samepowers.py) · [Data](samepowers-data.csv) · [Moments](samepowers-moments.csv) · [Tails](samepowers-tails.csv) · [Trials](samepowers-trials.csv) · [Replay](README.md#replay)

**Knowing every average power of a reading can still leave its histogram undecided.** Two explicit gain distributions produce the same variance, the same fourth moment and the same list continuing forever. Apply a cosine to each reading before averaging and the answers are about .194 and .631. The cosine never exceeds one in magnitude, so extreme pulses cannot dominate the average.

![Positive and negative sine tilts have equal moments but different mean cosines](samepowers.png)

## A failure of inference

Use a unit real quadrature X of a Gaussian field. Let Z have standard normal density multiplied by $1\pm\sin(\pi Z/2)$ and put $V=e^{2Z-2}$, independent of X. Both densities are positive almost everywhere and normalized by symmetry. With $Q=\sqrt V X$, the [classical Stieltjes construction](samepowers-protocol.md) gives for every integer $n\ge0$
$$
 \mathbb E_\pm V^n=e^{2n^2-2n}.
$$
Indeed exponential tilting shifts the Gaussian mean of Z to $2n$. The sine term then integrates to zero. In particular $\mathbb E V=1$. Each even product of $2n$ fields scaled together has precisely this same multiplier in the two models. Odd products vanish. This applies to ordered Gaussian quantum correlations too.

There is no contradiction with uniqueness of a Fourier transform. The moments are derivatives at zero and here the Taylor series has zero radius. In the explicit conditional Gaussian readouts,
$$
 L(s)=\mathbb E\cos(\sqrt{2s}\,Q)=\mathbb E e^{-sV}.
$$
Thus the cosine tests the Laplace transform, which uniquely specifies a positive scale law when known for all $s>0$. One sample of the transform can distinguish this particular pair. It cannot reconstruct an arbitrary scale law.

For clarity about domains, take a direct integral of ordinary vacuum representations with the indicated gain. Restrict each to the closure of the field polynomial orbit of the vacuum. Their polynomial Hilbert spaces are canonically isometric because every product inner product is identical. Local polynomial cyclicity on that closure follows by recovering powers of V with local brackets and approximating the free particle sectors by local Wick products. More explicitly, an n-particle term carries the factor $V^{n/2}$, arbitrary further integer powers come from brackets, and local free one-particle smears span densely by positive-frequency local cyclicity. Products span their symmetric tensor powers. Free Wick subtractions use only the same local V. All these scale factors have finite norm.

The multiplication model in each larger space has a genuine spectral measure for Q. Compressing to the common polynomial space gives positive operator valued measures reproducing its moments on that domain. Their vacuum laws differ. This argument does **not** identify the two larger theories or prove sharpness, mutual commutation of compressed effects, or a unique physical instrument. This distinction matters before interpreting the [one-scale result](onecenter.md).

## One exact test and a severe instability

Within the stated conditional Gaussian model and with $\mathbb E V=1$ independently fixed, Jensen gives $L(s)\ge e^{-s}$ at any one $s>0$, with equality only for constant V. More quantitatively let
$$
 D_s(v)=e^{-sv}-e^{-s}+se^{-s}(v-1).
$$
For $0<d\le1$, convexity gives
$$
 \Pr(|V-1|\ge d)\le
 \frac{L(s)-e^{-s}}{\min(D_s(1-d),D_s(1+d))}.
$$
Negative estimated gaps require uncertainty propagation or model checks. They are not negative probabilities.

But choose V equal to M with probability $M^{-3/2}$ and otherwise $(1-M^{-1/2})/(1-M^{-3/2})$, $M>1$. The mean stays one and all fixed bounded continuous tests of Q tend to their ordinary Gaussian values. The fourth moment grows at least as $3\sqrt M$. At $M=10^{10}$ the [gap at s=1](samepowers-tails.csv) is below .000004 while the fourth moment exceeds 300,000. No finite accuracy in that test bounds the fourth moment without a tail premise.

## Checks and scope

The [independent integrations](samepowers-data.csv) use adaptive and uniform quadrature, Gaussian truncation error below $10^{-31}$ for the bounded integrand, and the [moment check](samepowers-moments.csv) shifts the integration grid with the tilted peak. A fixed grid would lose high moments. [Direct rejection sampling](samepowers-trials.csv), seed 70024, at 30,000 and 300,000 passes the five-standard-error checks including $s=1$.

For the registered $s=e^2$ take 6,000 independent preparations and compare the mean score with .45, choosing plus below threshold. Missing scores count as zero. With independently validated total bias .01, Hoeffding gives worst error bounds below $10^{-79}$ and $1.25\times10^{-38}$. These are conditional design calculations. Clipping, reference offsets and common gain drift need independent tests. The shapes are deliberately far apart. A classical Gaussian wave subject to the same gains predicts exactly the same records.

**Decision.** Keep the bounded statistic. Drop the inference from all polynomial averages to all possible detector readings. The regularity of the measurement itself is the next physical question.
