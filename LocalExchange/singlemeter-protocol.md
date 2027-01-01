# 77I · Can one meter separate joint deposits from action left at the center?

1 January 2027 UTC · [Source 281b9e83](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/281b9e8337c8e0f66889f0b063406f83ea545af4) · [Plan](../RESEARCH_PLAN.md)

## Smallest claim

Return to [Note 13](../PhaseRouting/FollowUp/deposits.md). Write $x,y$ for nonnegative fractions in the two stored outputs and assume $x+y\le1$. Allow arbitrary remaining action at the center. Independently select **one** of $x,y,x+y$ to read on a trial. Can we witness joint deposits and reject a model in which at most one port receives anything, without knowing the winner, jointly reading both ports or inferring the center? Test a quadratic polarization identity and an inclusion-exclusion score with a ramp near zero. Ask whether a better single-reading design is possible for the calibrated 20% threshold.

## Literature and differences

* [Grangier et al., singles and coincidences, pp. 174–175](https://www.cpt.univ-mrs.fr/~verga/pdfs/Grangier-1986.pdf#page=2), [EPL](https://doi.org/10.1209/0295-5075/1/4/004). [Liu et al., abstract](https://pubmed.ncbi.nlm.nih.gov/33514246/), [RSI](https://doi.org/10.1063/5.0038035), measures antibunching with a single detector. These are photon events. Here a linear analog meter adds already deposited actions. Simultaneous illumination need not produce two threshold clicks.
* [On the identification of joint distributions using marginals and aggregates](https://doi.org/10.1016/j.econlet.2020.109431), Economics Letters, abstract only. [Discrete tomography, Thm. 1, after Hajdu and Tijdeman](https://arxiv.org/pdf/2010.07862#page=6), [DAM](https://doi.org/10.1016/j.dam.2021.03.008), covers the exact obstruction to reconstructing a joint table from a few projections. Inclusion-exclusion, quadratic polarization and least favorable distributions are standard. The intended contribution is the specific bounded contrast and robustness comparison for these readings. No priority claim from this search.
* [77H](halfarray.md) uses a single random group but cannot rule out a center and one output alone. [37O](../OpticalStates/joint.md) detects shared increments via perfect silence under additional splitting assumptions. Study ordinary trial-level overlap even with unresolved silence.

## Registered comparison

Null $xy=0$ on every trial. Alternative has at least $\beta=3853/8192$ of all trials with both $x,y\ge .20$, the certified 70/30 floor at $T=32$ from [the original enclosure](../PhaseRouting/FollowUp/certified.csv). Remaining trials arbitrary, with no postselection or renormalization. Seek a sharp worst-case **mean separation** for a single randomized measurement and one score in $[0,1]$. First require the mean to be identical on every null, then try removing that requirement. Compare the same premises. Try discrete linear programs, an inaccessible joint threshold rate, missing arms, a hidden center and loss in a total. Test a fixed analog unit interval with at most .01 combined score bias, .001 joint calibration risk, 500 independent launches, .001 one-sided sampling risk and .95 power. Other choices diagnostic. Keep every attempt.

Recompute conditional means at several sweep speeds from an independent propagation at short times. Compare with the stored joint table in a separate regression. Refine integration, input sampling and resource optimization separately. Target $10^{-5}$ agreement on short sweeps and $10^{-7}$ on finite optimizations. Seed 77009.

## Search log

~~~text
one detector multiplexed correlation sum of intensities measuring cross term E[XY] nonnegative random variables without joint samples polarization identity
bounds on simultaneous positive probability nonnegative X Y marginal distributions and distribution of sum intersection truncation stop loss actuarial inequality
coincidence anticorrelation beam splitter one threshold detector optical multiplexing randomized readout only single detector marginal sum HBT anti bunching
nonnegative additive functional equation polarization unbiased estimator optimal bounded range sum square minimax randomized experiment inverse propensity scoring
one random query estimate joint success from OR x y minimum variance unbiased randomized response three measurement
dependence detection Bernoulli factory probability AND observing only OR and marginals Frechet class sum distribution disjoint support
joint distribution of two variables from marginals and distribution of sum uniqueness Kellerer optimal bounds fixed total aggregation risks
single photodetector measuring g2 using delay single-photon anti bunching time multiplexing Hanbury Brown Twiss
"On the identification of joint distributions using marginals and aggregates" DOI
"Observation of photon antibunching with only one" Optics express doi
Ramachandran identify bivariate distribution sum marginals non unique three directions discrete tomography switching component row column diagonal
site:arxiv.org probability joint distributions marginals sums finite tomography switching components horizontal vertical diagonal invisible
site:arxiv.org probability mass zero positive marginals sum stop-loss interaction concave subadditive distortion measures stop loss copulas
"Fréchet" sum fixed marginal probability mass optimal transport dual bounds sums probability risk aggregation Puccetti
single-pixel random total intensity sum square measurements estimating intensity correlations variance polarization identity direct unbiased experiment design
hypothesis testing convex sets of distributions minimax total variation least favorable pair Le Cam theorem robust composite hypotheses
site:arxiv.org tomography switching component Hajdu Tijdeman zero line sums ghost polynomial directions
site:arxiv.org sums and marginals nonunique joint distribution subspace discrete tomography distributions X Y X+Y
sum of probabilities inclusion exclusion single detector anticoincidence blocked arms single photon pdf grangier anticorrelation
~~~
