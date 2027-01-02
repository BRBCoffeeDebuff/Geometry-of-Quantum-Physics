# 63R · How much does independence fix?

[Index](README.md) · [Prior work and test design](balancebias-protocol.md) · [Program](balancebias.py) · [Data](balancebias-data.csv) · [Refinement](balancebias-steps.csv) · [Spacing scan](balancebias-series.csv) · [Replay](README.md#replay)

A pulse has 70% of its squared wave amplitude in the lower of two separated bands. Must 70% of the individual readings land there? **Independence and consistent addition of frequencies allow a bias.** With a particular preference for the lower band the fraction becomes 82.35%. Recording two frequencies independently and adding them still agrees exactly with applying the biased rule once to the total spectrum.

![Opposite frequency preferences both obey independence. Squaring the density fails and a variable bias can fool tests on identical copies](balancebias.png)

What makes this ambiguity narrow is a [known theorem about the Boltzmann distribution](balancebias-protocol.md). On a frequency grid it leaves only one parameter. We show how to use the theorem when the source supplies ordinary finite-width bands and never supplies a perfectly monochromatic pulse.

## What is and is not assumed

Use angular frequencies $\omega\ge0$. A scalar complex wave $Y$ supplies the geometric measure $P(d\omega)=|Y(\omega)|^2d\omega$ after unit normalization. This gives the **input**, with no assumption that event fractions equal it. A total frequency has squared-norm law $P*Q$ on the product of independent amplitude profiles, by integration over the two frequencies. The star denotes convolution. We have already assumed the Hilbert norm, the tensor product for these preparations and the additive generator of common time translations.

Hypothesize one map $F$ on all compactly supported probability densities on the half-line, taking values in probability measures. Require the following.

1. The output depends only on the input spectral norm profile. This includes totals with many ways to reach a frequency. One profile receives the **same response** as a single pulse or as the sum profile of a pair.
2. The topological supports agree. Every open interval carrying geometric power is possible and every open interval with none is silent. No absolute continuity of the answer is assumed.
3. On any fixed bounded band, $L^1$ convergence of the input densities implies weak convergence of the output laws. There is no continuity requirement for a sequence approaching an ideal line.
4. Independent reading probabilities multiply, and reading the total agrees with adding the two recorded frequencies. Thus $F(P*Q)=F(P)*F(Q)$ for every pair.

The third assumption is a stability premise on physically shaped packets. The fourth equates two procedures. Just summing the observed counts in adjacent bins is automatic for any probability law and would prove very little.

## Classification for density inputs

Under these hypotheses there is a single real $\beta$ of dimension time such that
$$
F(P)(d\omega)=\frac{e^{-\beta\omega}P(d\omega)}{\int e^{-\beta v}P(dv)} .
$$
Conversely every such map works. Indeed exponentials multiply under addition and the normalizers factor. Bounded support gives stability for either sign. No temperature interpretation is required. The usual spectral rule is $\beta=0$.

**Reduction to the known discrete theorem.** For any compact probability measure $A$ on the half-line take densities $h_j$ supported within $[0,1/j]$. The outputs $F(A*h_j)$ are tight by the support condition. Every subsequential weak limit $B$ obeys
$$
B*F(g)=F(A*g)
$$
for every compactly supported density $g$. To see this, compare $F(A*h_j)*F(g)=F(A*g)*F(h_j)$. The last factor tends to the point mass at zero by support alone. Convolution by even one fixed $F(g)$ is injective here, for example by multiplying Laplace transforms on the positive real axis, where the second factor is strictly positive. Hence the entire sequence converges, independently of the smoothing choice. Call its limit $\widetilde F(A)$. For a density it equals the original output.

This extension preserves support exactly. Inclusion in $\operatorname{supp} A$ follows from the shrinking neighborhoods. For the reverse, use the last identity with $g=h_j$. Each point of $\operatorname{supp} A$ plus any point of $\operatorname{supp} h_j$ lies in the output support by hypothesis. It must therefore lie within $1/j$ of $\operatorname{supp}\widetilde F(A)$ by the identity. Let $j$ grow. Applying the identity successively to $A$ and $B$ and canceling $F(g)$ gives $\widetilde F(A*B)=\widetilde F(A)*\widetilde F(B)$.

If $A_k$ converge weakly on one compact set, $A_k*g$ converge to $A*g$ in $L^1$. For continuous compact $g$ this follows by pointwise convergence and bounded support. Approximate general densities in $L^1$ and use contraction under convolution. The original stability assumption and the same cancellation argument on any weakly convergent subsequence of the extended outputs now give weak continuity of the extension on that compact set.

Apply [Sandomirskiy and Tamuz, Theorem 1](https://arxiv.org/pdf/2307.11372#page=3) first on the nonnegative integer grid, then on grids of spacing $1/k$. The relative weight on $\{0,1\}$ fixes the same exponential slope on every such grid. This follows by comparing a nontrivial two-point law common to the grids. Approximate any compact law by rounding onto those grids and use the continuity just proved. This proves the formula. The proof does not address discontinuous endomorphisms or the full measurability conjecture of the cited paper.

## How a wrong rule can survive a weak test

Two identical band shapes separated by $d$ with lower fraction $p$ give lower event probability
$$
L=\frac{p}{p+(1-p)e^{-\beta d}} .
$$
The shape cancels even for finite bandwidth. Take $p=0.70$, $d=1$ in the chosen units and $\beta=\log 2$. Then $L=14/17$ and the lowest of three sum bands has probability $L^2=0.67820$ against the usual 0.49. The sum bands are disjoint in the test.

* Squaring the input density and renormalizing gives $0.84483$ in the lower single band. The two individual reports then give $0.71373$ for the lowest sum. Applying the same prescription to the sum density gives $0.56547$. In the middle band the two alternatives added **before** squaring. This failed rule is used only on bounded test densities.
* Allow the tilt to vary with the input. For dimensionless frequency $x$ write $b(P)=\operatorname{Var}_P(x)/\log\mathbb E_P e^{x-\mathbb E_P x}$. The denominator is strictly positive for nonconstant inputs. Both parts add under convolution. The ratio therefore stays fixed on every power $P^{*n}$. This passes all identical-copy tests. On two different preparations it fails, with total variation about 0.0630 in the example.

## Instrument and replay

Run **python3 -B balancebias.py** here. A direct grid convolution of the two independent output laws is compared with transforming the convolved input. [Two widths and three spacings](balancebias-data.csv) include a dissimilar partner with lower weight 0.22 and ramp-shaped density. The fixed tilt agrees to $10^{-8}$ throughout. [Grid refinement](balancebias-steps.csv) verifies the within-band mean against $1/\beta-w/(\exp(\beta w)-1)$ above the lower edge of a uniform band of width $w$. The error falls below $10^{-10}$ at 4,096 cells per band. [The curves](balancebias-series.csv) describe the separated-band formula in the narrow-band limit for $d>0$, with the equal-location limit included. Grid points are deterministic.

Use a calibrated frequency sorter on independent one-excitation pulses, band width $1/8$. For separations $0.5,1,2$ the lower fractions are 0.70 in ordinary optics and 0.76743, 0.82353, 0.90323 for the stated tilt. Also test the lowest sum at separation one. Independently calibrate incident powers, spectral purity, resolution, leakage, count response, dark and multiple events. Record all invalids as zero in each fixed denominator. Under a total absolute bias budget of 0.01, 10,000 independent trials per setting and a discrepancy above 0.035, the four planned checks have family sampling risk at most $8e^{-12.5}$ for the specified model. The comparison cannot separate a novel rule from an uncalibrated spectral filter. A source specified solely by the very counts under test would be circular.

### What got simpler?

Only a single parameter remains for an entire family of spectral marginals. The ordinary prediction is shorter. A frequency-sensitive meter can produce apparent bias and no new physics is established. Compared with [36A](../OpticalStates/rays-proof.md) we used no number-resolving ancillary circuits or probability Gram kernel. In exchange we assumed a universal response across different realizations of the same spectrum. We have not explained outcomes within a degenerate total, the origin of a single click or its action. Test that universality assumption next.
