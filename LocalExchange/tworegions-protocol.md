# 72N · Can two independently preparable regions recover the same fluctuating scale?

1 January 2027 UTC · [Source 0e3064e7](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/0e3064e71c504396e63c9e0302cd6f3212bd5b70) · [Plan](../RESEARCH_PLAN.md)

## Small claim and closest results

In [70W](onecenter.md), take two fixed bounded spacelike separated regions. Suppose both can recover a common nontrivial binary label with errors tending to zero, using bounded local tests. Is this compatible with a separating vacuum and even one normal state realizing the product of the vacuum marginals? Apply the comparison to noisy quadrature thresholds on a sequence of orthogonal packets. Check whether complementary boundary reconstruction by itself selects the scale.

* [Fewster, pp. 2–3](https://arxiv.org/pdf/1501.02682#page=2), [Lett. Math. Phys.](https://doi.org/10.1007/s11005-015-0798-2), gives the split inclusion and normal product-state consequence. We ask only for the product of the specified marginals in the same representation. Statistical independence is stronger than spacelike commutation.
* [Dybalski, Theorem 3.3](https://arxiv.org/pdf/0905.2050#page=12), [J. Phys. A](https://doi.org/10.1088/1751-8113/42/36/365201), already proves uniqueness and purity under a condition on many separated finite-energy observables. Here the laboratories do not move apart. Access to more packet modes inside a fixed laboratory is a separate assumption, with no uniform energy cutoff.
* [Harlow, Eq. (5.23)](https://arxiv.org/pdf/1607.03901#page=24), [CMP](https://doi.org/10.1007/s00220-017-2904-z), explicitly reconstructs a central bit on either of two complementary regions. See later work on [uniqueness of complementary recovery, Theorems 1.1 and 3.7](https://arxiv.org/pdf/2509.19299#page=11), [JHEP](https://doi.org/10.1007/JHEP08%282026%29096). A code subspace and a faithful normal vacuum on the whole two-region algebra have different hypotheses. No AdS/CFT assumption enters the field calculation.
* [Palomar and Verdú, IEEE Trans. IT 54, 964, abstract](https://palomar.home.ece.ust.hk/papers/2008/PalomarVerdu_TransIT2008_lautum.pdf#page=1) define the reverse direction of the product-versus-joint divergence, known as lautum information. The abstract was indexed but the full PDF was unavailable through the search tool. We use only classical records and the log-sum inequality. Other searches included infinite Gaussian samples, faithful state correlations, later split and boundary results. No priority claim for the standard operator-algebra facts or classical testing.

## Register before computation

Check the abstract argument against [72M](silentinputs.md) and separately against a full conditional Gaussian representation. In each lab measure n normalized real mutually commuting quadratures on orthogonal packets, with independent Gaussian noise of variance .04. Use absolute threshold .5 in field units. Two equiprobable squared gains .05 and 1.95, shared on a run. Classify high when the fraction of threshold crossings exceeds the midpoint between the two exact calibrated rates. Compare with an independently resampled gain per laboratory preserving each entire local law. Also keep nearly shared labels with a fixed .01 mismatch as a counterexample to any claim from a few trials or a single finite resolution. Evaluate n at 1, 4, 16, 64 and 256. Give an entropy or precision bound for finite data, including the limits of that bound. The same noisy counts apply to conventional Gaussian fields, quantum vacuum packets in the stated direct integral and ordinary classical common-noise experiments.

Compute exact binomial tails by two methods within $10^{-11}$. Independently simulate actual continuous amplitudes with seed 72014. Use 500 and 5,000 independent batches for n at 4 and 64. Require disagreement counts within five standard errors plus two counts. At n=64 and 5,000 batches only, reject independent labels for observed disagreement below .20, allowing .03 absolute bias on disagreement. Seek risks below .001. Calibrate gains, orthogonality, detector noise, common jitter, missing packets and classification on separate runs. Keep all batches. Compare the same label encoded on two qubits and test a noncommuting phase as a broken reconstruction. Rejecting independent labels in a given source does not reject independent **preparability**.

## Search log

~~~text
algebraic quantum field theory split property operational independence disjoint spacelike algebras center common observable statistical independence C* W* Schlieder property theorem
two spacelike separated algebras meet center split inclusion local commutativity field algebra double cone Fewster split property preparation common center
Haag Swieca compactness nuclearity multiple vacua center phase space condition vacuum degeneracy Dybalski vacuum uniqueness correlations quantum field
quantum field theory split property common center superselection sectors independent local preparation split distances center Maxwell electric flux
holography reconstruction same operator disjoint boundary regions algebraic quantum error correction complementary recovery center classical information copies shared variable no cloning
holographic entropy center algebraic quantum error correcting codes Harlow theorem complement center arxiv
bounded local detectors noisy threshold gain shared phase direct integral field algebra central superselection split property common variable
independence exactly statistically independent approximate joint distribution same central observable total variation lower bound common information copying
Wightman fields algebraic nets reconstruction affiliation weak commutant split property local fields bounded functional calculus weak polynomial domain
subsequent 2026 holographic error correction center complementary recovery split property gauge theory factorization issues shared observables
split property perfect correlations vacuum arbitrarily close Einstein Podolsky Rosen states faithful normal distinguishability Summers Werner Bell maximal correlation coefficient separated split
split inclusion normal product state equal marginal no perfect correlation faithful state EPR observables theorem quantum field theory Reeh Schlieder
split property QFT vacuum reverse relative entropy product of marginals to joint mutual information lautum information upper bound correlations
maximal correlation split property strictly less than 1 bounded measurement QFT vacuum EPR distal anti correlation Haag Kastler Clifton theorem
Haag Kastler split property common center nontrivial multiple vacua statistical independence Reeh Schlieder factoriality scalar smeared field algebra common observable
holography quantum error correction redundant classical opposite boundary commuting broadcast information exact shared center complementary reconstruction Harlow theorem arxiv
quantum field theory state determination measurements on many modes bounded region measuring field normalization superselection sectors variance vacuum distinguish covariance singular gaussian measures
Kakutani Feldman Hajek dichotomy mutually singular Gaussian sequences field variance estimation quadratic variation Gaussian free fields singular scales fixed domain
Araki relative entropy von Neumann algebra monotonicity binary coarse graining Donald Uhlmann theorem quantum measurements normal states relative entropy data processing
Lautum information reverse mutual information Palomar Verdu relative entropy product joint continuous distributions 2008 quantum lautum
correlation type III algebra AQFT vacuum uniform absolute continuity normal faithful state convergence strong vector cyclic separating normal functional theorem
quantum fields split property bound relative entropy mutual information Hollands Sanders algebraic separated regions reverse mutual information split state 2026
~~~
