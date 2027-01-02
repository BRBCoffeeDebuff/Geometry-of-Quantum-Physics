# 83P · How far from pure could the source be after a finite quiet-port test?

2 January 2027 UTC · [Source 98149aa6](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/98149aa6aa531c3d8416d7b26100473361c2346e) · [Plan](../RESEARCH_PLAN.md)

## Claim to test

For the [83N](sourceprice.md) local optical model allow arbitrary mixed input, imperfect cancellation, finite energy tolerances, and separately estimated lower bounds on the entropies of the outgoing reference and device modes. Can these bound $1-\|\rho_{RA}\|_\infty$ continuously down to zero at the matched limit? Avoid using entropy measurements on the original joint state. Try conditioning a purification on classical outcomes to exploit [83O](anglecost.md). Test the cost of excluding the joint vacuum in one pure component. A bound that stays positive in the zero-error limit fails the mathematical goal. A bound requiring a very large calibration effort may still be mathematically sound. Compare the shortest direct test on the original pair.

## Nearest work

* [De Palma, Trevisan and Giovannetti, Eq. (II.8)](https://arxiv.org/pdf/1605.00441#page=2), [published](https://doi.org/10.1109/TIT.2016.2621748), give the sharp one-mode attenuation entropy bound. Its convex tangent can be averaged over classical labels. [De Palma and Trevisan](https://doi.org/10.1007/s00220-017-3082-8), published, give a conditional entropy power inequality with quantum memory, which is a different function. Do not assume the unconditioned sharp bound extends to quantum memory.
* [Piccione et al., Appendix A, Theorem 1, Eq. (A1)](https://arxiv.org/pdf/1904.02778#page=5), [published](https://doi.org/10.1103/PhysRevResearch.2.022057), already arrange the Schmidt probabilities on the lowest two local energy ladders. Here a forbidden joint vacuum would change that optimization. Check the additional cost at fixed spectrum before optimizing entropy. See also [83N prior work](sourceprice-protocol.md) on entanglement of purification, and [83O search](anglecost-protocol.md) on angular continuity and follow-up citations. No priority conclusion, especially for recent manuscripts and incomplete citation access.

## Fixed comparisons and attempts to disprove

Use $x=0.1$ as the faint reference to target a nontrivial bound with fewer dark trials, $1/4,1/2,2/3$ for sensitivity. Request an example with a certified largest eigenvalue above 0.9, including positive calibration margins. Calculate zero-hit cost at 90% minimum efficiency and one-sided 1% size, state any independent obligations. Check the tangent against attenuated thermal and non-Gaussian states, try random bipartite states missing the vacuum, refine the cutoff of a proposed extremizer, and include a forbidden-case control. Cross-check a finite full channel and hidden source mixtures by a second calculation with directly propagated optical amplitudes. Require finite identities to $10^{-8}$ and keep vacuous regimes. Seek a simpler competing measurement and distinguish an entanglement witness from proximity to one specified state.

## Search log

~~~text
"Energy bounds for entangled states" joint ground state orthogonal first occupation fixed entanglement Piccione Bell pair minimum energy
"Energy bounds for entangled states" "ground state" entangled orthogonal pure states bipartite maximum entropy number operators
"orthogonal to" "ground state" minimum energy entanglement entropy fixed Schmidt spectral passivity local bipartite Gaussian systems
"entanglement of purification" bound decompositions Holevo information data processing strong subadditivity minimum signal entropy local channel symmetric extension
"quantum-limited attenuator" "strong data processing" relative entropy thermal state contraction trace minimum output convex attenuation channels one mode
"minimum output entropy" "relative entropy" Gibbs boson strong contraction De Palma channel convexity thermal attenuator fixed point
"bosonic" "Holevo" "contraction coefficient" thermal attenuation one mode quantum relative entropy Gaussian strong data processing contraction expansion
"contraction coefficients" relative entropy bosonic Gaussian energy constrained channel thermal fixed state mean reference entropy contraction quantum-limited loss
site:arxiv.org "strong data processing" relative entropy bosonic Gaussian attenuation energy constraint thermal state coefficient reference
"conditional mutual information" ensemble channel data processing measurement Holevo information loss contraction under local operations quantum memory
"beam splitter" "thermal marginal" robust "entanglement of purification" vacuum output pure loss self-testing two mode entangled state
"two mode squeezed" energy budget phase conjugator channel source purity characterization robustness self-testing energy constrained quantum optics source-independent entanglement
"quantum conditional entropy" "minimum output entropy" thermal states "classical memory" Gaussian attenuator De Palma convex entropy function
"quantum conditional entropy" beam splitter Gaussian optimizer trade off classical memory g inverse convex De Palma Holevo conditional single mode input
"Gaussian states minimize" "convex" inverse g "attenuator" constrained entropy lower bound convex classical memory bosonic broadcast channel
"entanglement of formation" "energy bounds" "ground state" Piccione thermal local minimum mean entanglement eigenvalues passive pure
"entropy of purification" "ground state" "energy" photon entanglement entropy stability inequality bipartite robustness symmetric extension
"passive states" "Schmidt spectrum" "orthogonal" entanglement energy bounds simultaneous constraints off-diagonal optical Fock
"entanglement of purification" "symmetric subspace" entanglement robust energy constrained purity Holevo split
"energy" thermal state "entropy" classical memory attenuator conditional min output entropy broadcast multimode Gaussian convexity minimum at fixed entropy first derivative
site:arxiv.org "convex" "classical memory" attenuator De Palma entropy conditional constrained quantum gaussian channels broadcast
"sharp continuity" quantum conditional entropy angular "boson" energy-constrained entropy "thermal" source identification certification purity bound two modes
~~~
