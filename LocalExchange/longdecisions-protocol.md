# 84U · Which launches are still undecided long after the pump starts?

2 January 2027 UTC · [Source 9afa260f](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9afa260fecdc130f1f1345ccf04d589fa6b96d51) · [Plan](../RESEARCH_PLAN.md)

## Claim and originality screen

For [84T](powered.md) with positive fixed gains and [84S](earlyorder.md) seeds, find the leading probability that a preset runner-to-leader contrast has not yet been reached. Include all close multiway races. Test whether the late pairs in a three-port device keep the earlier [6 to 2 to 1](twolow.md) proportions for 60/30/10. A pair is identified from the two highest receiver readings at the deadline.

* Exponentially rare long delays are standard in electronic latches. [Ginosar, IEEE Design & Test 28 (2011)](https://doi.org/10.1109/MDT.2011.113), [failure-rate display near Fig. 8](https://webee.technion.ac.il/~ran/papers/Metastability-and-Synchronizers.IEEEDToct2011.pdf#page=6) and [author version, p. 6](https://ran.net.technion.ac.il/files/2016/06/MetastabilitySynchronizersTutorialIEEEDT2011.pdf#page=6), give the exponential resolution factor. See also [Golson's discussion after Fig. 4](https://trilobyte.com/pdf/golson_snug14.pdf#page=7). A local unstable rate can suggest an exponent. It leaves open the ensemble coefficient, pair weights and contributions from several competing saddles.
* For the underlying integrable system see [84T's survey](powered-protocol.md), especially [Maier §3c](https://arxiv.org/pdf/1211.5813#page=19), and for the exact geometric input density [84J](twolow.md). [Niiyama et al.](https://arxiv.org/pdf/1907.12399#page=3) examine mean-field convergence in sequential learning. The earlier [infinite-mean result](../PhaseRouting/FollowUp/audit.md) requires large **transferred** action in the original lossless star. This study adds an independent power source and observes output contrast.
* Searched metastability, attractor networks, transient escape, mode competition, multiway timing, spacing statistics and decision theory, including earlier and later treatments. Some latch PDFs returned passages only. No exhaustive priority claim.

## Predesign

Retain the 1.5 constant pulse, $\beta=2,\kappa=1$, runner/leader at most .1. Calculate the leading coefficient by integration over exact ties and separately estimate finite-time late probabilities including every launch. Use binary 70/30, ternary 60/30/10 and equal weights as a control. Hold out $\beta=3$ and changed contrast. Compare multiple quadrature resolutions and an independent draw sample with fixed seeds. Use direct ODE time stepping for checks on individual runs. Target $10^{-6}$ relative stability for limiting integrals and $10^{-6}$ absolute time agreement on ordinary trajectories. Use six marginal sampling errors as an investigation flag for well populated finite-time bins, not a discovery test. Retain discrepancies at accessible deadlines. Contrast the ideal amplifier, the unpowered calculation and an ordinary metastable latch.

## Search log

~~~text
metastability resolution time exponential distribution flip flop latch small initial difference exponential tail initial condition metastability constant
winner take all circuits probability of resolution time tail distribution logarithmic input difference competitive winner speed random initial conditions neural
saddle transient chaotic scattering exponential escape unstable eigenvalue multiple saddles residence time distribution deterministic random initial conditions competition Lotka Volterra
competitive May Leonard symmetric transient times distribution basin boundaries saddle exponential delay tied populations initial conditions generalized Lotka Volterra
"Lotka-Volterra" winner take all decision times distributions metastability initial conditions probability exponential tail
multimode laser optical decision times probability density mode selection cross saturation modal competition first passage delay seeded amplification
simplex spacings smallest gap joint order statistics uniform dirichlet weighted scores and exponential distribution order statistics size biased nearest tie Born rule
resolution time distribution metastability Marino Kleeman Cantoni metastable states exponential pdf latches synchronizer resolution time
exponential distribution unstable equilibrium deterministic smooth distribution initial condition escape time saddle probability Eyring logarithm noise Day exit arxiv
symmetry-breaking time winner-take-all winner memory time scaling logarithmic initial difference speed decision multiple alternatives attractor inhibition unstable
May Leonard competitions predict saddle response times transient distribution competition symmetric unstable coexistence time multiple basin exit
"Decision time" "winner-take-all" winner take all attractor network time log initial difference unstable competition
"metastability" distribution exponential input aperture latch synchronizer Chaney Molnar metastable flip-flop logarithmic time motion first exit
"Metastability and Synchronizers" 2011 Ran Ginosar exponential probability tail equation (3) (4) aperture MTBF
"Metastability and synchronizers" probability "exp" (1) tau failure probability slope latch beer 2012 metastability time constant PDF
metastable circuits deterministic tail probability asymptotic latch "resolution time" multiway arbitration winner take all distribution delay
Lotka Volterra symmetry initial distances probability long decision times transient near manifold escape dominated by saddle finite volume delay statistics
late resolution probability multiple alternatives close pair identity delay weighted winner reaction time competition dependence irrelevant alternatives third winner take all race revisiting regularity
"metastability and synchronizers" DOI tutorial Ginosar 2011 equation IEEE
asymptotic selection probability close competing outcomes dependence third alternative time slower decision probabilities pair identity competition precommitment attractor
~~~
