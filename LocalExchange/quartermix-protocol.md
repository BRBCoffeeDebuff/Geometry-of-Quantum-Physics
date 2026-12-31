# 67R · How much randomness does the quarter-turn experiment need?

31 December 2026 UTC · [Source c4f16f28](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/c4f16f2874cdc74ff2348529dbc6420363dd8eb5) · [Plan](../RESEARCH_PLAN.md)

## Prior results

Keep [67Q's](phasemixer.md) fixed lossless mixer. Replace the 31 programmed patterns with independent choices from $1,i,-1,-i$ in each input arm. Seek a bound from calibrated single-input powers, first and second phase moments and limited independence across arms, without an absolute phase reference. Test whether a common $J$ or exactly four angles are necessary. Try to break the inference with correlated settings whose low-order distributions look correct.

* [Nakata and Murao, Definition 3 and Theorem 1](https://arxiv.org/pdf/1206.4451#page=6), [IJQI](https://doi.org/10.1142/S0219749913500627), study ensembles reproducing a random diagonal unitary's second moment on two copies. [Iitaka and Ebisuzaki, Eqs. (11)–(15)](https://arxiv.org/pdf/cond-mat/0401202#page=2), [PRE](https://doi.org/10.1103/PhysRevE.69.057701), analyze random phase estimators. Treat fourth-order phase averaging and the cancellation of unmatched indices as prior.
* [Bromberg and Cao, p. 3, discussion after the first-order correlation](https://arxiv.org/pdf/1401.7662#page=3), [PRL](https://doi.org/10.1103/PhysRevLett.112.213904), show how phase correlations change intensity fluctuations despite uniform individual phases. [Pass and Spektor, Theorem 3.1 and discussion of three-wise independence](https://arxiv.org/pdf/1708.08775#page=4), preprint, study large moments with limited independence for real signs. [67P–Q](brightest-protocol.md) cover concentration, finite bases and their use with heat records. The specific question concerns the robustness of the energy comparison to nonuniform mixing and imperfect phase choices. Indexed sources and accessible manuscripts only. No priority claim.

## Predeclared tests

Use the same loss, hot-receiver credit, independent-launch photon benchmark, error allowance and decision as [67Q](phasemixer-protocol.md), including 31 modes and the conservative optical coefficient .210. Seek sufficient conditions on the largest singular value of the power matrix after subtracting uniform mixing and the second phase moment when each mean phase factor vanishes. Aim to admit .10 and .20 respectively. Require actual randomness after the wave is committed. Include identical phase choices, independent thirds and signs, known imperfect quadratures, held-out second moment .25, a common fixed offset per arm, a nonuniform mixer and a dead control. Require a counterexample or proof for three-wise independence, allowing a different mode count to isolate the issue.

Use exact enumeration of small masks, a second implementation by direct complex propagation at 31 modes, and 65,536 launches of noisy photon calorimetry. Check mixed waves, exact power calibration, optical fourth moments against enumeration to $10^{-9}$, sampled means within five standard errors, and false risk below .001 and primary miss risk below .05. Seed 67018. Distinguish a failed sufficient bound from a physical violation. Estimate calibration tolerance, random control cost and what the comparison could actually say about phase geometry.

## Search log

~~~text
site:arxiv.org random independent phases random diagonal unitary 2 design canonical fourth moment random phase states phase random states uniform amplitudes Fourier maximum probability
site:arxiv.org complex Rademacher four phase random variables fourth moment Steinhaus Hutchinson trace estimator Z4 variance random phase vector optical
site:arxiv.org four wise independent random sign phases Hadamard transform maximum norm random projection Fourier limited independence
site:arxiv.org classical speckle random phasor fourth moment speckle contrast phase mask noncircular phase statistical optics maximum intensity correlated speckles
site:arxiv.org qudit random phase unitary diagonal 2-design discrete d-level random gates 3 phases fourth moments average purity collision probability complex Hadamard
site:arxiv.org 2026 no phase effects classical optical mixing nonclassicality test calorimetry single photon correlated masks random relative phases random unitary interferometer
site:arxiv.org k-wise independence Khintchine inequality lower bound fourth moments pairwise independent exchangeable three wise independent random signs powers Walsh-Hadamard Rademacher
site:arxiv.org "unistochastic" second singular value transition matrix mutually unbiased entropy uncertainty complex Hadamard random diagonal matrix
site:arxiv.org "random phase" quantum measurement uncertainty collision entropy phase mask not complex Hadamard random phase Hadamard maximum brightness
~~~
