# 34Y · Can sudden changes give an ordinary wave while the choice is made?

29 December 2026 UTC · [Source fc9c6ea](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/fc9c6eab7f7adbb74700dca4165423e177b31477)

At a fixed interruption time give each list of shares a random new list with the same total. Require the grouped law to be the law for the grouped input for every way of combining labels. Preserve empty paths. Require equivalent ensembles of pure input waves to agree on the mean output matrix. First keep relative phases and take a pure wave on each realization. Does that still allow partial selection? Remove phase preservation and grouping separately. Distinguish the unseen history, any side record and the returned wave.

## What was already known

* [Bertoin and Le Gall, introduction pp. 2–3](https://arxiv.org/pdf/math/0506092#page=2) give the finite-rate bridge update $\Delta_i$ in which a randomly sampled type replaces a fraction of the population. This is a grouped population evolution with jumps, without any constraint from wave coherence. Their earlier work on exchangeable bridges is cited there. [Debbasch §3.4](https://doi.org/10.4204/EPTCS.315.10) uses martingale stopping for outcome probabilities. Those arguments and the [preceding diffusion study](diffusion-protocol.md) leave the interrupted readout to specify.
* [Piñol et al., p. 2, trajectory variance and Fig. 2](https://arxiv.org/pdf/2312.03452#page=2) and [the subsequent synthetic protocols §§4–4.1](https://arxiv.org/pdf/2601.19889#page=7) distinguish histories with equal average dynamics. In the latter, projective measurement and random phase flips give the same dephasing. Treat nonuniqueness and this example as established. These works have access to the monitoring scheme. They impose no identical grouped law on random populations. [Simon, Bužek and Gisin Eqs. 1–3](https://arxiv.org/pdf/quant-ph/0102125#page=3) motivate the separate assumption about mixtures.
* Searched population resampling, jump processes, measurement refinement, groupings, stochastic Schrödinger evolution and measurement histories. Selected full texts from arXiv, proceedings for Debbasch, preprint versions elsewhere, plus metadata. I did not find an exact classification under this combination of hypotheses. No priority claim.

## Comparison fixed before the calculation

Use a two-path plus wave. Repeat with the first path split equally into two equivalent labels. Undo the splitter before interfering with the other path. Keep the unused orthogonal output with weight one half when scoring the plus output. More generally vary the split ratio and the original imbalance. Use the mean score in the unsplit arrangement minus the mean score with the splitter. The same linear dephasing of each off-diagonal element predicts zero, as does a mixture of unchanged waves and complete path projections with a common rate. Arbitrary quantum devices need not have the same rate.

As a challenge draw two labels independently according to the incident shares and use their empirical frequencies for the returned wave. Start with phases fixed. Compare direct wave propagation with a geometric calculation to $10^{-11}$ for deterministic cases. Check a continuum of splits numerically, no split, no change, a single draw, many draws and phase randomization. Use a separate numerical search for other supports in the exact and approximate positive-phase case. Explore a homogeneous clock only if warranted. Use the balanced two-draw score as the single primary comparison, .003 absolute systematic difference allowance and .01 directional risk per law. The remaining variants are tests of reasoning. No selection of successes.

## Search ledger

~~~text
n7906  probability simplex kernel all surjections invariant stochastic splitting merging paintbox exchangeable bridge Fleming Viot neutral resampling distribution Bertoin Le Gall
n7907  quantum jump unraveling dephasing projective measurement partial collapse coarse graining consistent grouping probability martingales Born no signalling
n7908  measurement stochastic collapse process grouping paths lumpability refinements split detectors quantum coherence invariance Lüders rule no disturbance degenerate observables theorem
n7909  simplex Fisher geometry coarse graining equality Hellinger affinity uniqueness stochastic pure state collapse quantum operation preserving statistics
n7910  nonlinear quantum trajectories martingale amplitudes dephasing stochastic jumps no signalling unraveling probabilities variance partial reduction
n7911  population genetics neutral exchangeable probability kernels simplex projections Kingman bridge Fleming Viot merger consistency resampling coalescent
n7912  quantum non demolition measurements diagonal Kraus operators consistency arbitrary coarse graining conditional states measurement refinement quantum stochastic unravellings
n7913  site:arxiv.org neutral Fleming Viot process bridge distributions exchangeable random measures paintbox lumpable coalescent Bertoin Le Gall projections
n7914  site:arxiv.org quantum measurement consistency regrouping coarse graining refinement pure state trajectories amplitudes stochastic jumps dephasing Born rule
n7915  site:arxiv.org quantum trajectory jump phase damping unraveling pure state Markov no signalling stochastic unravelings Wiseman irreversible measurements unitary phase jumps
n7916  site:arxiv.org grouping measurement consistency refinements detector paths quantum jumps stochastic collapse nonlinear Born probability stochastic matrix kernel projection
n7917  site:arxiv.org repeated measurement dephasing quantum jump process weak Kraus Bayesian pointer state phase finite-time readout stochastic
n7918  Born collapse all projectors coarse graining refinement order uniqueness partial collapse phase stochastic quantum jump invariant aggregation simplex lumpable
n7919  site:arxiv.org possible choices jump process unravellings quantum jump rates transitions pure state stochastic processes Lindblad equation characterization
n7920  site:arxiv.org stochastic collapse probabilities population martingale phases finite time state reduction no-signalling Luder continuous probability Gisin Belavkin
n7921  site:arxiv.org quantum trajectories classical stochastic unraveling dynamical collapse jumps phases no signaling law of total probability degeneracy projector consistent
n7922  site:arxiv.org unravelings dephasing trajectories projective measurements random unitaries different unravelings monitored circuits same Lindblad phase operator
n7923  site:arxiv.org 'projective' 'Poisson' unraveling stochastic dephasing jumps projectors collapse Born probabilities measurement rates Lindblad
n7924  site:arxiv.org measurement unravelling dephasing projective measurements weak steps equality measurement trajectory Kraus operators nonprojective measurements phase
n7925  site:arxiv.org projective measurement partial collapse initial phase Born probability constant intensity jumps dephasing projection operators evolution emission spontaneous hits Poisson
n7926  site:arxiv.org 'bridge' 'Fleming' 'exchangeable' random measure uniform independent frequency jump coagulation Bertoin Le Gall paintbox
n7927  site:arxiv.org quantum trajectory stochastic process no-signaling theorem jumps uniqueness jump processes non-linear collapse master equation classification
n7928  site:arxiv.org uniqueness classification jump trajectories stochastic Schrodinger equations Markov measurement qubit jump processes Lindblad martingale operators Gisin
n7929  site:arxiv.org quantum collapse models merging splitting branches coarse graining preserving consistency collapse rule jumps martingale projectors probability phase
n7930  quantum measurements uniqueness phase preserving positive amplitudes Kraus instrument square root minimally disturbing diagonal measurement dephasing partial projection refinement detectors
n7931  collapse quantum partial reduction grouping consistency branching invariance jump probabilities ancilla refinement Born rule quantum measurement neutral process
n7932  measurement instruments Bayesian experiment equivalence independence irrelevant refinements blind label coarse graining posterior distributions Blackwell erasure diagonal pure states
n7933  quantum dephasing jumps random projective measurement Poisson process Lüders pinching generator e^(-t) frequency dephasing quantum measurement trajectories
n7934  site:arxiv.org dephasing projective measurements rate Poisson process projection dephasing operators single particle unraveling Lindblad jumps number
n7935  site:arxiv.org stochastic dynamics reduction probabilities gambler ruin simultaneous measurements commuting operators quantum probability Born rule grouped channels
n7936  site:arxiv.org natural transformations distribution monad probability measures finite sets natural stochastic maps exchangeability random probability measures barycentric distribution
n7937  site:arxiv.org exchangeability law relabeling random probability distribution simplex categorical natural transformation theory probability distributions spaces Kingman random measures coarse grained
~~~
