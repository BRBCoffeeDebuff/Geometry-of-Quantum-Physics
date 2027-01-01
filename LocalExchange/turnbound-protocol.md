# 75C · Can one joint reading bound the whole movement even when phases reverse the current?

1 January 2027 UTC · [Source cb3179f3](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/cb3179f351d2b478e859b65b799bd332363c3f8f) · [Plan](../RESEARCH_PLAN.md)

## Prior work and comparison

Use [75B](turnbattery.md) including the guarded, equally rotated doublets and conserved local totals. Drop the phase restriction on the pure supply. Seek a sharp upper bound on the expected number of Alice's minimal jumps per matched full turn from the unequal-arm probability on separately interrupted runs. Separate final parity from traffic. Can any sign of coherence certify a positive contrast against a passive parity report independent of the remote schedule?

* [Fuchs and van de Graaf, Prop. 5, Eq. (43)](https://arxiv.org/pdf/quant-ph/9712042#page=17), [IEEE Trans. Inf. Theory](https://doi.org/10.1109/18.761271), already give the sharp classical distance versus overlap inequality. [Englert, Phys. Rev. Lett. 77, 2154](https://doi.org/10.1103/PhysRevLett.77.2154) gives the path distinguishability and visibility tradeoff. These comparisons apply directly to a pair of distributions or states. Here measuring the real overlap can miss its phase and total traffic can exceed endpoint variation.
* [Dürr et al., §5.2](https://arxiv.org/pdf/quant-ph/0407116#page=38), [J. Phys. A](https://doi.org/10.1088/0305-4470/38/4/R01), address minimal jumps. [Vu and Saito, Eqs. (29)–(30)](https://arxiv.org/pdf/2206.02684#page=8), [Phys. Rev. X](https://doi.org/10.1103/PhysRevX.13.011013), identify integrated activity with mean jump count. Generic transport lower bounds on movement are not upper bounds in the presence of reversals.
* The drive is [Åberg's shift construction, Eq. (1)](https://arxiv.org/pdf/1304.1060#page=2). Screening included later visibility work, finite battery gates, speed limits, and tightness for shifted distributions. Public full texts where linked, abstracts or index results for some follow-ups. No priority claim. Only the passage to a whole hidden pulse with reversal and the specified drive constraints needs a calculation here.

## Checks fixed in advance

1. Test upper and lower extremes with positive, alternating, varying-phase, concentrated and nearly translation-invariant amplitudes. Compare direct integrated quantum currents to a formula from sector populations, including unequal magnitudes. Derive or bound parity separately. Try to violate the bound with extra symmetric exchange. Check the numerical mesh separately against absolute tolerance $10^{-6}$ at the finest mesh for unit sector weight. Include a preparation withheld from any choice of examples. No stochastic grid interpretation.
2. Single falsification illustration conditional on hypothetical passive parity access. For each setting use 8,192 independent launches, one ensemble for the simultaneous midpoint and two for full-turn local logs (follow and wait). Allow .01 per ensemble systematic error, .05 intrinsic misreports per parity setting. Split a one-sided .001 total sampling budget equally between midpoint calibration and difference. Keep the scheduled arms, times, losses and the shared supply state fixed between comparisons. Test width 32 product sine envelopes against a physical two-gate pointer and simulated faithful reporting. Include adverse biases and an uninformative calibration. Use seed 75003 and 20,000 replicates. An actual lab learns only the midpoint and meter laws. A failed joint test rejects a conjunction including passive readout.

## Search log

~~~text
"minimal" jumps Bell process total expected jumps bound fidelity quantum state activity currents integrated arxiv
"visibility" Englert distinguishability predictability which path duality Hellinger trace distance Fuchs van de Graaf lower bound
Bohmian trajectories "visibility" which way quantum eraser interferometer path distinguishability finite phase reference energy ladder jumps
total variation path length quantum jumps activity speed limit Markov transport distance Shiraishi geometric speed thermodynamic activity
vacuum energy conserving qubit battery charge rotation tradeoff path trajectories minimal jumps fidelity battery complex amplitude asymmetry coherence
Fuchs van de Graaf saturation shift probability distribution two sided geometric sequence classical Bhattacharyya overlap tightness next neighbour
Bell beable jumps two qubit rotations phase entangled local exchange histories photon complementarity bound
Feynman which path tradeoff proof fringe contrast trace distance optimality predictability general mixed states arXiv 2025
Englert Fringe visibility which way information PRL 77 2154 Eq distinguishability duality pdf
Fuchs van de Graaf distinguishability measures upper bound Theorem 1 arXiv quant-ph 9712042 trace distance
Markov jump activity Wasserstein distance minimum transport speed Vu Saito theorem arxiv discrete
"Fuchs–van de Graaf" saturation classical fidelity probability distributions equality conditions DOI
"fringe visibility" trajectory disturbance Englert hidden Bohmian jump process quantum traffic action distance conjugate
~~~
