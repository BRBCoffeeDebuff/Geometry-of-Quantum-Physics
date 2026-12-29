# 34Z · Can a path meter actually report a partial choice?

29 December 2026 UTC · [Source 9717068](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/97170689f66b1f17a2121fb92a6b8728d9053ed4)

**Question.** Start with a fixed record law on each definite path. Given a prior on paths, the current shares claimed by the model must now be ordinary conditional probabilities of a later accurate path reading given the full current record. The path is undisturbed on each definite input and the combined record has the usual mixture rule. No demand on phases. Require only that the covariance of these forecasts commute with all groupings at fixed time. Does that still allow the partly updated histories of 34Y? How few binary calibrations can constrain the answer? Examine approximate agreement and missing report fields.

## Related results checked first

* [Bauer, Benoist and Bernard §3 p. 7](https://arxiv.org/pdf/1206.6045#page=7) give the Bayesian recursion for quantum nondemolition measurements. [26R](../Fields/chords-proof.md) already explains the complete classical record law from agreement of mixtures and certain final labels. [Nagaoka, Theorems 7.2–7.3](https://arxiv.org/pdf/2310.13237#page=17) fixes the covariance form under surjections. Take all three as prior inputs.
* [Polyanskiy and Wu, Propositions 14–15, Eqs. 62–64](https://arxiv.org/pdf/1508.06025#page=18) interpret a contraction coefficient as comparison with an erasure channel. [Makur and Polyanskiy, Theorem 1, proof pp. 13–14](https://arxiv.org/pdf/1609.06877#page=13) characterize the less noisy order using chi-squared divergence. [Raginsky, Theorem 1 and §II](https://maxim.ece.illinois.edu/pubs/raginsky_ISIT16.pdf) gives binary comparison by the distribution of conditional probabilities. Treat all-prior information comparisons and experiment equivalence as established background. Order or a supremum over priors alone differs from equality of residual uncertainty at selected priors.
* Searched information ordering, statistical geometry, Bayesian risk, noisy and erasing channels, filters and repeated measurement, using papers, citation links, a thesis and preprint versions. The exact finite check and its usefulness for the two-draw control remain the question here. No claim of novelty. No comprehensive forward citation index.

## Frozen comparison

Compare a calibrated meter that reveals the path half the time and says nothing the rest, with a symmetric noisy report that is wrong with probability $(1-1/\sqrt2)/2$. Both are conventional classical channels implementable by a diagonal quantum meter. Compare their residual mean squared error for predicting the true path bit, divided by $x(1-x)$ for prior $x$. The primary contrast is the mean of this ratio at .1 and .9 minus its value at .5. Require separate calibration of the forecasts. Use bounded squared losses on independent held-out trials with equal allocation to the three settings, .01 total normalized bias in the contrast, .01 directional risk per law. No unrecorded exclusions.

Check exact posterior laws including the previous two-draw update, asymmetric likelihoods, censoring, an uninformative meter, perfect records, three or more paths and nearly exclusive reports. Independently calculate risks by explicit truth tables and a geometric expression within $10^{-11}$. Search for a counterexample to any claim based on too few priors and for a stability bound. The examples are simulations. Measure classical calibration reports and the final label, without presuming access to the hidden shares.

## Search ledger

~~~text
n7938  erasure channel equality contraction coefficient all priors chi squared divergence strong data processing equality erasure channel characterization less noisy
n7939  Blackwell experiment equivalence erasure channel posterior variance proportional prior variance all priors Bayes risk characterization erasure maximal correlation binary symmetric
n7940  minimum mean square error binary input channels constant ratio input variance erasure channels posterior probability variance contraction unique mutual information strong data processing
n7941  information theory Fisher information contraction channel constant sufficient statistic erasure characterization binary case symmetric channels BEC extremal chi squared
n7942  quantum measurement nondemolition Bayesian posterior odds coherence prior invariant efficiency erasure only all states weak measurement posterior variance discrimination
n7943  Bayes linear perception realistic information posterior mean probability redistribution martingale all priors experiment erasure garbling conditional variance contraction
n7944  Fisher metric constant homothetic Markov kernel simplex embeddings erasure characterization pullback stochastic maps conformal Fisher geometry
n7945  site:arxiv.org contraction equality erasure channel all input distributions strong data processing inequalities χ² contraction characterization erasure channels Blackwell
n7946  site:arxiv.org erasure channel equality strong data processing maximal correlation all distributions proportional mutual information if and only if less noisy
n7947  site:arxiv.org erasure binary channel variance reduced posterior mmse coefficient chi-square channel Blackwell information reveal or nothing
n7948  site:arxiv.org statistical morphisms experiments erasure constant contraction Fisher metric simplex conformal isometric embedding Markov kernel preserves angles Fisher Rao
n7949  site:arxiv.org erasure channel Blackwell equivalent more capable mutual information function all priors determines channel BISO posterior reconstruction curvature
n7950  site:arxiv.org posterior measurement variance weak nondemolition Bayesian channels constant measurement efficiency Fisher information erasure measurement unambiguous
n7951  site:arxiv.org coarse graining projective measurement instruments aggregation posterior states consistency all priors diagonal commuting Bayesian quantum jumps measurement
n7952  site:arxiv.org linear maximal correlation binary inputs posterior variance conditional Bayes risk mutual information curvature derivatives erasure equality
n7953  site:arxiv.org channel characterized by mutual information function input entropy erasure Blackwell symmetric posterior measure equal all input distribution equivalence
n7954  "erasure channel" "maximal correlation" every input distribution constant characterization chi squared reverse strongly less noisy erasure channel ratio Fisher divergence less noisy equivalence
n7955  channels equivalent mutual information function everywhere identical Blackwell equivalent permutations posterior measure binary channel less noisy equivalence injectivity decomposable
n7956  "erasure channel" "constant" contraction all priors Fisher metric divergence χ2 relative entropy similarity characterize c sufficient statistics
n7957  site:arxiv.org zero or one posterior generalized erasure channel binary minimum mean square error posterior reliability auxiliary channels chi squared mutual information posterior variance
n7958  site:arxiv.org measurement theory Bayesian inference finite quantum non demolition repeated indirect measurement Bauer Bernard martingale posterior probability equation Bayes rule
n7959  site:arxiv.org posterior distribution priors Blackwell probability informativeness curvature value of experiment channel common prior all priors erasure
n7960  site:arxiv.org equivalence channels identical mutual information functions Blackwell measures posterior input distribution characterizes equivalence channels Shannon reveal erasure
n7961  site:arxiv.org information geometry unique stochastic channels scale Fisher metric statistically conformal Markov maps simplex pullback homothety statistics Chentsov isometric
n7962  site:arxiv.org Makur less noisy preorder chi squared divergence characterization channel equivalence Fisher information PSD theorem comparison channels
n7963  site:arxiv.org "less noisy" "Blackwell" equivalent symmetric KL channel order all priors comparison equivalent channel chi squared closure zonotope
n7964  site:arxiv.org "erasure channel" "chi-squared" less noisy equality binary input all priors correlation Hessian mutual information kernels
n7965  site:arxiv.org Fisher information channels uniform contraction every direction equivalent erasure channel statistical experiment chi squared comparisons
n7966  site:arxiv.org quantum trajectories detection theory Bayesian posterior weak information nondemolition prior independence erasure only informative reports invariant partial knowledge simplex refinement
~~~
