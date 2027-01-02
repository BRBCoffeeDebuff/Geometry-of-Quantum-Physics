# 75G · Can timing variation be separated from an imperfect source without an absolute phase reference?

1 January 2027 UTC · [Source 09caf847](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/09caf847ec533bed22d43ed193f5e4257ea133f3) · [Plan](../RESEARCH_PLAN.md)

## Existing results and target

The [75F paired test](pairclock.md) assumes a pure pair and can give a false alarm if the light was already mixed. Introduce an interleaved bypass of the driving pulses after preparation. Test the four possible combinations of two perpendicular local analyzer axes, repeated within each block of two launches. Ask whether comparing block correlations retains the timing information for arbitrary mixed preparations, even with correlations between launches. Keep pulse randomization independent of the prepared block. Also ask whether all stopped output states alone distinguish source from clock.

* [Laing et al., Eqs. (2)–(3) and following discussion](https://arxiv.org/pdf/1003.1050#page=2), [Phys. Rev. A 82, 012304](https://doi.org/10.1103/PhysRevA.82.012304), give precisely the squared planar correlation sum and discuss its smearing under time variation. The planar invariant for independent copies is established prior work. The present question concerns an interleaved ratio with a joint state across two launches.
* [Elben et al., Fig. 1](https://arxiv.org/pdf/1909.01282#page=2), [Phys. Rev. Lett. 124, 010504](https://doi.org/10.1103/PhysRevLett.124.010504), compare preparations by matching random local measurement bases. [Wallman et al., Eq. (4)](https://arxiv.org/pdf/1503.07865), [New J. Phys.](https://doi.org/10.1088/1367-2630/17/11/113020), quantify noise by purity changes. [Schwarz and van Enk, Eqs. (2)–(3)](https://arxiv.org/pdf/1102.4560#page=1), [Phys. Rev. Lett.](https://doi.org/10.1103/PhysRevLett.106.180501), already use overlap to detect drift.
* Searches covered phase variation, rotationally invariant correlations, repeated settings, preparation effects, purity and follow-up papers. Selected full texts, abstracts and index entries only. No priority claim. The target is a clock estimate under stated apparatus controls and its precise failure cases.

## Protocol

Use the two real rotations of [75D](turnschedule.md) with a common uniform Alice angle, and the independent 80/20 timing example of 75F. Compare a bypass measurement on separate fresh blocks, assigning block type independently after source preparation. Take the same local analysis axes within a block and choose each lab's axis uniformly from two perpendicular choices in the rotation plane. Check unequal offsets, zero planar contrast, deliberately correlated preparations and shared timing, and sensitivity to a wrong basis, preparation drift and a nonexchangeable schedule. Analyze both distinguishability from the available readings and distinguishability from complete output states.

Propagate joint density matrices and compare with reduced formulae and explicit product outcomes. Require absolute error below $10^{-9}$ on analytic examples and .006 on 150,000 simulated blocks per check. Include irregular complex inputs withheld from the examples. Use seed 75007. One prospective comparison for independent launches of visibility .75 in an isotropically depolarized Bell preparation. Compare product disagreement in pulse versus bypass for 32,768 independent blocks per setting, allowing .005 systematic probability error per setting and one-sided .001 Hoeffding sampling risk. Keep all launches and times including misses, counted as zero successes. Simulate 20,000 experiments per case. A positive difference rejects stable repeated real rotations with the same preparation and apparatus under the stated error budget. It does not isolate a microscopic cause.

## Search log

~~~text
reference frame independent QKD invariance sum squares two qubit correlations phase drift Laing Zhang temporal fluctuations visibility unknown rotation expressions
singlet two copy local randomized measurement correlation length two qubit visibility two axes reference frame blind local twirl phase average
time varying phase estimation unknown initial imperfect entangled mixed states two parameter noise mitigation SPAM free ratio randomized measurement unitarity benchmarking
correlated noise two copies purity phase fluctuations distinguish measurement noise source independently swap drift entangled qubit correlation
two qubit temperature phase decoherence paired randomized correlation unknown drift initial state correlated two copies reference independent
quantum state purity benchmarking SPAM cancellation randomized measurement phase drift rotations entangled pairs reference pulse visibility relative delay Fourier transfer
swap test comparison clock synchronization correlated sources unknown reference frame independent polarizations rotating entangled photons random phases QKD calibration drift
measurement device independent QKD reference frame misalignment phase fluctuation correlated two copy measurement Bell bases 2026 2025
two photon phase drift summing squared correlations reference frame independent rotation optical alignment pulses dephasing speed  arXiv Laing
two copies phase noise variance decoherence free subspaces measurement coherence shared time bins uncorrelated phase second order interferometry
reference frame independent entanglement detection sum squares correlations orthogonal triads arbitrary local frame random correlations Tran Badziag equation arXiv
phase diffusion time correlations photon visibility visibility ratio Bell measurements two pulse phase drift indistinguishability direct characteristic function RFI
non-independent copies purity measurements randomized common mixed states false correlations scrambling cross-platform quantum devices classical correlations twirl
~~~
