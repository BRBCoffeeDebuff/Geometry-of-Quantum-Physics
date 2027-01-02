# 66G · Can a fixed resonant contact load a pulse and keep it for another pulse length?

31 December 2026 UTC · [Source a339fd0e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a339fd0ebb622d640fc06cd0b3d63de37432bdbc) · [Plan](../RESEARCH_PLAN.md)

## What is already known

Fix a lossless one-port resonator with constant leakage, no preloading and no timed switch. Drive it for a finite interval, wait in vacuum and measure the unconditioned fraction of outgoing action after that wait. Compare the best loading waveform with a phase change at fixed incident intensity. Separately bound the effect of incident tails outside the declared pulse.

* [Bader et al., Figs. 3 and 4](https://arxiv.org/pdf/1309.6167#page=5), [NJP experiment](https://doi.org/10.1088/1367-2630/15/12/123008), test rising pulses and finite duration. [Yamamoto and James, Eq. (20) and §3](https://arxiv.org/pdf/1403.1698#page=13), [NJP](https://doi.org/10.1088/1367-2630/16/7/073032), derive time-reversed loading in passive quantum linear networks. Their storage protocol changes the coupling to isolate the memory. [Specht et al., Fig. 1](https://arxiv.org/pdf/0905.4583#page=1), [Nature Photonics](https://doi.org/10.1038/nphoton.2009.115), already control phase along a photon.
* [Mann, Sounas and Alù, Eqs. (1)–(4)](https://arxiv.org/pdf/1804.07420), preprint version, and the [subsequent comment](https://arxiv.org/abs/1906.05826) concern bandwidth and decay. We restrict to the explicit one-pole equations, without relying on wider claims about nonreciprocity. Earlier [26D](../Fields/photon.md), [63G](scatter.md) and the [filter screen](../OpticalStates/polescan-protocol.md) already distinguish physical positive frequencies, transient energy, and phase histories.
* Use the known loading mode and conservation law directly. The small comparison here optimizes the **late** fraction over the waveform and fixed leakage after a specified wait and tests equal instantaneous power. This is an application of standard physics. Searches of the experiments, memory literature and control equivalents, including later work, cannot establish priority.

## Frozen comparison

Take a unit window, vacuum before and after, amplitude decay rate $(\log 2)/2$ per window and delay one. Normalize incident action to one. Use the matched rising envelope, its version with a sign reversal at the median of incident action, and a rectangular check. Include a detuned control and a deliberately closed gate during the wait. Use a read window of 16 more units, then count any remainder separately. In the quantum comparison assume one excitation, a passive linear receiver and ideal readout. In the classical experiment compare normalized powers without assigning clicks. Account for the envelope approximation.

Test intensity-only equality on 4,000 independent launches of each of the equal-power inputs. Score one for any valid late output in the read window and zero for all other triggers. Require total adverse contrast bias below .02, reject for an absolute difference above .12. This is the sole inference. Use seed 66007. Compute propagation by direct quadrature or ODE and by an independent set of energy-conserving collisions. Require balance and ODE predictions to $10^{-9}$ and the refined time mesh to within .0003. Vary the leakage and delay separately, and preserve all intermediate errors.

## Search log

~~~text
site:arxiv.org passive single port cavity rising exponential capture time reversal finite duration excitation optimum temporal shape energy retention delay fixed coupling
site:arxiv.org zero dynamics principle passive linear quantum systems single photon perfect absorption switched dark modes Yamamoto James
site:arxiv.org finite duration single photon capture optimize coupling constant storage delay rising exponential memory cavity spontaneous emission reflection experimental time reverse
site:arxiv.org passive single photon resonator loading retention product constraint constant coupling finite pulse length retrieval delay Cauchy Schwarz
"classical" "cavity" perfect absorption single photon time reversal rising exponential energy arbitrary pulse shape near perfect coupling cavity experiment
"finite" "rising exponential" pulse capture storage efficiency "cavity" delay optimized storage duration one port experiment time reversal first order
site:arxiv.org "time-bandwidth" reciprocal resonators delay-bandwidth capture coupled mode pulse decay fixed coupling 2026 energy
site:arxiv.org "passive" photon transfer optimal cavity write storage delay matching exponential survival constant coupling finite-time storage
"Efficient coupling to an optical resonator" "Zero-dynamics principle" loading single mode finite rising pulse cavity retention time delay subsequent studies
site:arxiv.org stationary cavity storage loading "time reversal" 2025 2026 delay time bandwidth single photon gate finite time linear passive
finite-time controllability Gramian residual energy finite interval impulse optimum delay optical resonator capture scalar constant decay
site:arxiv.org phase step single photon rising exponential time reversed cavity excitation cancellation amplitude π phase flip destructive interference pulse capture stimulated emission
"Nonreciprocal Cavities and the Time-Bandwidth Limit" DOI PRL coupled mode theory
site:arxiv.org pulse shape overlap bounds fidelity tails concentration distinguishability single photon time gated capture late output phase flip exponential same intensity phase jumps
~~~
