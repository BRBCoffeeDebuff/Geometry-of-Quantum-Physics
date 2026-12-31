# 35I · When does dividing light justify a count?

29 December 2026 UTC · [Source e3ea543](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e3ea5431284a570008af754e13df2629f0977714)

[35H](pair-proof.md) used an unknown integer abundance and a specified complex rotation. Remove both. A splitter distributes calibrated nonnegative fractions of a single input across a finite list of threshold receivers. Let $F(x)$ be the probability that **all** reports lie within a group of total fraction $x$, including launches with no reports. Require that this function be common across groups and settings. Assume $F(1)=F(1-)=1$. Does this force a statistical count even if we specify no microscopic carriers? Does it constrain their energy or phases? Keep the fraction calibration separate from its derivation.

## Priority and overlap

* Kallenberg, [Foundations of Modern Probability, 2nd ed., Theorems 12.8(i) and 12.12](https://doi.org/10.1007/978-1-4757-4015-8), pp. 235–236, and [Probabilistic Symmetries, Theorem 1.26 and second proof](https://doi.org/10.1007/0-387-28861-9). In a finite diffuse space a symmetric simple point process is mixed binomial. In particular the proof already uses the avoidance function depending only on measure. Published prior characterization. Our input is a family of finite experiments. No joint counterfactual point process is assumed. The route via random grouping also implements the classical [absolute monotonicity theorem](https://encyclopediaofmath.org/wiki/Absolutely_monotonic_function), see [Tropp, Ch. 19, Exercises 19.27–28](https://www.tropp.caltech.edu/notes/Tro22-Matrix-Analysis-LN.pdf#page=190). Treat the count representation as prior mathematics.
* Baslingker and Dan, [Stochastic Processes and their Applications 185 (2025), 104632](https://doi.org/10.1016/j.spa.2025.104632), [preprint Theorem 3](https://arxiv.org/pdf/2312.02766#page=6). A random subset of $m$ sites allows all real powers of the void functional at least $m-1$. Powers of a uniform singleton below that value must be integers. This already covers the proposed finite counterexample. Quantify its distance from the unrestricted count laws and its physical detection cost.
* Standard optics assumes the single-input number law, e.g. [Zambra et al., Eq. 1](https://arxiv.org/pdf/quant-ph/0502060) and the studies in [35H](pair-protocol.md). [Phys. Rev. A 109, 033713 (2024), abstract](https://doi.org/10.1103/PhysRevA.109.033713) uses this unequal two-output apparatus to bound the joint no-click probability given marginal probabilities for classical light. Here the comparator includes Fock states and every mixture. [31X](../Retention/void-proof.md) used rotations of *contiguous* windows. [32A](../Receivers/pair.md) used independent pieces in a different argument. Do not assume independence of binary responses.
* Followed the symmetric-process and Bernstein arguments, partial divisibility and later citations, optical click counting, finite exchangeability, and positive approximation. Index snippets and abstracts for some books and journal articles. No exhaustive forward citation database or priority claim.

## Fixed comparisons

1. Try a random grouping of the occupied cells of a balanced physical splitter. Compare with independent attenuation, finite divisions, empty inputs, saturation, an everywhere responding detector and the same records with arbitrary action values. Check which premise rules out unbounded refinement with no finite count representation. Distinguish a classical collection of grains, a continuous wave driving random reports, and quantum counts. Check whether any such result implies the phase used in 35H.
2. Use $F(x)=x^{3/2}$ as the fractional comparison and mix integer powers as the ordinary model. Quantify the **minimum total variation distance** at one unequal two-output splitter from every integer mixture, without assuming a mean or cutoff. Try the signed difference of exclusive flags. Also ask for the smallest uniform error in $F$ over all fractions with a common approximating law. Test exact 1, 2, 3, vacuum, a Poisson source, equal splitting, a random threshold, complementary fractions, three-way extension, and held-out fractions 1/7 and 2/9. Check finite enumeration or independent linear programs to $10^{-8}$ on well-conditioned cases. Include an adversarial imbalance or loss.
3. For a single binary split choose the fraction maximizing the signed gap analytically for $3/2$ before trial generation. Test the unrestricted count model with a midpoint threshold. Use all launches, including both silent and both responding, one signed score in $[-1,1]$, .002 total adverse bias and .01 directional risk per hypothesis. Other exponents, fractions and distance norms are exploratory. No data fitting or laboratory sample is planned.

## Search ledger

~~~text
n8145  random subset avoidance depends only Lebesgue measure capacity functional characterization mixed binomial process void probabilities exchangeability random closed sets
n8146  Bernstein absolutely monotone functions finite differences probability generating functions theorem discrete mixtures random point process avoidance functional
n8147  random finite set containment functional only volume completely monotone allocation symmetric Choquet random set exchangeable capacity binomial mixture
n8148  conditional uniform point process order statistics mixed binomial process avoidance functional exchangeability Kallenberg simple point process canonical representation
n8149  photodetectors arbitrary multiplexing click functional probability generating function without assuming photons binomial splitting statistics absolute monotonicity
n8150  exchangeable random measures completely alternating Choquet capacity Bernoulli sieve occupancy inconsistent photon click probabilities splitting consistency
n8151  random measure exchangeable void probabilities only volume characterization random set uniform iid mixed binomial processes capacity functional
n8152  probability generating function characterization all differences nonnegative Bernstein absolutely monotonic finite differences random sets containment
n8153  finite de finetti approximation sampling without replacement probability generating functions empty boxes approximation moments counts
n8154  photodetection photon statistics multiplexed on off detector splitting invariance arbitrary number click detector generating function absolute monotonicity noninteger powers
n8155  mixed sampling processes point process invariance finite characterization mixed binomial point process uniform sets random exchangeability
n8156  "Partial divisibility of random sets" "powers" union convolution 2025 2026 divisibility citations
n8157  "Bernstein" "mixed binomial" "Kallenberg" 1.26 void probability completely monotone interval theorem symmetric random measures support
n8158  "Thinning" "photo" click-counting variable multiplexing generating function occupancy convergence binomial distribution finite splitting threshold probabilities
n8159  sharp uniform difference hypergeometric probability no success binomial no success sampling replacement falling factorial inequality bound all one color
n8160  "Partial divisibility of random sets" union-convolution divisibility further work Bernstein completely monotone powers random sets forward citations
n8161  sampling with and without replacement avoidance all draws same set binomial hypergeometric no success sharp bounds distance
n8162  finite differences probability generating function Bernstein polynomial rates absolutely monotone functions occupancy random number active cells photon click statistics approximation
n8163  site:arxiv.org photon click distributions binomial convergence photon-number on-off detectors finite splitting occupation correlations generating function arbitrary number efficiency
n8164  best uniform approximation fractional powers x^alpha on [0,1] polynomials nonnegative coefficients positive coefficients minimal error probability generating functions integer powers
n8165  best approximation x^alpha absolutely monotone functions polynomials positive coefficients one sided constraints Chebyshev difference powers
n8166  beam splitter unbalanced inequality difference two no click probabilities detection photon probability nonclassicality tight bounds click statistics variable attenuation photon number
n8167  one unequal beam splitter unbalanced on off detectors two probabilities click statistics convex hull linear inequalities photon number difference singles imbalance
n8168  site:arxiv.org generating functions uniform approximation noninteger powers convex hull positive polynomials absolute monotonic Chebyshev systems
n8169  site:arxiv.org single click two detectors unbalanced beam splitter threshold photon number distribution asymmetry difference bound tight inequalities clicks
n8170  "Tight nonclassicality criteria for unbalanced" arxiv click 2025 HBT statistics inequalities extensions photon number witnesses detector independent
n8171  "Partial divisibility" random sets "Baslingker" lattice 2026 powers fractional sets complete monotonicity citations
n8172  "unbalanced" "photon statistics" direct constraint difference no click probabilities quantum mechanically admissible statistics incompatible click distributions detection calibration
n8173  "probability generating functions" "best approximation" uniform fractional exponents positive coefficients polynomials nonnegative coefficients approximations monomials convex combination
n8174  "Bernstein" "absolutely monotone" power series finite differences theorem positive coefficients proof forward differences chapter
n8175  photon statistics variable beam splitter vacuum nonclassical light HBT complete family achievable measurement statistics no click quantum region all states POVM inequalities
~~~
