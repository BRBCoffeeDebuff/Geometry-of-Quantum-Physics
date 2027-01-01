# 82A · Can one extra weight replace a full family of rare-event tests?

1 January 2027 UTC · [Source 1766ecf2](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/1766ecf282ea859bbddbfdaba9f23cce04a49a16) · [Plan](../RESEARCH_PLAN.md)

## Screen

Use a row of interchangeable light regions whose sums agree under arbitrary refinement, including joint interchangeability separately inside different launches. Unlike [81Z](stillcurve.md) allow dependence of incident profiles across launches. Measure two local currents with finite inventory. At a known asymmetric fraction infer a candidate scale from noise per mean. Ask whether one real exponential measurement on the smaller side can then force a common unit and its allocation law. Try to bound the error in finite blocks without assuming a particular meter.

* [Kallenberg, 1973, canonical representation](https://doi.org/10.1007/BF00736005), [later exposition, Def. 3.2 and display following](https://chaumont.pages.math.cnrs.fr/rpdfiles/cu2.pdf), and [35K](../OutcomeGeometry/refine-proof.md) cover interchangeable increments and the uniform placement representation. Use the finite nonnegative case. Also compare [Bertoin and Miermont, bridge representation in the discussion on p. 9](https://arxiv.org/pdf/math/0502220#page=9). The spatial mixture step is prior mathematics. We will give the direct sampling argument for the joint version.
* [73T](threeenergies.md) already gets the common weight by two power sums from **three** outputs. [35K](../OutcomeGeometry/refine.md) uses four channels and exact emptiness. Those tests presume direct readings. The new question is about two arms and arbitrary bounded storage, without estimating a third derivative of a growing block total.
* [Schlemm, Eq. (1.1) and Theorem 1.1](https://arxiv.org/pdf/1405.4496#page=1), [published](https://doi.org/10.1007/s10959-014-0564-x), on the Kearns–Saul bound for the centered Bernoulli exponential moment. This concerns its sharp quadratic upper envelope. Seek a lower bound on the log moment **per unit of action** as a function of weight. [Komnik and Gogolin, Eqs. (8)–(9)](https://arxiv.org/pdf/cond-mat/0411019#page=3), [published](https://doi.org/10.1103/PhysRevLett.94.216601), give examples where counting statistics do and do not reduce to binomial transport. Their interacting junction need not admit this spatial decomposition.

Searched indexed references and follow-up work on random measures, weighted Bernoulli sums and noise. Access included preprints and records, with no exhaustive coverage of older texts or non-indexed results. No claim of priority.

## Comparison in advance

Test a tangent bound on $f(w)=\log(1-p+p e^{tw})/w$ at the noise scale $b$. Assume an upper bound $B$ on the size of one part. Try $p=1/5$, $B=2$, $b=1$, $t=0.6$ in reciprocal units so $tB<\log((1-p)/p)$. Check strictness with diffuse mass, fixed weights $(1/3,1/3,4/3)$ and a mixture of four halves and one double with the same mean and noise as two units. Include perfect correlations in size across launches. Hold out $p=0.1,0.3$ with tilt rescaled to the ceiling. Compare direct enumeration with log products and a numerical derivative within $10^{-7}$. Break the argument at a symmetric splitter and with a large outlier above the cap.

Estimate the cost in independent blocks for a one-sided 1% test of ordinary two-unit division against the fixed fractional alternative with calibrated step, a known two-unit supply and no storage. Demand a 1% miss bound. Then include bounded storage, distinguish numerical from sampling errors and report whether the exponential measurement is worth trying.

## Search log

~~~text
"exchangeable random measures" Kallenberg representation uniform jumps random weights uniform locations symmetric random measures independent allocation
site:arxiv.org Kallenberg "exchangeable increments" processes canonical representation uniform jumps bridge weights positive drift
site:arxiv.org random bridges "exchangeable increments" Kallenberg atoms uniform distribution drift subordinator paintbox
site:arxiv.org "paintbox" "Bernoulli" mass partition sums independent weights size biased selection moments characterization structural distribution Kingman
site:arxiv.org weighted sums "Bernoulli" "convexity" moment generating function third derivative logarithm sharp inequalities weights Jensen Kearns Saul
site:arxiv.org "weighted sums" "Bernoulli" moment generating function log Laplace transform sharp bounds Jensen equal weights extremal fixed sum and variance
site:arxiv.org "weighted Bernoulli" equal weights "majorization" moment generating function optimal Bernoulli tail bounds weighted sums fixed variance
site:arxiv.org "log moment generating function" convexity entropic risks independent trials third cumulant monotone convex Bernoulli sums
site:arxiv.org shot noise higher cumulants photon statistics charge mixture third moment current identical charges inference zero frequency beam splitter
site:arxiv.org "effective charge" noise "third cumulant" partition noise binomial fractional Hall full counting statistics
site:arxiv.org "random measures" weighted jumps characterization quantum probability energy photon arrival detector independent thinning weighted sums cumulants
site:arxiv.org "Kallenberg" paintbox theorem exchangeable random measure finite random atoms independent uniform part sampling representation theorem
site:arxiv.org weighted Bernoulli sums sharp bound variance third moment Pinelis Bennett Poisson mgf positively skewed inequalities
site:arxiv.org concentration weighted iid Bernoulli sums "equal weights" lower bounds exponential moments variance Poisson binomial
site:arxiv.org "Kearns–Saul" extension 2024 2025 log Laplace Bernoulli optimal sub Gaussian parameter
site:arxiv.org "Bernoulli" "size-biased" effective sample size weighted moments random sums characterizations sharp moment inequality effective charge
site:arxiv.org "Bernoulli" "exchangeable increments" sampling consistent bridges random measures coagulation fragmentation Bertoin jumps
site:arxiv.org photon noise beam splitter effective charge detection moment generating function inverse problem equal atoms
site:arxiv.org random sums concentration upper tail Laplace transform weights fixed moments Jensen Gegenbauer convex order sub-Gaussian for Bernoulli experiments
site:arxiv.org exchangeable increments canonical representation Kallenberg theorem symmetric positive measures finite variation drift sum jumps Chaumont
~~~
