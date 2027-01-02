# 92A · Can two counters certify the entire input of the payment test?

2 January 2027 UTC · [Source abd29b0b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/abd29b0b3b7c963a1851c54e80c220a6fc925570) · [Plan](../RESEARCH_PLAN.md)

## What the receiver must actually receive

For the [nine-slot comparison](blanklimit.md) bound the probability of exactly one excitation in the specified wave and none in *any other accessible mode*. Mix signal and randomly selected destructive monitor launches taken from the same source. The monitor can sort the entire pulse after the last sign. Ask if two binary detectors suffice, what they must see, and whether an arbitrary coherent admixture can imitate a departure from the calculated performance floor. No upper cutoff on photon number. No claim about generating a photon by this test.

* [Sekatski et al., Quantum 6, 875 (2022)](https://doi.org/10.22331/q-2022-12-13-875), [Eqs. (19)–(22), §3.3 and Eq. (25)](https://arxiv.org/pdf/2112.11370#page=5) already give asymmetric calibrated two-counter single-photon bounds, corrections and a separate allowance for nonempty auxiliary modes. A common splitter on all modes gives total number. [73P](manyclicks.md) treats a different click prediction problem at arbitrary brightness. Here ask what happens if **only the target** can reach counter A and the B counter also sees all rejected modes. Keep only one coincidence penalty.
* [Aolita et al., Theorem 3](https://arxiv.org/pdf/1407.4817#page=5) treats linear-optical network states. [Schadow et al., 2026 preprint, Theorem 1, Eqs. (32)–(36)](https://arxiv.org/pdf/2602.12269#page=7) uses reversed optics, occupation and permutation symmetry to certify fidelity for linear optics. Our target is a fully specified state for an arbitrary receiver. Hidden degrees of freedom that the receiver can read must be included.
* [Weber et al., Theorem 1, Eq. (8)](https://arxiv.org/pdf/2110.09793#page=4) gives a fidelity interval on bounded expectation values. Apply that existing result to a fair label register and the entire loss, allowing coherent contamination. Check the comparison with a classical mixture. Searches of accessible manuscripts, published sources and later indexed work returned no verified identical prescription for this routing and payment comparison. No priority claim.

## Comparison set before computation

Keep all launch records. In monitor trials undo the known preparation interferometer according to the independently recorded label. A target photon reaches A with probability $a=.80$, B with $b=.18$ and is lost otherwise. Non-target modes reach only B, with efficiency at least $r=.92$. Independent optical thinning, no cross talk, binary gates spanning the full pulse. Seek the least coefficient of the coincidence probability that makes the A click rate divided by $a$ a valid lower bound after subtraction. Break the routing, weaken B and try a coherent rotation into a wrong mode. Test an independent count recursion, extremes, high numbers, asymmetric ports, a passive classical pulse with Poisson counts and mixed sources. Tolerance $10^{-9}$, seed 92001.

One prospective test uses $10^9$ independently labeled monitor launches, $3\times10^6$ load launches, 50000 matched blanks. Assume independent stationary delivery, no tag reaching the receiver, and a randomized split independent of preparation. Use two one-sided exact binomial limits on A and coincidence, one on blank starts and one Hoeffding upper limit on score, each at .00125. Budget $10^{-6}$ absolute error on each monitor probability, .0015 on mean score and .0005 on blank probability. Treat lost monitor logs at the adverse extremes, lost blank logs as early starts and lost load logs as maximum loss. Use [91Z's threshold and calibration](blanklimit.md). Reject only if the upper mean is below the fidelity-adjusted floor. Forecast the ideal variable load with the same source on both arms and simulated background $10^{-7}$ per monitor gate. Smaller and larger sample sizes are sensitivity checks. Show the tolerance to undetected modes and missing logs explicitly.

## Search log

~~~text
site:arxiv.org lower bound single photon probability calibrated Hanbury Brown Twiss ab initio benchmarking single photon sources autocorrelation detectors Sekatski Lachman
site:arxiv.org heralded single photon fidelity multi mode single photon probability lower bound no click coincidence SPAD QKD source HBT bunching witnesses anti-correlation
site:arxiv.org mode resolved single photon pure state fidelity certification linear optics efficient verification single-photon Fock state arbitrarily many modes threshold detectors tomography loss
site:arxiv.org fidelity witness photonic quantum state certification linear optics Flammia Aolita photon number single mode no cutoff verify one photon detector
site:arxiv.org quantum source fidelity application robustness bound outcome probability trace distance angle quantum state discrimination single photon distinguishability source flaws coherent leakage robustness certification
site:arxiv.org photon number statistics threshold detectors upper bounds missed events minimum fidelity one photon loss HBT coincidence unbalanced dark counts security photon arrival
"Benchmarking single-photon sources from an auto-correlation measurement" cited 2024 2025 2026 multimode single photon witness two detector efficiency dark counts fidelity
site:arxiv.org "Benchmarking single-photon sources" single photon probability loss lower bound Hanbury detectors multiport splitter 2025 2026
single photon fidelity target mode Hanbury Brown Twiss orthogonal modes detector one detector multiport guard mode selective coincidence lower bound mode-resolved losses photon counting "Sekatski"
unbalanced beamsplitter mode-selective single photon probability fidelity mode purity HBT orthogonal modes cross correlation detector calibration no photon number cutoff witness measurement
site:arxiv.org trace distance quantum fidelity arbitrary effect probability bounds coherent contamination pure target source one photon Fuchs van de graaf fidelity inequality quantum Bhattacharyya probability robustness inequality
site:arxiv.org robust expectation value lower bounds fidelity observable quantum state Weber Bhattacharya inequality output measurements certification
"Toward Reliability in the NISQ Era" quantum measurement interval guarantee doi 2022
"Certification of linear optical quantum state preparation" 2026 Schadow DOI journal published
"Benchmarking single-photon sources" subsequent article mode fidelity probability one photon arbitrary states photonic states indistinguishable loss threshold detector
~~~
