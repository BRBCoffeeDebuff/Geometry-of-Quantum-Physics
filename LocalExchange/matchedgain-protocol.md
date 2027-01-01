# 72K · Can different preparations give a stronger count test using the same three inputs?

1 January 2027 UTC · [Source a9f1011c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a9f1011c4e04223940beb68f966c784c4877da59) · [Plan](../RESEARCH_PLAN.md)

## Minimal comparison and closest work

Keep the [72J](undo.md) programmable return meter and the linear span of the three normalized gain polynomials on the vacuum. Compare two **normalized** preparations with identical pointwise gain intensities so any detector reading only the gain must give equal rates. Seek the maximum absolute difference in binary return probabilities, allowing mixed or complex states in this span. Fix the real return effect. Check if complex pure preparations suffice. Compare the use of shots with 72J, which measured a signed score with a path register. These are different statistics.

* [Chua, Plaumann, Sinn and Vinzant, p. 15, paragraph for degree four, and Prop. 2.4](https://arxiv.org/pdf/1608.00234#page=15), chapter in *Ordered Algebraic Structures and Related Topics*, already give the segment of Gram matrices representing a positive binary quartic. The [later binary form study, Thm. 5.3](https://doi.org/10.1007/s00454-022-00385-w) treats generic extreme ranks. The single direction of the difference is prior mathematics. Here the common polynomial may vary and the norm is set by a specific gain measure.
* [Carmeli et al., perturbation operators p. 2 and Thm. 1](https://arxiv.org/pdf/1708.05597#page=2), [New J. Phys.](https://doi.org/10.1088/1367-2630/aacbea), use directions invisible to a measurement to characterize coherence detection. [Watrous, Theorem 3.4](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf#page=5), *The Theory of Quantum Information* (2018), gives trace distance optimization over measurements with inputs fixed. We vary inputs with one return effect fixed.
* [Spekkens, Sec. II](https://arxiv.org/abs/quant-ph/0406166), [PRA](https://doi.org/10.1103/PhysRevA.71.052108), defines operational equivalence using **all** allowed tests. We require equivalence only for functions of the gain. This is no test of contextuality. Searches included alternative phase reconstructions, distance to structured matrices, ambiguity of moment sequences and follow-up papers. Checked selected passages, abstracts and published records. No priority conclusion.

## Before computation

Take the shared squared gain v as in 72J with mean one and log variance four. The two joint packets, unit detector noise, four thresholds and coherent inversion stay fixed. No gain readout and no higher input polynomials. Assume controlled state preparation within that span. Predict the probability of auxiliary return for each state. An unrestricted detector acting independently at each v predicts zero difference. Ordinary quantum theory on a truncated register predicts the projected rates. Classical amplitude optics predicts their intensity analogues with any programmed mixture realized as an average.

Derive an upper bound and exhibit a saturating pair or retain a failure. Compare with the simpler normalized sum and difference of the first and last inputs, restoring the middle input in a mixture as necessary. Test loss of phase, a complex perturbation, real pure states and a positive finite support. Fit nothing to trials. Rebuild the 72J finite return probabilities using direct Hermite projections, check the original score to $10^{-9}$ and compare pure and mixed implementations. Vary numerical integration, scale and packet cutoffs separately. Check equality of the signed polynomial coefficients independently of grid evaluations. Use seed 72011 and simulate ordinary independent binomial return counts at two million and 200 million per arm. Require agreement within five standard errors plus two counts. Decide only for the optimal pair at the larger size. Reject equal rates if the first exceeds the second by more than 5.8 per million and the pooled number of returns divided by the number per arm is at most .00024. Otherwise high pooled rates are inconclusive. Permit a total bias in the difference of one per million. Use .00030 as the high-rate null boundary and require a calibrated alternative sum at most .00020. Seek both risks below .001 or document a shortfall. Independently calibrate the gains, coherent phases, inverse, false and missing records, and preparation purity. Keep all attempts.

## Search log

~~~text
max contrast preparations equal position distribution different momentum identical position density phase retrieval polynomial root flipping Hilbert space quantum Pauli partners
quantum states distinguishability fixed diagonal difference trace distance diameter maximal coherence witness distance diagonal operator trace norm dual
best approximation Hermitian operator subspace trace norm duality difference of two states same expectation algebra quotient norm
Hankel matrix same moments anti diagonal optimization nearest Hankel matrix operator norm structured low rank moment matrix semidefinite trace dual
two different decompositions same SOS polynomial Gram matrix spectrahedron univariate binary forms sum of squares rank two Gram spectrahedra
quantum state pairs real wave function modulus on real line polynomial phase ambiguity zero flipping Akutowicz Walther Hofstetter stability
maximum visibility trace distance pairs quantum state fixed inner product pure states expectation difference Helstrom quantum measurement
operator system quantum error correction private states indistinguishability subspace fixed observable Wigner Yanase private information
lognormal Stieltjes moment indeterminate polynomial projection weak commutant local algebra normalized contrast gain distribution
quantum tests equal diagonal states diagonal coherence detection robust maximum phase interference measurement detection incoherent operations channel
later papers 2025 2026 Gram spectrahedra rank 2 extreme points binary forms Hermitian polynomials projective Hilbert space phase ambiguity
coherence witness matrix distance scalars hermitian best approximation subspace 2024 2025 arxiv trace distance duality
"Gram spectrahedra" binary quartic line segment Gram matrix Chua Plaumann Sinn Vinzant equation
"Gram" spectrahedra quartic univariate "line segment" polynomial Gram matrices SOS example
trace norm Hahn Banach distance subspace spectral norm matrix dual optimal hermitian matrix weak distinguishability Watrous theorem trace distance quantum states
"Determining quantum coherence with minimal resources" perturbation theorem arxiv
Gram matrix phase ambiguity operationally equivalent preparations spekkens contextuality gram matrices prepare measure 2026
"Gram spectrahedra" Hermitian rank binary forms 2025 2026 faces extreme Gram matrix follow up
"Gram Spectrahedra" Chua vinzant plauMann 2017 Springer DOI 2017 binary forms
trace norm duality hermitian difference positive negative parts lemma trace norm Watrous eq Theorem 3.4 holevo helstrom
~~~
