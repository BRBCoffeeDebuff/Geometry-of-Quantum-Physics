# 82C · Can an equal-path comparison determine both the step and destination law?

1 January 2027 UTC · [Source c3643adf](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/c3643adf48e59a9c404f478a0d1d0b5d5edb6049) · [Plan](../RESEARCH_PLAN.md)

## Screen and comparator

A single lossless setting is used twice. If the transmitted fraction is $q$ and the diverted fraction $p=1-q$, $q^2=p$ makes the directly diverted output and the twice transmitted output equal in intensity. Compare **only their marginal laws**, separately for every accessible sharp amount. Use an arbitrary reusable scalar stochastic response conserving action, with the same law conditional on the transmitted amount on the second use. No integer levels, binomial mean, exact variance coefficient, infinitely fine spatial refinement or particle labels as assumptions. Test a noise restriction that variance divided by incoming amount cannot increase with amount. Try to prove a deterministic versus packet dichotomy. Identify what the restriction already assumes about weak preparations.

* [35J](../OutcomeGeometry/portion.md) uses this fraction for two empty-port probabilities under independent placements. [73U](splitdepth.md) derives amount constraints from a fixed conditional fluctuation rule over a binary tree, leaving the assignment law undetermined. Here the preparation set has to be closed under possible outputs and the repeated response has to forget the previous path.
* [Yu, Definition 1 and Eq. (1)](https://arxiv.org/pdf/0810.5203#page=1), [published](https://doi.org/10.1109/TIT.2009.2032727), gives the binomial thinning operation and multiplicative composition law. For a sharp integer optical input and a vacuum second port the usual passive splitter gives exactly this law. The linear classical comparator sends deterministic proportions. The inverse question starts from neither model.
* [Gnedin and Pitman, Proposition 3.1](https://arxiv.org/pdf/math/0307307#page=4), [published](https://doi.org/10.1214/009117904000000513), give a product over conditional decrements for regenerative count compositions. [Valiquette et al., §2.1](https://arxiv.org/pdf/2404.19528#page=6), [published](https://www.sciencedirect.com/science/article/pii/S0047259X25001022), model conditional splitting through a tree with specified count kernels. Neither of those constructions supplies this inverse criterion for real initial amounts.

Searched prior notes, branching kernels, nonlinear iteration, thinning, Fano factors and cascaded optical devices, including indexed follow-up work. The deterministic Fibonacci recurrence, total variance identity, and forward binomial thinning are elementary. No priority inference for the combination. Coverage limited to open texts and indexed references.

## Registered checks

First test the first two moments by conditioning on the transmitted amount. Then seek a well-founded induction over possible sizes and higher factorial moments using only the two marginal laws. Drop the noise ordering, permit arbitrarily small inputs and let the second device learn the previous total as separate controls. Preserve a deterministic comparator. Distinguish a conditional theorem from identification of a universal unit.

For integer inputs through ten compare an independent nonlinear search for the integer-level kernel to conventional counts and direct matrix rotation. Check the reciprocal identity on raw probabilities to $10^{-9}$. Use records that match the first two moments but miss on the third or a higher one. Prespecify a three-unit alternative with the small-arm binomial probabilities changed by $0.025(-1,3,-3,1)$ in order of zero through three, keeping lower levels conventional. Use the probability of three units at the two equal-intensity exits as one paired test, 1% false rejection and 99% power where feasible. Check a whole-pulse router, a hidden-tag receiver and a mixture of unequal indivisible pieces. Hold out higher levels and assess whether the assumptions are simpler than the direct binomial model.

## Search log

~~~text
"binomial" "characterization" conditional distribution splitting exchangeability conditional binomial thinning invariance cascaded multinomial distributions coefficients
"binomial distribution" characterization "exchangeability" split "conditional" thinning exchangeable weighted sums Rao splitting identity Lukacs
"characterization of the multinomial distribution" conditional distributions given total exchangeable conditional binomial transition probabilities independence count variables
site:arxiv.org "multinomial" "characterization" Markov branching exchangeability binary conditional split multinomial allocations conditional independence tree neutrality characterization
site:arxiv.org "regenerative compositions" exchangeable size-biased ordering characterization decrement matrices binomial splitting distributions
site:arxiv.org "binomial thinning" characterization semigroup pure death process thinning operators probability generating functions input distributions
site:arxiv.org "binomial" conditional distribution characterization splitting two removals exchangeable neutral distributions Dirichlet multinomial
site:arxiv.org "beam splitter" "golden ratio" binomial photon statistics equal outputs cascaded splitters loss photon counts vacuum port multinomial
site:arxiv.org "beam splitters" "equal" cascaded transmittance same ratio photon statistics conditional law multinomial number resolving detection self test
site:arxiv.org "golden ratio" "binomial" cascade branching probability characterization division independent trials self similar split
site:arxiv.org "conditional" "splitting distributions" nested tree generalized Dirichlet multinomial exchangeable tree Markov branching counts aggregation
site:arxiv.org "multinomial" "tree" allocation conditional independence of counts tree shape invariance equal cell probabilities hierarchical splitting Dirichlet characterization
"multivariate" "tree Pólya splitting" arxiv conditional independence multinomial split tree allocations recursive models
"binomial" "thinning" Markov transition pure death characterization semigroup independent thinning factorial moments law small numbers
site:arxiv.org "Regenerative composition structures" Gnedin Pitman decrement matrix exchangeable binomial coefficients
site:arxiv.org "multinomial" "branching" splitting distribution exchangeability independence conditional tree Pólya
site:arxiv.org "binomial thinning" thinning factorial moments conditional expectation Harremoes Johnson Kontoyiannis thinning law of small numbers
site:arxiv.org "transmittance" loss channel concatenation quantum limited attenuator two loss channels photon number Kraus binomial composition
site:arxiv.org characterization "binomial thinning" transition kernels thinning operation random variables exchangeable thinning semigroup stochastic monotonicity
site:arxiv.org "golden ratio" beam splitter reflectivity transmittance tau squared Hardy interferometers photon networks
site:arxiv.org "Levitov" cascaded quantum beam splitters Markov semigroup pure death characterization Fock probabilities
"characterization" "binomial" "thinning" repeated thinning binomial probabilities characterization thinning operation stochastic process Markov branching
site:arxiv.org "binomial" "variance to mean" characterization by thinning composition fixed points branching operator smoothing binomial
site:arxiv.org "Fibonacci" functional equation iterates f(f(x))=x-f(x) bounded solutions golden mean interval iteration
site:arxiv.org decreasing Fano factor optical attenuator shot noise scaling beam splitter conditional variance quantum intensity excess noise
site:arxiv.org "golden ratio" functional equation Markov transition kernel multiplicative random iterates characterization distribution Fibonacci probability
site:arxiv.org random fragmentation iterative equation conservative splitting variance subadditive fixed point characterization binomial laws recursion random sums
"functional equation" "golden ratio" "f(f(x))" Fibonacci iteration nonnegative solutions half-line
~~~
