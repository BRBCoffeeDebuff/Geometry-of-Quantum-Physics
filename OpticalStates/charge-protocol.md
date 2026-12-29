# 40N · Can the same dilation symmetry survive a payment?

29 December 2026 UTC · [Source 9fefe5c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9fefe5c7aba8f515b02dd02320a6c7644847cb5d) · [Two histories](scaled.md)

## Small claim

The free light generator $G$ scales by $a>1$ under a unitary $V$. A detector generator $C$ is fixed and $G+C$ conserved during receipt by a unitary $U$. Can $U$ respect the same scale change on the light and take a nonzero step on the detector? Compare the two actual orders $VU$ and $UV$. Distinguish equality of detector rates from symmetry of the whole operation. Look for a robust comparison with independent launches and an optional coherent comparison. Keep mechanical energy, angular frequency and action separate.

## Screen

* [40M](scaled-protocol.md) and [40L](doppler-protocol.md) cover dilation and two-order interference. The fact that commuting with two generators implies conservation of their linear combinations is elementary. [Approximate symmetries](https://arxiv.org/abs/1608.02600) bound spectral leakage from small commutators. Here the relevant symmetry defect compares two unitary histories, including a known scale change. The [measurement conservation problem](https://arxiv.org/abs/quant-ph/0112154) asks a different question about an observable incompatible with a conserved quantity.
* [Thermalization induced by quantum scattering, Eq. (22), figure discussion p. 5 and § on narrow packets](https://arxiv.org/pdf/2012.01062#page=5), [work by scattering, Appendix B.2](https://arxiv.org/pdf/2108.13369#page=12), and [later collisional dephasing, p. 3](https://arxiv.org/pdf/2302.06429#page=3) show that different energy payments can be distinguished by separated outgoing packets. That mechanism and the importance of broad waves are prior. Here ask if **the same payment** produces distinguishable residual waves when the order of a scale change is reversed.
* [Classical and measured overlap, Eqs. (1)–(2)](https://arxiv.org/pdf/quant-ph/0508133#page=1) and [the path overlap formula of 40M](scaled-proof.md) already supply the interference inequality. The unresolved application concerns a fixed detector gap, allowed losses, actual total-energy resolution and a sharp comparison of the two orders under equal transfer rates. [38L](payment.md) separates reporting a bit from taking energy.
* Searched dilation-invariant scattering, conservation of several charges, frequency conversion, recoils, collisional models, path distinguishability, and approximate symmetries. Abstracts or public manuscripts as linked. No full citation index. No priority claim.

## Fixed comparison

Use units in which detector step 1 is independently calibrated. Scale 1.1, initial light uniform on $[2,2.04]$, detector at zero, conversion probability 0.7 on both paths. Compare two independent runs with the two orderings before considering a path interferometer. Test sensitivity to finite energy resolution and small out-of-band tails. Use 200 independent trials per order, 1% target size for a single directional test, 0.02 bias budget per observed probability. Controls include no exchange, energy supplied by an external drive, equal elastic rates, phase variation, a broad packet of width 0.4, a wrong calibration and a threshold reached in just one order. Hold out widths 0.065 and 0.22. Use a direct conserving rotation and independent output integration. Require absolute probability agreement within $10^{-9}$ for a boundary-resolved integration. State exactly how much of the previous scale hypothesis is being abandoned if a receiver works.

## Broad-packet screen

The sharp maximum overlap of two translated waveforms of bounded support is already [31B and its prior results](../Retention/gate-protocol.md), including Haagerup and de la Harpe, Theorem 1. See also [later treatment, Theorem 1.6](https://arxiv.org/pdf/1202.3962#page=4) and [finite quantum batteries, Eq. (11)](https://arxiv.org/pdf/1908.10884#page=4). Apply this directly in the frequency coordinate only when each incident frequency has the same transfer probability.

## Queries

~~~text
1 site:arxiv.org scaling symmetry energy conservation forbids transitions system detector dilations photon absorption detector fixed gap affine symmetry time translations
1 site:arxiv.org scale invariant scattering inelastic energy transfer detector internal degrees bound states dilation covariance scale conservation quantum optics absorption
2 site:arxiv.org conservation laws quantum operations approximate covariance energy transfer shift scaling clock work storage translation invariant battery Wigner Araki Yanase apparatus symmetry
2 site:arxiv.org energy conserving unitaries scaling generator covariant operations group dilation quantum thermodynamics internal work energy storage ladder no transition
3 site:arxiv.org scattering operator dilation invariance commutes free Hamiltonian channel thresholds dilations internal energy transfer scale symmetry cross sections photon detector energy deposits
3 site:arxiv.org scale invariant scattering inelasticity particle production factorized scattering S-matrix massless dilation generator fixed mass detector
4 site:arxiv.org quantitative quantum symmetry breaking approximately commuting unitary time evolution Hamiltonian spectral gap transition bound perturbation commutator norm sin theta approximate symmetry degeneracy
4 site:arxiv.org approximate symmetry quantum speed limits approximate covariant unitary commutator dynamical symmetry spectral subspace conservation transition probability
5 site:arxiv.org arbitrary visibility which path duality upper bound Bhattacharyya overlap overlap distributions measurements Englert fidelity path predictability quantum coherence trace distance
5 site:arxiv.org quantum visibility which way detector fidelity lower bound classical fidelity measured distinguishability Englert Uhlmann quantum eraser
6 site:arxiv.org inelastic scattering qubit wave packets kinetic energy conservation transition Kraus operators shifted outgoing wavepacket work coherence scattering collisional thermodynamics
6 site:arxiv.org wave packet width internal energy exchange inelastic scattering coherence quantum systems energy conserving collisions unitary transition resolved narrow packets
7 site:arxiv.org interfering orders frequency conversion delay scaling Doppler energy shift fixed frequency translation noncommuting photonic switch frequency bin which way spectral distinguishability
7 site:arxiv.org Doppler scaling photon subtract frequency Raman shift interference order frequency conversion frequency translation frequency scaling spectral overlap quantum pulse
8 site:arxiv.org conservation laws commutation covariant scattering additive conserved charge local noncommuting symmetries interaction imposes conservation entire group generated Lie algebra covariance resource theory non-Abelian charges
8 site:arxiv.org spontaneous symmetry Lorentz boost invariant interaction conserve energy momentum target scattering photon atom recoil detector no go local operations
9 site:arxiv.org narrow broad wave packets scattering repeated interactions collisional thermostat Barra Esposito Jacob Parrondo energy transitions coherence threshold width thermalization scattering
9 site:arxiv.org quantum collision thermostat quantum maps narrow wave packets stationary scattering energies qudit Jacob Parrondo Esposito
10 site:arxiv.org Fuchs Caves fidelity minimum Bhattacharyya coefficient POVM fidelity overlap statistical distance quantum states measurement theorem
10 site:arxiv.org fringe visibility detector fidelity which path Englert inequality generalized interferometer detector overlap visibility fidelity Banaszek
11 site:arxiv.org numerical radius nilpotent translation operator overlap time finite width interval autocorrelation shifted function Haagerup de la Harpe triangle support maximum correlation
11 site:arxiv.org maximum overlap shifted wavepacket limited energy ladder reference frame catalytic coherence sine state cos pi phase optimal energy conserving quantum battery
12 site:arxiv.org optimal state finite quantum battery overlap translation by gap coherence energy conserving operation shifted target sine state Ozawa Chiribella energy requirement
12 site:arxiv.org communications autocorrelation compact interval shift constrained maximum finite support overlap cosine numerical radius quantum pulse
~~~
