# 45K · How much information must two local absorbers share?

30 December 2026 UTC · [Source ceb19b0](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ceb19b0593189654f85a92fa3471dd315c589c92) · [Plan](../RESEARCH_PLAN.md)

## What is already known

* [32A](../Receivers/pair-proof.md), [35Q](../OutcomeGeometry/quiet-proof.md) and [36H](clock-proof.md) already cover exponential silence from independent subdivision or mixing. [30N](../Absorption/locality-proof.md) constructs complementary thresholds for two stations. [35I](../OutcomeGeometry/divide-proof.md) covers arbitrary subdivision, and [45J](swapped-proof.md) explains why an invariant blank alone cannot establish exclusion from a fixed marginal sum. Move to the **price** of allowing correlated local inputs.
* [Grangier, Roger and Aspect, Eq. (7), Fig. 2](https://doi.org/10.1209/0295-5075/1/4/004), [Sperling et al., Eqs. (1)–(4)](https://doi.org/10.1103/PhysRevLett.118.163602) and [Bohmann et al., Eq. (4)](https://doi.org/10.1103/PhysRevResearch.1.033178) are prior on optical anticorrelation, mixtures and the role of local response assumptions. [Later benchmark](https://doi.org/10.22331/q-2022-12-13-875), Eqs. (1)–(2), and [39H](pairs-protocol.md) treat source identification or randomized receivers. Here two identified receivers may have unrelated, nonmonotone responses. No source certification is promised.
* The closest mathematical result is Butucea, Delmas, Dutfoy and Fischer, [Bernoulli 24, 115–155 (2018)](https://doi.org/10.3150/16-BEJ868), [preprint Theorem 5.4, also stated on p. 3](https://arxiv.org/pdf/1509.02019#page=3), maximum entropy of ordered variables with fixed marginals. Compare [Di Marino and Louet, Theorem 5.1](https://doi.org/10.1137/17M1123523). For **monotone uniform thresholds** the support constraint after reflecting one coordinate is of this form. This optimization is prior. Check the missing reduction for arbitrary local responses, finite settings and noisy observations. A mutual information budget on two local records differs from [44L](bias.md), where the source knows a direction, and from entropy of a common random seed.
* Searched detector theory, stochastic order, entropy, noninteractive simulation, anticorrelation and later citations. Some full text available only as preprints, other hits by abstract or excerpt. No priority claim.

## Fixed tests

Take two scaled copies of a fixed boundary history, transmitted powers $x,y\ge0,\ x+y\le1$, the rest lost to a dump. The local fractions are chosen independently of the pair of pre-existing local records. Each side may depend only on its own fraction and its own record with fresh private coins. No hidden message in timing, dump or phase about the other fraction. Ask for the smallest mutual information of the records that simulates the unconditional single-photon table with efficiencies $\eta$ on both sides and no backgrounds. Compare with independent local binary decisions, coherent light and a correlated threshold simulation.

1. Allow every passive pair, then the finite grid $x=j/M,y=k/M$. Try to remove monotonicity. Audit perfect efficiency, weak efficiency, rejected light, use of just full splits and dependence on the source. Test whether the assumptions separate a fixed energy history from a correlated source. Give a finite lower bound robust to background and multiphoton events. Treat the agreement of the entire ideal table as a target, never a measurement of the unobserved records.
2. Verify a constructive simulation and a distinct entropy optimization, $M=2,4,8$, then hold out 16 and 64, $\eta=.5,.8,.95,1$. Target numerical agreement $10^{-8}$ where well conditioned. Independently sample a fixed set, distinguish Monte Carlo from grid error and break the local assumption deliberately.
3. Primary design uses $M=4$, $\eta=.8$, at least .99 one photon with residual trials modeled as pairs in the same mode, dark probability .0002 per detector. Estimate every relevant single and double with one-sided family risk .01 and account for .001 aggregate bias per probability. Try to rule out at most .25 bit of mutual information under the model. Report if the budgets or the method prevent this, including any weaker bound. Use all launches and record every failure.

## Queries

~~~text
1 site:arxiv.org click anticorrelation beam splitter arbitrary detector responses nonclassicality no click probability Chebyshev inequalities unbalanced efficiency difference detector independent
2 site:arxiv.org click statistics nonidentical detector responses classical light quantum multinomial detectors covariance no click correlation general response mismatch
3 site:arxiv.org classical fields no click probabilities at balanced beamsplitter anticorrelation different detectors single photon conditional independence detector threshold classical wave
4 site:arxiv.org photodetection exponent law no click nonlinear function beam splitter invariance complementary intensity independent threshold clicks classical power anticorrelation
5 Photodetection nonclassicality arbitrary detectors classical waves photon anticorrelation beam splitter click probability balanced joint detector difference variance sharp bounds
6 site:arxiv.org characterization coherent states beam splitter factorization output photon-number distributions independent photocounts loss detector no click Cauchy
7 site:arxiv.org no-click multiplexed unbalanced quantumness variable detector response covariance sub poisson binomial parameters
8 site:arxiv.org correlated source equal split photocounts classical detector identical responses click covariance unequal response quantitative mismatch HBT classical bound 2025 2026
9 site:arxiv.org splitter threshold detection no coincidence correlation mismatch conditional click probabilities classical bounds visibility norm statistics classical mixtures
10 maximum entropy copula uniform marginals support triangle x+y greater than constant doubly stochastic density entropy minimizer band Sinkhorn truncated triangle
11 maximum entropy copula order statistics uniform marginals shifted stochastic order two variables minimum mutual information exponential support x<y order statistics
12 site:arxiv.org maximum entropy distribution order statistics given marginals Butucea Delmas Dutfoy copula ordered density formula theorem
13 site:arxiv.org minimum information coupling complementary thresholds optical anticorrelation double click shared randomness variable-transmission efficiency local hidden variables
14 !entropy minimization optical anticorrelation coupling uniform marginals stochastic ordering thresholds mutual information two detectors simulation shared randomness no coincidence
15 site:arxiv.org entropic optimal transport monotone couplings one sided support shifted uniforms explicit Sinkhorn stochastic dominance relative entropy ordered marginals
16 site:arxiv.org maximum entropy minimum mutual information triangular support inequalities ordinal copula 2025 2026 distribution order statistics conditional 2 dimensional shift
17 site:arxiv.org shared randomness cost classical simulation beam splitter single photon detection threshold copula anticorrelation variable efficiency imperfect
18 site:arxiv.org minimum mutual information simulate correlations classical shared randomness distributed sampling noninteractive common information countermonotone thresholds monotonicity coupling stochastic order entropy
19 site:arxiv.org ordered marginals explicit minimum entropy coupling entropic regularization real line Sinkhorn forward backward theorem 2026
20 site:arxiv.org secret shared randomness mutually exclusive events disjoint rectangle local correlation no communication sampling minimum mutual information monotone rearrangement Fréchet copula
21 site:arxiv.org classical mutual information cost correlation measures Bell scenarios entropic shared randomness local detector outputs minimal hidden information two inputs order
22 site:arxiv.org single photons beam splitter independent classical detectors classical optical detection coincidence anticorrelation 2025 2026 arbitrary losses quantum Klyshko inequalities
23 "Maximum entropy distribution of order statistics with given marginals" DOI 2018 theorem 5.4 Bernoulli
24 "Maximum entropy distribution of order statistics" citation constraints ordered pair prescribed marginals 2025 entropy 2026
25 site:arxiv.org maximum entropy coupling finite triangular matrix fixed row sums column sums entropy independent structural zero lower staircase Ferrers graph contingency tables
26 site:arxiv.org local randomness correlation simulation two agents lower bound mutual information noninteractive simulation cost maximal correlation probability data processing inequalities
~~~
