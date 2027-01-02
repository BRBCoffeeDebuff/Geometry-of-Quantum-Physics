# 82D · Can one reference splitter determine the laws at other angles?

1 January 2027 UTC · [Source 9b4cbd31](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9b4cbd31161549eba5183e44c48eaa342981ec86) · [Plan](../RESEARCH_PLAN.md)

## Literature and minimal extension

Take the reference transmission of [82C](oneturntwice.md). For any target intensity fraction $x$ compare a direct path to the corresponding output after placing the reference **before** another splitter. If $x>1/2$, collect both unselected portions additively instead. The comparison is in distribution. Conditional on the reference transmission, the second splitter should act like a fresh one given that amount. Avoid assuming that the new splitter already outputs integer amounts, a correct mean, a noise law or even a continuous dependence on the angle.

* Conventional answer and search backward, [Yu, Def. 1, Eqs. (1)–(2)](https://arxiv.org/pdf/0810.5203#page=1), [published](https://doi.org/10.1109/TIT.2009.2032727). Thinning composes and commutes with convolution. [81Z](stillcurve.md) covers the forward count generating function. We want a converse and its error for a single reference.
* Compare [Saunders, Theorem 4](https://arxiv.org/pdf/quant-ph/0211138#page=7), manuscript version, and [DeBrota et al., §IV](https://arxiv.org/pdf/2012.14397#page=7), [published](https://doi.org/10.1103/PhysRevA.104.022207). These motivate comparing operationally equivalent descriptions. Their operational and probabilistic premises differ from an additive incident quantity, a reusable scalar meter and tests of a path through a reference splitter.
* [Akiyama, Kaneko and Kim, Theorem 3.2](https://arxiv.org/pdf/1905.03961#page=4), [published](https://doi.org/10.1017/etds.2019.46), covers eventual periodicity for their piecewise affine maps in a Pisot base. The algebraic conjugate method is prior mathematics. We give the short direct proof for our specific two-branch map without invoking general invariant-density assumptions. See also [Kala and Vávra, opening and Theorem 1.1](https://arxiv.org/pdf/1709.04143#page=1), [published](https://doi.org/10.1007/s00605-017-1151-x), for the wider representation problem.
* Coupling and the contraction principle are standard. Another route through independent parallel outputs would assume simultaneous independent responses. First attempt to avoid those extra assumptions by putting the reference before the target.

Searched optical trees, branching recursions, thinning, metric stability, operational probability derivations and signed base expansions. Looked at indexed earlier references and recent related work, with incomplete publisher access. No priority claim.

## Checks

Use the larger share $q=(\sqrt5-1)/2$. Try the recursion $x\mapsto\min(x,1-x)/q$ with a complementary output if needed. Establish a bound for mean absolute transport error divided by input action and a finite-depth remainder without interpolating untested angles. Try a finite closed cycle for a half and an exact orbit for 70/30. Hold out thirds and rational tenths. Check the deterministic wave and packet solutions. Use iteration from deliberately wrong initial responses, an independent finite linear system and a conventional binomial calculation. Require agreement within $10^{-9}$. Test a distorted angle, whole-pulse allocation, a broken conditional reuse control and sensitivity to residuals.

Primary comparison at total two units and direct fraction 1/2. Take the probability of **both** units in the output, compared to placing the known reference before the target at $1/(2q)$. Alternative has an all-or-nothing target at these settings with the correct mean and a conventional reference. Allow independent calibration bounds of 0.01 absolute per rate, 1% false rejection and 1% miss by a two-sample bounded difference. Reserve other settings for controls. Include a practical cost for certifying the entire law.

## Search log

~~~text
site:arxiv.org "binomial thinning" "convolution" thinning operator commutes with convolution random variables Poisson multinomial distributions
site:arxiv.org smoothing transform fixed point divide and conquer recursions probability distributions binomial splitting contraction method Zolotarev metric
site:arxiv.org "Bernstein" "convolution" splitting identity binomial splitting characterization convolution operator count distributions binomial family convolution powers
site:arxiv.org quantum optics photon number detector cascaded multiplexed multiport beam splitters independent individual ports multinomial conditional binomial photon numbers mode interference coarse graining
site:arxiv.org "binomial" "beam splitter" multiport arbitrary passive linear optical interferometers Fock one input multinomial output occupations multinomial distribution
site:arxiv.org quantum channel attenuator covariance beam splitter commutation relation passive interferometers Gaussian channels tensor product central limit theorem independence stability quantum convolution
site:arxiv.org "smoothing transformation" fixed point contraction method integer valued divide and conquer random variables branching allocation probability distributions Roesler
site:arxiv.org "binomial splitting" "total variation" stability approximate equations thinning Poisson characterization multinomial laws independent convolution
site:arxiv.org statistical comparison quantum measurement independent copies binomial correlated noise averaging exchangeable quantum channels passive split tests
site:arxiv.org "convolution" direct sums binomial thinning additive counting processes thinning operator characterization Markov transition commuting probability generating function
site:arxiv.org "multinomial" "photons" single occupied input mode output probabilities passive multinomial distribution Fock splitter Tichy
site:arxiv.org "multinomial" "single input" photons multiport output ports statistics photon number splitter multiplexed on-off detectors
site:arxiv.org divide and conquer "contraction method" Roesler Neininger recursion random index smaller sizes random toll number leaves branching
site:arxiv.org "thinning" characterization identity binomial convolutions thinning operators discrete random variables thinning independent sums
site:arxiv.org branching property Markov processes discrete branching property convolution initial individuals independent Bienayme Galton Watson
site:arxiv.org "branching property" branching processes sum of independent copies convolution probability generating function Markov chains
site:arxiv.org "multinomial" "beam splitters" "single input" Fock state distribution counts optical modes lossless coherent splitter
site:arxiv.org "thinning" fixed point distribution convolution two independent variables probability generating function stability total variation bound
site:arxiv.org "tensorization" "total variation" coupling bound product measures maximal coupling discrete
site:arxiv.org memory beam splitter bosonic channels interference independent receiver photoelectric detection measurement channels splitting unitaries
site:arxiv.org Born rule derivation probability multiplication beam splitter cascade additive probability one parameter splitting amplitude transmission product functional equation
site:arxiv.org "Born rule" "beam splitters" "functional equation" probabilities sequential attenuation symmetry derivation
site:arxiv.org "Born's rule" splitting branching probabilities multiplicativity direct derivation probability complementary scaling paths
site:arxiv.org iterative functional equation contraction self affine interval overlapping maps de Rham distribution function uniqueness contraction
site:arxiv.org "Born rule" "beam splitters" Terno Gleason derivation multiple reflection successive identical splitters
site:arxiv.org "transmittance" "Born rule" optical probabilistic length derivation one photon splitter equal amplitudes Deutsch functional equations
site:arxiv.org thinning "Wasserstein" binomial contraction operator random variables count process thinning probability distributions discrete coupling
site:arxiv.org Wasserstein contraction pure death process binomial semigroup coupling count distribution contraction Wasserstein one
site:arxiv.org characterization thinning "reflection" complementary counts thinning stability probability distributions binomial duality one parameter
site:arxiv.org binomial thinning point processes "Wasserstein" stability quantitative contraction thinning Tor Lindvall discrete distributions
site:arxiv.org "Pisot" eventual periodicity beta expansion golden ratio Schmidt conjugate piecewise linear slope negative tent map
site:arxiv.org "tent map" "Pisot" periodicity rational points Galois conjugate periodic orbit signed beta expansion
site:arxiv.org "generalized" beta transformation "Pisot" periodicity Q beta signed slopes Gora tent maps
site:arxiv.org "golden ratio" Bernoulli factory simulate coin probability rational finite automaton split Bernoulli random coin Knuth Yao interval
site:arxiv.org "golden ratio" "Born rule" iteration functional equation attenuation beam splitter cascades invariance detector probability
site:arxiv.org "Pisot" finite state automata coin simulated thinning probability rational generalized beta transformation Schmidt Ito Tiozio
~~~
