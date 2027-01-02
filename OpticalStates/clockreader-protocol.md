# 54K · Can a separate phase reference ever restore perfect recovery across vacuum?

30 December 2026 UTC · [Source fb5c87d](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/fb5c87dcc642f92119e2b91ea3d38caed517e125) · [Plan](../RESEARCH_PLAN.md)

## Receiver assumption under test

Take a degenerate quantum output register and an arbitrary channel from a logical qudit to a field with integer photon number. The only extra phase reference is in a known product state, prepared independently of the signal quantum systems with a specified phase convention. Allow the receiver to consume it. The net operation must be invariant under joint time translation of light and reference. Compare exact deterministic recovery with, and without, a finite or lower-bounded ladder reference. Seek a criterion for arbitrary encodings, then an optimal quantitative error for the specific [54I extreme histogram](vacuumcap-proof.md) with a bounded clock. Do not infer a general approximate optimum from one code. Test reference independence, multiple number gaps and a one-photon encoding.

## Nearest prior results

* [Bartlett et al., §IV A Eq. (55) and IV B](https://arxiv.org/pdf/0812.5040#page=11), [published](https://doi.org/10.1088/1367-2630/11/6/063013), already give the partial dephasing of a single-rail qubit with a uniform bounded phase reference, including a relational decoder. [D'Ariano, Macchiavello and Sacchi, Eqs. (8), (23)–(24)](https://arxiv.org/pdf/quant-ph/9812034#page=7), [published](https://doi.org/10.1016/S0375-9601%2898%2900702-6), and [Optimal Probe State for Phase Estimation Under Covariant Measurement, Theorem 3](https://arxiv.org/pdf/2606.18169#page=3), preprint, give the eigenvalue method including a Toeplitz matrix for several harmonics. Treat this optimization as known. The question is which harmonics and cost arise from recovery over all permitted receivers.
* [Marvian and Spekkens, perfectly asymmetric resources, p. 3](https://arxiv.org/pdf/1212.3378#page=3), preprint, explain impossibility of perfect simulation of asymmetric sharp observables with a bounded reference. The present decoder is only required to work on the code. [Woods and Alhambra, Theorem 1](https://arxiv.org/pdf/1902.07725#page=5), [published](https://doi.org/10.22331/q-2020-03-23-245), and [bounded frames in universal correction](https://arxiv.org/abs/2007.09154), [published](https://doi.org/10.1103/PhysRevResearch.4.023107), study approximate covariance and error correction. Check the [ordinary correction condition](silentletter-protocol.md) on the dephased combined system before adding any new axiom. The precise difference sought is a cancellation criterion for an independent token under the same phase and an exact two-gap cost for this example. Searches and citation coverage are selective.

## Comparisons fixed before calculation

Measure fidelity by overlap with a trusted Bell pair after deterministic recovery. First compare with no clock, a uniform ladder, and the one-harmonic sine state. Compare the candidate optimum with direct fixed-total-energy sector decoding and an independent numerical bound. Vary $L=2,3,8$ and clock maximum $M=0,1,2,4,8,16,32,64$. Hold out $L=5,13$ and off-grid $M$. Include random phases, phase scrambling and a message encoded within a single number sector. Tolerances $10^{-9}$ for ideal equalities and $10^{-7}$ for numerical optimization checks. Compare the exact limit with the large-clock approximation at fixed $L$. Record the effect size and a test using no conditioned sample.

## Queries

~~~text
1 recovering exact quantum information finite quantum phase reference reversible channels unknown phase single rail qubit Bob sine optimal entanglement fidelity
2 site:arxiv.org bounded reference frame quantum communication U(1) Bartlett Rudolph Spekkens Turner qubit optimal decoding fidelity phase reference token
3 site:arxiv.org finite energy reference frame phase unitary shift perfect qubit measurements U(1) exact recovery localizable covariant decoder no go asymmetry resource
4 site:arxiv.org correctable algebra quantum error correction reference frames exact symmetry arbitrary phase changes finite dimensional message clocks imperfect covariance
5 site:arxiv.org optimal phase reference quantum states multiple harmonics cost function phase estimation Perron Frobenius eigenvector sine state discrete phase
6 site:arxiv.org finite size reference frame perfect implementation vacuum information superselection single rail quantum erasure phase reference decoder optical energy coherent amplitude
7 site:arxiv.org perfect quantum reference frame finite size no-go exact quantum error correction quantum clocks approximate covariant codes Woods Alhambra 2025
8 site:arxiv.org U(1) superselection communication maximum fidelity bounded size phase-reference states sine eigenvalue qubit teleportation shared particles reference phase resources
9 site:arxiv.org phase estimation optimal state trigonometric cost general cosine harmonics Holevo eigenvalue matrix Chiribella D'Ariano phase shift multiple eigenvalues
10 site:arxiv.org asymmetry perfect measurement symmetric operations impossibility exact discrete continuous phase reference WAY theorem perfectly asymmetric states 2024
11 site:arxiv.org optimal recovery quantum time reference phase information constrained decoder transmission bounded clock quantum communication single rail fidelity 2026
12 site:arxiv.org quantum channel correction partial dephasing reference communication eigenstate quantum clock recoverability exactly covariant channel finite reference system catalytic
13 site:arxiv.org finite quantum reference frame perfect reversibility recover quantum code phase shift arbitrary reference state number superselection bounded size optimal encoding near optimal decoding phase
14 site:arxiv.org modes of asymmetry coherence modes peripheral quantum distinguishability state phase shift monotones finite partial shift trace norm
15 site:arxiv.org covariant quantum error correction phase reference sufficiently asymmetric invariant information dynamics finite clocks exact no-go recovery reference frame symmetric channel 2025
16 site:arxiv.org phase reference coherence quantification mode single shift optimal sine states eigenvalue particle number single rail decoding quantum transmission Bartlett
17 recoverability reversibility quantum channels under twirling auxiliary reference frame exact perfect decoding phase reference error correction finite reference state Knill-Laflamme convolution
18 site:arxiv.org exact finite token quantum communication reference states can perfectly distinguish asymmetric states decoding symmetry superselection disjoint supports pure recovery
19 site:arxiv.org exact perfect recovery information covariant symmetries no-programming continuous finite reference frames channels clock bounded phase reference assistance quantum code deconvolution
20 site:arxiv.org quantum error correction U(1) reference frame assisted dephasing perfect unitary correction decoherence-free subspace bounded size reference frames relational encoding
~~~
