# 92C · How much can a last input change an answer with a retained memory?

2 January 2027 UTC · [Source 7ad21b69](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/7ad21b69e87b19cdb6f00ad87c53befe9325e4c3) · [Plan](../RESEARCH_PLAN.md)

## A shutter with a memory on the receiving side

Fix a binary label after early records are sealed. Feed a final group of modes into a label-dependent apparatus, or randomly divert them to one on/off detector and replace them with vacuum before the same apparatus. Retain exactly the same early memory. Ask how well any receiver can guess the label when open, given success on diverted no-click trials and the diversion click rate. Use joint frequencies without discarding any records. Permit an arbitrary sign channel, independent memory or prior entanglement with the late modes. Do not assume perfect behavior on vacuum, access to a parity measurement, or a photon-number cutoff.

* [Van Himbeeck et al., Quantum 1, 33 (2017), §§3.1–3.2, Eqs. (15)–(16)](https://quantum-journal.org/papers/q-2017-11-18-33/) give the overlap and joint binary response region with energy or nonvacuum constraints. [Weber et al., Theorem 1](twocounters-protocol.md) gives the bounded observable fidelity interval. Treat the angle argument as prior.
* [D’Avino et al., accepted in Quantum, Theorem 1 and §4.2.1](https://arxiv.org/pdf/2510.27559#page=4) analyze entanglement, unitary encodings and constrained channel outputs. In particular output energy alone requires care with arbitrary channels. [Signal shutter, Fig. 1](https://arxiv.org/pdf/2002.12295#page=3) uses a trusted vacuum source. Our control concerns an input monitor with a memory correlated with that input, and the joint blank record after diversion. Count every trial in both arms. [74U](shutter.md) instead counts first reports from distinct stations under local illumination constraints. Search coverage was limited to accessible publications and indexed manuscripts. No exhaustive priority claim.

## Design

Let $D$ be a fixed condition on early records, for example that no load has started. Record the probability of $D$ and the joint probability of $D$ and a correct final response. A missing or invalid answer never earns a point. On diverted launches also count $D$ and a monitor click, and $D$ with a correct answer and no monitor click. Monitor response has vacuum as an exact no-click state and detects the orthogonal complement with efficiency at least $\eta$. Include errors from this idealization separately. No path for the diversion choice or the monitor result into the later apparatus. Test whether a calibrated joint bound is attainable for given rates, and whether a product blank with the wrong memory can replace diversion. Check the zero and full rates, unequal efficiencies, and coherent leakage. Compare a classical packet with an actual empty fraction, an exact classical field reader and ordinary quantum theory. Test independent matrix propagation and explicit extremizers, tolerance $10^{-8}$ and seed 92003.

One prospective stress test uses 200000 independent launches per arm, $\Pr(D)=.75$, conditional late occupation .01 and monitor efficiency at least .8. A deliberately broken receiver guesses perfectly on a flagged open subset of probability .1 and uses the honest ideal phase measurement otherwise. On diverted launches it uses the ordinary phase reader. Also test a common sign leak in *both* arms. Assign one-sided .00125 Hoeffding errors on all four means, .001 absolute calibration per probability, and all missing entries to adverse endpoints. Reject only if the lower open success exceeds the upper bound. The remaining variants estimate sensitivity only. Do not assume a fixed size for the readout or equate a correct bit with a measured load.

## Search log

~~~text
site:arxiv.org energy constraints prepare measure vacuum probability overlap bound two states distinguishability Van Himbeeck semi device independent zero photon quantum random number generation
site:arxiv.org coherent state vacuum energy constrained two pure states overlap lower bound photon probability UK phase encoding bound click interference Van Himbeeck Pironio
site:arxiv.org channel discrimination energy constrained vacuum two channels identical response vacuum probe ancilla trace distance bounds angle distinguishable phase shift vacuum probability
site:arxiv.org discriminate two quantum channels same action on vacuum energy constraint quantum reading loss channels vacuum photon bound flag prior entanglement
site:arxiv.org indistinguishability channel perturbation vacuum response coherent perfect discrimination one query weight disturbed subspace angle amplitude amplification quantum query lower bound oracle distinguishability
site:arxiv.org channel discrimination lossless phase probe vacuum energy constrained distinguishability trace distance angle Fock Nair subsequent generalization minimum energy perfect discrimination unitary quantum gates
site:arxiv.org vacuum probability monitor untrusted light energy photon lower bound conditional discrimination monitored source semi device independent energy assumption threshold detectors loopholes finite data random generation Van Himbeeck 2025 2026
site:arxiv.org optical phase distinguishability prescribed information encoded side-channel measurement vacuum reference switch without photon number leakage trace distance bound independent encoder
"energy constraints" "entanglement" vacuum prepare and measure Van Himbeeck prior entanglement correlations semi device independent shared entangled sources Tavakoli overlap
site:arxiv.org "vacuum" "entanglement-assisted" energy constraints prepare measure full characterization detection probabilities communication energy correlations entanglement prior
site:arxiv.org energy constrained entanglement channel discrimination vacuum behavior same action on vacuum two channels receiver entangled memory source inputs unrestricted conditional vacuum 2510.27559
site:arxiv.org certify vacuum click no click input shutter attacks semi device independent source entangled state QRNG shutter energy assumptions random occlusion quantum optical detector characterization
~~~
