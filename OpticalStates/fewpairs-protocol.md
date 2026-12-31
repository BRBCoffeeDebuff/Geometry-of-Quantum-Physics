# 41G · Can we tolerate observed doubles?

29 December 2026 UTC · [Source 65aed81](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/65aed819d598a5236caf0dbf937358bc6437d3d6) · [Plan](../RESEARCH_PLAN.md)

## Literature checkpoint

Retain a smooth local free-stream mixer but drop the exact prohibition on multiple events. Accept $r$ orthonormal channel combinations of a single ring harmonic $h$ and measure total number $N$, mean amplitudes, singles and $F_2=\mathbb E[N(N-1)]$. Can the pair content of a high single rate be bounded below? Seek continuity back to the [41F](neverpair-proof.md) rank ceiling at zero mean field. Distinguish a cap on total grade from an unobserved high-count tail.

* [Audenaert, Theorem 1, Eq. (1)](https://arxiv.org/pdf/0705.1276#page=1), published in Journal of Mathematical Physics, bounds the sum of marginal Schatten norms. [Dimensionally sharp inequalities for the linear entropy, Lemma 2, Eqs. (21)–(26)](https://arxiv.org/pdf/1903.11887#page=3), published in Linear Algebra and its Applications, give the resulting correction to subadditivity including the sign condition before squaring. Compare the [earlier Bloch representation approach, Theorem 2](https://arxiv.org/pdf/1710.02473#page=10). These are established bipartite state inequalities. We need an actual map from measured current moments to the two marginals.
* [Lim and McCann, Theorem 1.10](https://arxiv.org/pdf/2001.11851#page=6) bounds the variance for real vectors supported in fixed diameter. It covers projections of a regular simplex. [41F](neverpair-protocol.md) records the coefficient problem for complex choices. A pointwise projection onto channel contrasts and subtraction of a scalar lowering symbol can be tested separately.
* [A quantum non-Gaussianity criterion, preprint, Eq. (4) and pp. 4–5](https://arxiv.org/pdf/2511.08488#page=5) considers measured correlations against a different state class. See [Hassler and Otten](https://arxiv.org/pdf/1509.00485#page=6) for the sensitivity of contact-radiation statistics to the readout. No deduction of exact exclusion from low coincidences. For an alternative approximation route see [AAK theory applied to exponential sums](https://arxiv.org/abs/1609.09603). An operator norm approximation to a symbol need not control an entire occupied sea in Hilbert–Schmidt norm.
* Searches included entropy inequalities and their successors, disjoint pairs in weighted bipartite graphs, marginal purity, low-rank tensor stability, periodic quantum transport and photon moment tests. Access to public papers, preprints, abstracts and excerpts. No priority claim.

## Fixed comparison

1. Test the centered occupation $s=\mathbb E N-\sum_i|\langle b_i\rangle|^2$ against a bound on the second factorial moment using the occupied-empty crossing. Check signs, multiplicities of two replacements and low-purity cases. Seek an option without a calibrated phase. Keep possible rare bright counts in the record.
2. Use four channels on the first harmonic and opposite balanced shifts with two vacancies. Rotate a spectator into the group used for the two-mode equality case of 41E. Compare occupation bit moves against one-body contractions and check the two-pair contribution separately. Include complex rotations, two independent sources, coherent means, another harmonic, a second shift and larger channel number. Target absolute errors below $10^{-9}$. Vary cutoff and clock independently.
3. One primary test. Two orthogonal first-harmonic differences, total grade at most two, $\sum|\langle b_i\rangle|^2\le.01$ independently certified. Null is the local mixer family. Alternative has .95 singles and no multiples. Use a split at true single probability .86. Reject only with observed single fraction at least .905 **and** at most two reported multiples. Take absolute single probability bias at most .01, multiple detection efficiency at least .9, alternative false multiple rate at most .0002. Require independent identical trials and conditional size and miss at most .01 by binomial tails, summing separate miss probabilities. Report a larger grade cap as a diagnostic. A failure to find a usable cut is a valid negative result.

## Queries

~~~text
1 robust certification of single photon efficiency antibunching g2 factorial moment bounds non Gaussianity faithful witnesses vacuum single photon source statistics
2 low rank approximate Hankel stability rank one near geometric sequences uniform Hardy space matrix singular values approximation norm Adamjan Arov Krein Hankel trace norm
3 quantitative stability almost rank one matrix spaces approximate pure states linear maps preserve decomposable tensors simple tensor subspace product states robustness
4 electron shot noise nonclassical radiation microwave single photon brightness bound second factorial moments perturbation bosonization current Fermi sea
5 finite Fourier polynomial unitary matrices chiral quantum transport Floquet shot noise optimal minimization eigenvalue variance binary photon emission harmonics fermions
6 almost perfect antibunching photon counting shot noise quantum point contact photon statistics emission efficiency second order correlation quantum Hall upper bounds microwave source
7 linear entropy subadditivity Tsallis q=2 inequality marginal eigenvalues sharp dimension stability gap purity bipartite density matrix Audenaert
7 linear entropy mutual information lower bound product reduced linear entropies subadditivity equality bipartite purity Frobenius
8 weighted bipartite graph sum of squared degrees maximum degree non intersecting pairs disjoint edges matching inequality maximum weighted line graph
8 probability differ in both coordinates independent samples marginal max collision probability lower bound joint distribution rook graph
9 two fermion Slater rank linear entropy concurrence matrix minors subadditivity noninteracting fermions photon correlations exchange purities
10 Audenaert subadditivity q entropies sharp linear entropy inequalities Morelli purity bound bipartite extremal states marginal spectra eigenvalue arxiv
11 lower bound mutual logical entropy terms probabilities nonequal both independently sampled inequality coincidence collision largest mass
11 subadditivity Tsallis 2 entropy equality extremal lower bound operator norm Ky Fan marginal eigenvalues product max probability
12 Lim McCann isodiametric variance bounds measure diameter sharp quantum variance observables sum commuting projections normal operator departure variance probability simplex Ky Fan
~~~
