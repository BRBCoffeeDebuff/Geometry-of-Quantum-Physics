# 69L · Can limited spectral capacity replace the octave scale calibration?

31 December 2026 UTC · [Source 4a2e7747](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/4a2e7747ecbc742c330ae9219835ed1804e9d855) · [Plan](../RESEARCH_PLAN.md)

## Scope

Keep [69I's](octavesign.md) balanced sign and total conservation. Compare one high note to n independent identical lower notes with the same combined angular frequency. Drop every calibration relating their extra charge distributions. Assume only that the high alternative has probability at least $1-\tau$ inside a union of D intervals of width w in that charge, possibly points. Seek a bound on the probability one low charge lies in a single interval of the same width. Seek sharpness at n=D. Ask exactly when this forces one common action and what actual boundary information would supply D.

## Closest work

* [Aizenman et al., Theorem 2.1, Lemma 2.1 and §3.2](https://arxiv.org/pdf/0707.0095), [Probab. Theory Relat. Fields](https://doi.org/10.1007/s00440-007-0125-7), give Bernoulli decompositions and concentration via antichains. [Erdős, ICM proceedings, p. 207](https://www.mathunion.org/fileadmin/ICM/Proceedings/ICM1970.3/ICM1970.3.ocr.pdf#page=215) reviews the subset-sum argument. [Sharp concentration, Theorem 1.2](https://arxiv.org/pdf/2201.09861#page=2), manuscript, concerns one concentration interval, and [subsequent integer case, Theorem 1.1](https://arxiv.org/pdf/2603.11043#page=3), preprint, studies asymptotic maximal mass. Take the combinatorial tools as prior work.
* [Theorem 2.5 on decomposable coherence](https://arxiv.org/pdf/1812.08159#page=6), [Quantum](https://doi.org/10.22331/q-2019-11-11-202), identifies the convolution law. [64F](hardcap.md) gives a different bounded-support obstruction. A nonconstant variable with two possible values already gives at least n+1 possible independent sums. A bounded infinitely divisible law is known to be deterministic. Our question concerns **one finite coherent sign test**, allowing tails and imperfect interval resolution.
* [Bousso review, III A](https://arxiv.org/pdf/hep-th/0203101#page=12), [Rev. Mod. Phys.](https://doi.org/10.1103/RevModPhys.74.825), discusses degrees of freedom and Hilbert dimension. See [27V](../WaveHistory/README.md) on counting. A general entropy bound does not by itself give the required support count for a measured charge. Screened compound and quantum laws, optical frequency conversion, concentration and holographic interpretations. Indexed and accessible sources. No priority assertion.

## Test design

Try coupling a lower and an upper fraction of each low distribution, conditioning on the active pairs and counting sums along subset chains. Challenge unequal widths, finite errors, the $n<D$ case and correlations. Check by direct convolutions, optimizing the mass in a union of D intervals by a separate algorithm, and by a direct physical sign matrix. Hold out n=D=2 with largest low atom .8, dithered low values and n>D. Tolerance $10^{-9}$, seed 69012 and five sampling standard errors.

One primary point-support comparison. With independent identical lows, n=D=2 and no high tail, test the null that no low value has mass above .8. Reject at 40 or fewer errors in 10,000 independent fair sign trials, losses counted against success. Absolute bias allowance .0005, near-ideal alternative error .001 before bias. Require both directional binomial tails below .001 or retain failure. Separately stress nonzero high tails and finite bin widths.

## Search log

~~~text
site:arxiv.org "infinite divisibility" "bounded support" deterministic distribution finite support nondegenerate any nonnegative convolution distribution
"sumsets" "support" "n-divisible" independent sum finite support n+1 probability distribution real numbers finite convolution support minimum
site:arxiv.org "infinitely divisible" finite state space distribution real line nonnegative Poisson support subordinator atoms semigroup theorem
site:arxiv.org inverse Littlewood-Offord sharp concentration probability real random variables maximal atom iid two atoms Kolmogorov Rogozin generalized concentration function
site:arxiv.org maximum probability of sum independent random variables in set k points concentration function sharp bound anti concentration discrete convolution maximum atom two point fair n real numbers
site:arxiv.org quantitative stability approximate infinite divisibility finite support distributions Hellinger convolution roots binomial approximation
site:arxiv.org holographic entropy bound quantum energy subspace finite dimension light modes Bekenstein angular frequency distinguishable states fixed frequency
site:arxiv.org "finite dimensional" "convolution semigroup" charge superselection coherent work infinitely divisible states discrete support product energy spectrum
site:arxiv.org quantum clock capacity phase reference energy distribution continuity convolution semigroup finite spectrum physical Hamiltonian hidden dimension
site:arxiv.org photon dispersion "frequency" "quantum" derivation energy frequency relation additive finite number internal states splitting into identical copies Lorentz photon Planck Einstein
site:arxiv.org "decomposable coherence" finite ladder "support" work additive coherent splitting infinitely divisible qubit dimension restrictions
site:arxiv.org exact quantum Markovian "infinitely divisible" finite dimension state preparation coherence resources finite support characteristic functions energies 2026
"finite support" probability distribution "n-divisible" "n+1" convolution sum independent random variables support divisibility theorem Bausch Cubitt
"infinitely divisible" "bounded support" point mass theorem random variable Durrett Steutel proof exercises
"Littlewood-Offord" "sum of k" largest binomial coefficients Erdos Sperner unions antichains theorem probability concentration biased antichain
"concentration" "Bernoulli" maximum atoms sum of independent discrete random variables comparison biased concentration majorization n largest probabilities
site:arxiv.org Littlewood-Offord antichain biased Bernoulli distribution max concentration independent variables arbitrary weights Sperner theorem 2025 2026
site:arxiv.org "infinitely divisible" "quantum" "coherent work" "quantum fluctuation" pure states distribution quantum thermodynamics splitting
"probability distributions" "divisibility" finite convolution "support" cardinality sumsets real line Freiman bound k-fold sumset finite subset
site:arxiv.org "Holographic principle" Bousso covariant entropy bound Hilbert space dimension bound limitations infinite Fock space lightsheets
site:arxiv.org "Bernoulli decompositions for random variables" Aizenman Germinet Klein Warzel probabilities lemma
site:arxiv.org maximal concentration of sums independent random variables discrete distributions "Rogozin" probability concentration arbitrary atoms 2026
site:arxiv.org "Sperner" "Littlewood" cumulative "middle" largest "binomial coefficients" Erdős union of k antichains theorem
site:arxiv.org quantum holographic bound finite Hilbert space distinguishable states area entropy bound premises 2026
"concentration function" "union of" k intervals Littlewood Offord inequality arbitrary distributions sup sum independent probability disjoint intervals
"concentration function" "k intervals" generalized Erdos probability independent random variables sum concentration union antichain
"Littlewood-Offord" "union of" intervals concentration function k-sperner extremal generalized binomial distribution intervals nonuniform independent weights
site:arxiv.org concentration function after convolution "union of" intervals bound sharp rearrangement interval arbitrary independent anti concentration Bernoulli decomposition theorem
~~~
