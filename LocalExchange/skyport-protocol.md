# 69R · How many amplitudes must feed one all-sky indication?

31 December 2026 UTC · [Source d9048a42](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d9048a4201f1745881137bfc47f4f60628fde5ff) · [Plan](../RESEARCH_PLAN.md)

## Question

Keep one incoming [helicity](skyturn.md) at fixed frequency. Require a continuous complex-linear response to each incoming line in a fixed space of outgoing success amplitudes. Compare an arbitrary direction-dependent apparatus to a local electric dipole reader with one fixed linear matrix acting on the incident field. All phases and unobserved degrees of freedom on success belong to this space. Does every nonzero response force orthogonal output vectors for some pair of directions? Can two local outputs keep the worst gain above half the best gain? Test equal gains in twelve directions. A final yes/no label does not specify the number of amplitudes.

## Literature

* The [69Q references](skyturn-protocol.md) already give the nontrivial helicity line. [PRL, p. 3 on overlap zeros](https://arxiv.org/pdf/2402.01167#page=3), [published version](https://doi.org/10.1103/PhysRevLett.132.083801), treats zeros when topologies differ in band problems. [Far-field singularities, abstract and p. 4](https://arxiv.org/pdf/1904.09910#page=4), [Laser Photonics Rev.](https://doi.org/10.1002/lpor.202000049), discusses line fields and circular directions in radiation. Take the topological obstruction to a nowhere-zero scalar as prior. Zero projection on a particular circular mode does not require zero total intensity.
* [Husimi zeros and Majorana stars, § on spin, p. 18](https://arxiv.org/pdf/2010.04732#page=18), [AVS Quantum Sci.](https://doi.org/10.1116/5.0025819), gives the spin polynomial viewpoint. [Amiet and Weigert, opening result](https://arxiv.org/pdf/quant-ph/9906099#page=1), [J. Opt. B](https://doi.org/10.1088/1464-4266/2/2/309), imply a fixed spin-one Hermitian effect can be found with nine suitable directions. Uniformity implying a scalar is prior. Use extra antipodal scans for a transparent error bound.
* Searched neighboring antenna, polarization, topological-band, isotropy, coherent-spin and recent optical literature. Crossed electric dipoles and the familiar factor-two turnstile pattern motivate the candidate. The [turnstile source](https://kirkmcd.princeton.edu/examples/turnstile.pdf) was available in search excerpts only. A rotating radiator's total emission differs from the sum of two receive powers at one helicity. The remaining question is the extremum over arbitrary complex rank-two receive matrices and its interpretation for a single coarse report. Coverage was limited to accessible literature, abstracts and citation trails. No priority claim.

## Predeclared tests

Try a real-axis canonical form for a complex null vector. Challenge the half-gain comparison with complex couplings, handedness reversal, direction-dependent gain and unreported output modes. Use independent circular frame and projector calculations, a held-out random sample, angular refinement, and inversion on the three Cartesian axes and their three positive pair bisectors, each with both signs. Compare the best rank-two response to a flat rank-three response and to a flat direction-dependent two-output construction. Seed 69018, algebra tolerance $10^{-9}$ and five standard errors for sampling.

One joint test of fixed rank at most two, with a calibrated reference efficiency .65. Require all twelve empirical rates to be within .03 of .65 from 12,000 independent launches per direction. Missing records count as absence. Allow .005 absolute error separately per direction. Seek a worst-case false rejection bound and miss probability under a flat .65 alternative each below .001, including all twelve settings. Retain any failed rule.

## Search log

~~~text
site:arxiv.org far fields "helicity" optical singularities scattering zeros C points directional scattering electromagnetism multipoles Liu topological defects Poincare Hopf
site:arxiv.org "dark directions" optical theorem universal helicity preservation circular polarization dual symmetric radiation Poincare-Hopf zeros 2026
site:arxiv.org closed surface radiation zeros circularly polarized singularities "helicity" C points optical polarization topology 2025
site:arxiv.org "Majorana" stellar representation zeros Husimi function spin coherent states overlap constellation roots
site:arxiv.org "isotropic antenna" polarization unpolarized electromagnetic radiation sphere electric dipole dual vector field
site:arxiv.org polarization singularities 2026 far-field "C points" multipoles optical reciprocity inverse radiation minimum circular polarization direction scattering total cross section
"helicity" "zeros" polarization singularities invariant nonzero scattering far field directions helicity conservation "Poincaré" photonics Hopf helicity dark 2026
"polarization singularities" electromagnetic scatterers far field direction helicity index C points radiation Poincaré-Hopf universal amount
"helicity" antenna "isotropic" circularly polarized all directions impossibility single polarization antenna null two orthogonal reception pattern
topological obstruction spatial mode circular polarized input zeros Chern number coupling vector bundle Wannier sections transition matrix elements projection singularity topological bands
"dark" "Chern" zeros transition amplitudes optical matrix elements circular exciton winding dipole topological bands trivial reference bundle
site:arxiv.org nontrivial "line bundle" nowhere zero map global sections zero overlap quantum spin detector orthogonal states Chern topology
"orthogonal" "Chern number" necessarily momentum points orthogonal projection overlap zero fidelity topological phase quench Chern insulator
"photon" helicity Chern dual line bundle zeros radiation patterns helicity antenna topological obstruction infrared 2026
site:arxiv.org "overlap" "Chern number" zeros states selection rules orthogonality projection fidelity counting vortices topological order overlap
site:arxiv.org "transition" "matrix elements" zeros topological Chern number obstruction line bundles optical momentum space transition dipole phase singularities
site:arxiv.org "Chern number" "zeros" projection trial orbitals Chern band Wannier null points section bands
site:arxiv.org finite dimensional spin coherent tomography "spin coherent states" informationally complete Amiet Weigert expectation values SU(2) spin observables reconstruction
site:arxiv.org "isotropic" "antenna" isotropic radiator azimuth radiation sphere three dipoles full orientation sensitivity gain tripole minimum directions
site:arxiv.org orthogonal Chern number "topological obstruction" amplitude zeros preprints 2026 tomography wavefunction overlaps topology
site:arxiv.org far-field polarization singularities universal dark direction C points helicity 2025 scattering reciprocity electromagnetic vectoriality
"two dipoles" "isotropic" "3 dB" circular polarization full sphere receiving antenna orthogonal tripole performance pattern half minimum gain
"crossed dipole" "3 dB" turnstile antenna rotating circular polarization isotropic maximum minimum gain axial null diversity unpolarized sphere
"tri-polarized" optimum "minimum" two ports antenna any direction gain bound polarization "tripole" isotropic sensor dipole
"circularly polarized" "isotropic" gain minimum bound two port antennas pure helicity sphere direction radiation total sensitivity
optimal "rank two" spin 1 coherent-state overlap max min Husimi quantumness spherical designs Wehrl uniformity spin-one flat ratio 2025
"isotropic" radiation pattern electromagnetic "best" two orthogonal dipoles near isotropic spherical coverage directivity bounds full solid angle 3dB
~~~
