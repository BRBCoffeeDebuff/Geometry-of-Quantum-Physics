# 64J · Can four meters test arbitrary bursts without calibrating the input?

31 December 2026 UTC · [Source b2e50fe7](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b2e50fe764d232314d87a7ca146a5295da80a340) · [Plan](../RESEARCH_PLAN.md)

## Claim to challenge

Use the physical analyzer of [64I](sixaxes.md). Independently of its signed direction, route **all** of this launch to one of two identical pairs of fixed meters using a fair switch. Both draws are fresh after the field is fixed. Compare total left minus right across both pairs and total first pair minus second pair. Both are measured on the same launches. Remove any assumption on the distribution or moments of classical input energy. Keep a bound on local storage and other flows. Can a bounded score handle arbitrarily large individual inputs and a history-dependent adversary?

* [Sperling et al., Eqs. (12)–(14)](https://arxiv.org/pdf/1701.07642#page=4), [Physical Review A](https://doi.org/10.1103/PhysRevA.96.013804), use a matrix of normal-ordered covariances from multiplexed detectors to certify nonclassical states. This test uses a whole-pulse physical switch and pathwise energy balances. No claim to detect negativity of a phase-space distribution. See also the [Stokes and detector literature from 64I](sixaxes-protocol.md).
* [Howard et al., Eqs. (1.3)–(1.4) and discussion](https://arxiv.org/pdf/1808.03204#page=4), [Probability Surveys](https://doi.org/10.1214/18-PS321), review Hoeffding and Blackwell. Use fixed numbers of bounded block scores with a conditional null, no claim about statistical methodology. Searched for extensions of covariance tests, stopping, simultaneous calibration and arbitrary classical inputs including memory. Accessible texts and indexed abstracts only. No priority inferred.

## Fixed design

Retain 30,000 blocks of $n=1024$ consecutive gates. Four stores of capacity one energy unit each. Bound the sum of absolute other flows and read errors across all meters in each block by $.001n$. Use $d=4+.001n$. Let $P$ be measured left minus right, $R$ measured first pair minus second, each summed over a block. Score the difference $[(|P|-d)_+^2-(|R|+d)^2/3]/n$ capped above at 6. Score **minus seven** for any block with an absolute measured pair step above two, absolute measured pair prefix above 128 or an invalid readout. Use a hidden predictable stopping rule in the proof only. Require that a continuous input has nonpositive conditional mean, with no independence across blocks. Reject for observed mean above .145. Require sampling risk below .01 and power above .95 in the ideal comparison.

Compare one unit photon per launch, prepared independently of the switch, with a single physical energy payment and no storage needed by the ideal readout. Include independently missed events, unwanted double excitations and two deliberate failures (setting leakage and ignoring exceptional blocks). Test arbitrary adaptive fields, a burst with mean one, and a model that uses its store. Check the exact ideal prediction by walk propagation and a separate reflection count to $10^{-9}$, and sampled scores with seed 64010. All additional cases are diagnostics.

## Search log

~~~text
site:arxiv.org two detector pairs optical random routing polarization Stokes shot noise calibrate unknown classical pulse fluctuation variance block test arbitrary photon number
site:arxiv.org "Stokes" relative intensity noise four detectors shot noise calibration excess noise difference current random switching optical pulse energy
site:arxiv.org self calibrating nonclassicality multiplexing detection arbitrary detectors random routing balanced difference variance
site:arxiv.org single photon characterization without source characterization pulse intensity fluctuations self normalizing detector memory continuous wave classical energy statistical test
site:arxiv.org martingales weak differential subordination conditional quadratic variation stopped square discrete jumps comparison strong domination probability
site:arxiv.org testing sequential martingale bounded upper betting e-values unbounded observations predictable stopping witness second moments test
site:arxiv.org photon shot noise classical variance bounds "self-calibrating" intensity noise calibration four detectors Stokes noise reduction factor unbounded light 2026
site:arxiv.org Sperling "identification of nonclassical" multiplexing layouts balanced unbalanced detectors 2025 2026 crosstalk memory
site:arxiv.org "shot noise" "Stokes" "direct" detection waveplate normalized four channel detectors polarization squeezing  Heersink
site:arxiv.org test supermartingale Hoeffding Azuma conditional drift bounded nonnegative supermartingale discrete time optional stopping Howard Ramdas
site:arxiv.org "energy" nonclassical photodetection hidden continuous model thresholds adaptive inputs memory random routing Peters Khrennikov finite field 2026
~~~
