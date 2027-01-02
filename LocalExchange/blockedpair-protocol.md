# 66O · Does limiting the final reading reproduce the dynamics of a one-step receiver?

31 December 2026 UTC · [Source da0bba34](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/da0bba34edf3f78a11aa9e672a82adde8def0a16) · [Plan](../RESEARCH_PLAN.md)

## Screen

Test the exact blocked link of [66N](tallmark.md) on an overlapping two-photon input. Compare an actual bit with applying a yes-or-no readout to linear two-particle dynamics. The claim under test is equality of **blank probabilities**. Keep every trial. Work at a fixed read time with the [66M](sidepair.md) couplings, removing end reflections analytically. Change the preparation from the five very narrow bands to a localized field at a specified time. These are transient tests.

* The [66N screen](tallmark-protocol.md) covers known saturable routing, Raman conversion and hidden interactions. [Sánchez-Burillo et al., App. C Theorem 4](https://arxiv.org/pdf/1705.09094#page=12), [NJP](https://doi.org/10.1088/1367-2630/aa9cc2), factor well-separated scattering amplitudes under their assumptions. [Oehri et al.](https://doi.org/10.1103/PhysRevA.91.033816) and [Hurst and Kok](https://doi.org/10.1103/PhysRevA.97.043850) treat nonlinear two-photon scattering. Simultaneous occupied-site states are outside the separated limit.
* [Longhi, Eq. (2)](https://arxiv.org/pdf/1111.3452#page=1), [Optics Letters](https://doi.org/10.1364/OL.36.003248), already maps two-particle evolution to a two-dimensional lattice. Use a removed quadrant here rather than a diagonal potential. [Decay of matrix functions, graph distance discussion pp. 25–26](https://arxiv.org/pdf/1307.7119#page=25), preprint, gives related sparsity methods. Use direct polynomial support and a unitary remainder estimate.
* Later searches on extraction, lattice propagation, pulse overlap and few-photon transport did not identify an identical blocked-quadrant blank test. This is a device-specific calculation. No originality claim.

## Comparison

Use hopping time $s=2\pi Jt$ in the previous time convention, $J=.25$. Start at the last left site 0. Compare a simultaneous pair with two independent resets and one excitation each. Read only the material bit at $s=1.5$ and compare the chance of a blank with the chance of two blanks in the reset scheme. Do not assume persistence to infinite time. Independently integrate the infinite-chain expansion with exact integer powers and a remainder below $10^{-10}$, compare a sparse matrix exponential within $10^{-9}$, and exhibit a small reflecting box as a failed control. Check the leading short-time term, the unblocked limit, two later times and a packet starting away from the junction. These checks are diagnostic.

Use 100,000 independent blocks per arm, seed 66015, one block containing either a pair launch or two reset launches. Count a confirmed blank, or two confirmed blanks, as one, all else zero. Reject equal means above .018 absolute difference allowing .005 adverse bias on the difference. Retain a null if the chosen time has poor separation.

## Search log

~~~text
site:arxiv.org temporal separation photons cluster decomposition bound nonlinear scatterer multiple ground states causality wavepackets bound error scattering two-photon waveguide
site:arxiv.org two-photon single photon extraction SPRINT theory ultrafast long pulse fidelity subtraction coherent probability overlap finite pulse length
site:arxiv.org "two-photon" scattering Feshbach nonlinear contact impurity diagrammatic tight binding two excitation lattice stationary operator waveguide qed
site:arxiv.org detection probability limited one photon subtraction multimode coherent pulse fidelity temporal envelope quantum saturating scatterer number probability exact multiphoton
site:arxiv.org "two-photon" "finite" delay arrival waveguide QED cluster decomposition nonlinear part bound incident temporal pulse overlap linear response single-photon formula
site:arxiv.org tight binding discrete impurity two photon scattering hard core forbidden region two bosons semi infinite photon detector absorption two level link wavefunction propagation error boundary truncation
site:arxiv.org photon pair single-photon saturable absorber probability no excitation nonlinear response comparison independent photons ideal threshold probability quantum trajectories
site:arxiv.org Hong Ou Mandel two particle transport at junction coupled optical waveguides two-photon inhibition interaction quantum walk two-dimensional lattice mapping correlations discrete
site:arxiv.org light cone tight binding matrix exponential graph distance error bounds banded matrices truncation quantum walk few particles unbounded occupation local finite system hopping
site:arxiv.org sparse matrix exponential off diagonal truncation proof graph geodesic bounds Benzi Razouk Hochbruck Lubich Benzi simoncini
site:arxiv.org dynamics correlation two-particle photonic quantum walks mapped higher-dimensional lattice interacting particles doublons optical waveguide simulation Longhi
site:arxiv.org two-photon scattering wavepacket pulse optimization simultaneous excited state probability maximum two photon Fock state waveguide quantum optics 2025 2026
~~~
