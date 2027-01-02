# 90V · Can different counters still test the two incoming fields?

2 January 2027 UTC · [Source 70086c5b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/70086c5b36873b679be2d1114bf3b3b8931b0b3f) · [Plan](../RESEARCH_PLAN.md)

## Target

Keep the two unknown incident fields of [90U](onefilter.md) but allow unequal **fixed** monotone detection curves. Alternate which arm is attenuated and which counter sees the difference exit. Compare dim singles, direct coincidences and difference counts. Ask what happens if the two response curves fluctuate in concert. Explicitly compare to a simpler anticorrelation test with a guaranteed unused input.

## Prior work and boundary

* [Bohmann et al., Eq. (4)](https://arxiv.org/pdf/1905.12645#page=2) give the positive association argument for monotone responses to a single split input. [Sekatski et al., manuscript, Eqs. (1)–(3)](https://arxiv.org/pdf/2112.11370#page=2) instead specify the on/off POVM to benchmark photon-number weight from the four probabilities. [90C](quarterflags.md) already bounds two-phase coincidences by dim singles for distinct steady curves. [90D](taggedcontrol.md) tolerates a shared monotone joint law in a different two-photon test. We need a correction for uncontrolled relative arm strength through one difference mode with a single-photon input.
* During screening I considered complementary random thresholds and the corresponding many-counter efficiency limit. Both are already proved in [30N](../Absorption/locality-proof.md), and [66W](watchedtap.md) covers arbitrary passive two-counter optics. Use this as a failure case. [Pairwise counter-monotonicity, journal record](https://www.sciencedirect.com/science/article/pii/S0167668723000446) is neighboring dependence theory. No claim of priority. Search limited to indexed literature and public manuscripts.

## Comparison

Use independent allocations to $(tE,L),(E,tL)$ and the difference at each counter with the unused output dumped, $t=.16$. Count singles inclusively. Fix both detector responses across trials, independent given arbitrary paired fields. Challenge this with conditional correlations and with dissimilar fixed curves. Calibrate all power transfers independently. Use [90U](onefilter.md)'s photon-number mixture and background with first and second efficiencies .8 and .75, difference probability .001, plus .01 and reduced purity as held-out stresses. Include the missed-event budget. All four patterns are observations. Use one-sided simultaneous exact binomial limits on six rates with total risk .005 and reject only with a gap exceeding .0002, 200000 triggers per setting. Require independent trials for this forecast and rule. Test a minimum of 1000 random wave ensembles, a counterexample and exact table calculations against a second event enumeration, tolerance $10^{-8}$. Seed 90022.

## Search log

~~~text
classical random fields two unequal unknown response detectors attenuation swapping attenuator antibunching covariance nonclassicality interference inequalities monotonic detectors unbalanced
site:arxiv.org Bohmann click correlation nonclassical light unbalanced arbitrary splitting efficiencies monotone no click probability classical fields independent detectors positive association
site:arxiv.org unequal efficiencies multiplexing detector independent monotone nonclassicality light single photon classical intensity anticorrelation varying beam splitter correlations 2026
site:arxiv.org interference anticorrelation inequality unequal detectors single photon classical bound transmission filters Chebyshev single photon states unbalanced beam splitter
classical single photon quantum optics model anticorrelated thresholds complementary thresholds U 1-U Born rule two detectors classical waves Kochen Specker detector efficiencies anticorrelation
classical random thresholds single photon Born probabilities detector shared hidden variable arbitrary passive optical networks multiport threshold anticoincidence model
probability risk aggregation coupling uniform random variables minimizing maximum pair sum two smallest sum order statistics exchangeable negative dependence uniform pairwise countermonotonicity exclusive events
classical detectors efficiency contextuality threshold model simulation generalized quantum measurement 2/d Kochen Specker anticorrelated clicks
~~~
