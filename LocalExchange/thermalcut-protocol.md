# 72T · Can finite thermal preparation cost hide the cut to every power?

1 January 2027 UTC · [Source f040076d](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f040076d120c0141207e01d1c1db37242dbdb44a) · [Plan](../RESEARCH_PLAN.md)

## Exact target

Take the circle and line controls of [72R](smallloops.md). Seek a **single** self-adjoint positive Hamiltonian with compact resolvent and a faithful finite-energy Gibbs state at fixed positive inverse temperature. Require the mean energy of every finite-energy input to stay within a uniform factor (or an affine bound) for translations and ramps in bounded command ranges. Prefer a bound uniform over products with bounded total controls. Test whether all-orders accuracy on that one reference then implies the area law. Require a proof about the infinite system. Test separately the stronger infinitesimal stability condition. No restriction to a conventional quadratic kinetic operator. The pulse generators need not be bounded in the proposed energy norm.

## Prior work

* [72S](movetile-protocol.md) includes the initial searches on relative entropy, substate bounds and fractional regularity. [Van Luijk, Definition 2.5 and Eq. (2.13)](https://arxiv.org/pdf/2405.10259#page=10), [CMP](https://doi.org/10.1007/s00220-025-05282-w), defines the finite output energy condition for a channel. [Definitions 3.1 and 3.4](https://arxiv.org/pdf/2405.10259#page=18) require a uniform infinitesimal growth rate for an evolution. These are different hypotheses. [A later Trotter discussion](https://doi.org/10.1007/s10208-025-09730-w), journal record screened, concerns rates for products of propagators.
* [Actis and Aimar](https://doi.org/10.1515/fca-2015-0046), journal record, and [fractional dyadic diffusion, display before Definition 2.2 and Proposition 2.3](https://arxiv.org/pdf/2303.06694#page=4), [Opuscula Mathematica](https://doi.org/10.7494/OpMath.2024.44.2.157), give the heat weights $\exp(-t|I|^{-s})$ on Haar functions. This is the closest spectral construction. Replace the large intervals spanning a cut by independent constant modes on shells shrinking toward the cut. The resulting density is to be tested against ordinary translations, which move the shells.
* [Seeger and Ullrich, introduction and Fig. 1](https://arxiv.org/pdf/1507.01211#page=2), [Mathematische Zeitschrift](https://doi.org/10.1007/s00209-016-1697-7), review the classical range of Haar bases in Sobolev spaces. The half-derivative threshold, Haar localization and angular discontinuities are established themes. The comparison here requires energy bounds for the modified basis and shifted phase ramps. See [the angle references in 72R](smallloops-protocol.md).
* Followed the search through thermal modular costs, wavelets, translations of fractional operators and recent energy estimates. Some records were accessible only as snippets. No matching phase test found in this screen. This does not establish originality.

## Registered comparison

Assign energy $|I|^{-\alpha}$ to normalized Haar waves on dyadic intervals within each shell and to its constant mode. Use symmetric shells between $2^{-j}$ and $2^{1-j}$ from either end, starting at j equal to 2. Primary $\alpha=1/2$, inverse temperature one in chosen units. Test other exponents .25 and .75, the critical value 1 and a uniform-density thermal control. Compare exact shell sums, direct position arrays and bounded matrix calculations with grids of 64, 128, 256 and 512 points. Preserve truncation bias and report error at the smallest resolved square. Target better than $10^{-5}$ absolute accuracy at the largest grid on the primary dyadic sides 1/2 to 1/8, and $10^{-10}$ for finite matrix identities. Check the uniform energy claim analytically and compare the energy of one translated shell with the largest generalized eigenvalue. Include a deliberately broken control at the stronger infinitesimal rate.

Keep the primary held-out rectangle $(s,t)=(.5,\pi)$, the companion $(.25,2\pi)$ and the same calibrated bypass. The line predicts zero in both, a symmetric circle .5 then zero. A translation-invariant thermal state on the circle should have a uniform diagonal and ordinary edge mass. Test preparation by the fraction within 1/8 of the upper end, distinguishing proposed versus uniform before examining return records. Use 10,000 independent preparations per primary setting and seed 72020. Compare the edge model using the midpoint of the analytic predictions. Use a .25 dark threshold for the primary loop and count all launches. Demand family error below .001 by a two-test union bound, allowing .005 absolute bias in each probability, or record failure. Use five standard errors plus two counts for numerical sampling. Calibrate equilibrium weights, inverses, spatial resolution near the cut, measured energy, phase profile, detector imbalance and missed trials externally. A classical mixture of the same wave packets has identical ideal intensities.

## Search log

~~~text
dyadic fractional Laplacian Haar eigenfunctions eigenvalues diffusion heat kernel dyadic intervals Aimar
site:arxiv.org Haar dyadic fractional diffusion Laplacian eigenvalues scaling wavelets interval
site:arxiv.org energy limited unitary dynamics Shirokov van Luijk energy time group stable energy growth
site:arxiv.org Gibbs state faithful zero of spatial heat kernel at interior cut fractional Sobolev spectral equivalence operator energy limited
piecewise Haar basis fractional Sobolev norms independent partition stable decomposition wavelet dyadic interval multiplication characteristic function translation Hs
site:arxiv.org quantum harmonic analysis phase estimates approximate Weyl relation thermal state finite phase space translation energy-limited
quantum Gibbs state translations unitary heat kernel modular energy Reeh Schlieder relative entropy finite suppression example
site:arxiv.org self adjoint Hamiltonian position measurement angle momentum commutation compact interval fractional Sobolev periodic boundary velocity
site:arxiv.org fractional powers zero extension indicator fractional Sobolev Triebel Haar dyadic Riesz unconditional 2025
site:arxiv.org energy controlled quantum circuit fractional Hamiltonian zooming intervals commutator estimates approximation Trotter convergence example
"energy-limited" "dynamics" van Luijk arxiv "stable" definition bound group growth subsequent works quantum control
"On the structure of the diffusion distance induced by the fractional dyadic Laplacian" heat kernel formula DOI
"haar projection numbers" Seeger Ullrich Sobolev spaces journal DOI
site:arxiv.org "dyadic" "Haar" fractional Laplacian diffusion distance theorem kernel 2026
site:arxiv.org "Gibbs" "fractional Laplacian" discontinuous step energy quantum particle in a ring momentum
site:arxiv.org Reeh Schlieder thermal states counterexample bounded modular energy comparison entanglement spectrum operator quantum
site:arxiv.org "Energy-Limited Quantum Dynamics" Trotter 2026 energy error bounds unitary
~~~
