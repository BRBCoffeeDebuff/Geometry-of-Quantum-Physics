# 85X · Can the many-port bound use two summed detector readings and the center?

2 January 2027 UTC · [Source d0544bfd](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d0544bfdba1f7c331d68a3a9bd365fd19221cae1) · [Plan](../RESEARCH_PLAN.md)

## Claim and prior work

Use the original many-port model from [85W](manymeters.md). Read two sums of **actions**, after transfer, in place of individually resolved ports. The center remains separate. Repeat a randomly chosen grouping on two independent launches. Ask if the measured center, sharing score and a cross-run correlation can test a simplified geometric bound without estimating an individual mean for every port.

* [Saumard & Wellner, Proposition 2.3(b)](https://arxiv.org/pdf/1404.5886#page=5), [Statistics Surveys](https://doi.org/10.1214/14-SS107), characterize the increasing likelihood ratio of a translation family via log concavity. Look for concavity of the comparison curve, then retain a simple chord.
* [Wolkowicz & Styan](https://www.sciencedirect.com/science/article/pii/002437958090258X), Linear Algebra and its Applications, study eigenvalue bounds from traces. The elementary largest-entry bound follows here from Cauchy–Schwarz on the remaining means. [The collision identity](https://people.csail.mit.edu/ronitt/COURSE/F20/Handouts/scribe12-13.pdf#page=5) for independent samples is standard.
* [Alon, Matias & Szegedy, pp. 4–5](https://theory.stanford.edu/~matias/papers/ams_stoc.pdf#page=4), STOC, and [Weinberger et al., Lemma 2](https://www.cs.cornell.edu/~kilian/papers/haschisch.pdf#page=2), ICML, give the prior random-sign methods for unbiased second moments and inner products. The question is whether they suffice for this corrected detector test. Selected conference and journal versions, no priority inference.

## Fixed comparisons

Try the 60/30/10 apparatus at duration eight, a case with a dominant mean and four and eight ports. Compare a direct per-port bound with a reduced one from population summaries. Exhaust masks for small arrays, then use independent pairs and errors from the pair count. Use a deliberately wrong second grouping and a reused launch. Check that one connected port still yields zero. Keep fixed-mask, fractional and exclusive controls distinct. Try to state one finite-sample decision without nonlinear curve fitting.

## Search log

~~~text
site:arxiv.org "log-concavity" "monotone likelihood ratio" location family stochastic order log concavity convolution
site:arxiv.org "log-concave" monotone likelihood ratio translates Efron monotonicity conditional expectations
site:arxiv.org "Cheeger" Lipschitz variance median optimal isoperimetric profile inequality first moment phase threshold
"sharp" "concavity" isoperimetric profile probability metric spaces milman lipschitz functional inequality median
site:arxiv.org log-concave measure extrema variance 1 Lipschitz fixed expectation Bernoulli envelope sphere stability
"Log-Concavity and Strong Log-Concavity" Saumard Wellner proposition 2.3 translation monotone likelihood ratio log concave
site:arxiv.org "Log-Concavity and Strong Log-Concavity" proposition 2.3 monotone likelihood ratio translation family
"monotone likelihood ratio" "location" log-concave density proof Saumard Wellner
"Efron's theorem" conditional monotonicity log concavity independent random variables Saumard 2018
site:arxiv.org majorization extremal minimal "concave" probability vector largest entry mass recurrence Karamata
"most concentrated" vector given maximal probability Schur-concave entropy Fano inequalities floor Ho Verdu sharp distribution maximum
site:arxiv.org lower bounds entropy maximum probability reverse Fano general concave entropy error probability majorization
"maximum probability" "index of coincidence" sharp bounds distribution majorization probability largest entry purity entropy Renyi
site:arxiv.org "index of coincidence" "maximum probability" Rényi largest probability bound Landau Pollak
site:arxiv.org "Wolkowicz" "Styan" eigenvalues trace variance bounds largest eigenvalue pdf
two copies independent collisions estimating purity classical discrete distribution "collision probability" bias
"maximum eigenvalue" "purity" tight bound quantum state maximum eigenvalue probability trace square
"Bounds for eigenvalues using traces" Wolkowicz Styan theorem 2.1 largest eigenvalue formula doi
"Saumard" "Log-concavity and strong log-concavity" DOI statistics surveys 2014 theorem 2.3
site:arxiv.org "bounds for eigenvalues using traces" "largest" inequality Theorem Wolkowicz trace matrix upper
"Alon" "Matias" "Szegedy" random signs second moment streaming 4-wise independent estimator theorem sketch L2
"random signs" "inner products" unbiased sketch AMS inner product estimation random projections binary signs probability estimators
site:arxiv.org random projections "inner product" Rademacher variance random signs unbiased dot product AMS Johnson Lindenstrauss
site:arxiv.org random pixel masks two bucket detector purity classical optics random binary patterns second moment total intensity single pixel
site:arxiv.org randomized measurements purity quantum classical collision probability random binary measurements two-outcome estimators
"The Space Complexity of Approximating the Frequency Moments" theorem 2 F2 random variables algorithm Alon Matias Szegedy pdf
"Feature Hashing for Large Scale Multitask Learning" lemma 2 hashing inner product unbiased theorem random signs
"Rademacher" "inner product" random projections Li Hastie Church 2006 expectation variance random projection equations
site:arxiv.org "XOR" randomized measurement photon number intensity correlations ghost imaging complementary Hadamard patterns two buckets
~~~
