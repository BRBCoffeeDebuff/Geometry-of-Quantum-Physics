# 70Q · Can a local transverse response be certified on four lines?

31 December 2026 UTC · [Source 35b94170](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/35b9417001fa3a7fb2b47fd56d905fab18a7058c) · [Plan](../RESEARCH_PLAN.md)

## Minimal claim

A transverse projector alone is spatially nonlocal. Replace the scalar normalization of [70P](threedirections.md) by a local squared-curl normalization $B_0(k)=|k|^2 I-kk^T$. Require a cone-supported cosine response with positive semidefinite spectral weights of total $B_0$ and static leading quadratic term at zero momentum for every time. Do quarter-period measurements of the **two-polarization mean** in three dimensions determine every visible frequency? Test four lines with any three independent against three lines and a coplanar degeneracy. Distinguish a causal transfer function from a complete local field theory.

## Literature and scope

* [Chu and Liu, §III](https://arxiv.org/pdf/1902.03294#page=13), [CQG](https://doi.org/10.1088/1361-6382/ab60b6), discuss the causal field and the nonlocal transverse projection. [PRA, Appendix A, especially Eq. (A8)](https://arxiv.org/pdf/1512.02886#page=12), [publication](https://doi.org/10.1103/PhysRevA.93.052117), gives the magnetic field commutator. [26B](../Fields/light.md) uses the Maxwell dispersion already. A curl on each side of a local scalar wave contact produces the present matrix factor. The sum rule remains an assumption for an unknown system.
* [Facial structure of nonnegative ternary quartics, Lemma 6.6](https://arxiv.org/pdf/1110.5169#page=11), arXiv version, studies zeros and line factors. [Norris on acoustic axes](https://doi.org/10.1016/j.wavemoti.2004.02.005), [preprint](https://arxiv.org/abs/cond-mat/0406253), concerns elastic degeneracy. Four points with any three independent form a standard projective frame. The open comparison couples a positive matrix quartic, transversality and the [spatial interpolation bound](onequarter.md).
* Searched Maxwell kernels and causal response, optical and acoustic axes, projective frames, nonnegative polynomials, wave inversions, related references and subsequent work. Full texts where accessible, with some abstracts and citation links. No claim of priority.

## Before calculation

Compare three axial lines and the body diagonal $(1,1,1)/\sqrt3$. Use unit speed, unit radius, delay $\pi/2$. The null has both transverse components at unit speed. Challenge it with a slower half-speed component of matrix weight $L L^T/|k|^2$, $L=k\times\operatorname{diag}(1,-1,0)k$, subtracting that weight from the fast response. Check positivity, locality and the leading term before accepting this control.

Hold out the diagonal, choose the two transverse polarizations uniformly, and use bright probability $(1+C)/2$ for normalized real C. At gain .8 and total bias .005 reject at 2,220 or more bright events of 5,000 independent trials. Demand both worst risks below .001 for this comparison. Calibrate angular alignment, both polarization gains, spatial scale, timing, front and phase separately. Keep all misses.

Check the analytical tensor calculation with independent matrix projections, spectral synthesis, a space-support identity, varied angular density, arbitrary frames and deliberately failed controls. Seed 70017, algebra and refined deterministic error $10^{-9}$, sampling five standard errors. All other variants diagnostic.

## Search log

~~~text
site:arxiv.org transverse projector nonlocal causality Maxwell field strength commutator microcausality Helmholtz transverse part curl curl equal time sum rules response photon
site:arxiv.org causality normalized transverse spectral function sum rule photon dispersion retarded Green function transverse projector Ward identities k^2 nonlocal
site:arxiv.org locality transverse Maxwell electric commutator derivatives massless Pauli Jordan kernel k squared local projector free space
site:arxiv.org "microcausality" transverse spectral density electromagnetic field strength momentum space equal time commutators sum rules causality propagation bound
site:arxiv.org wave dispersion anisotropic electromagnetic transverse spectral functions inverse positivity dielectric causal front Green tensor Maxwell wave operator
site:arxiv.org nonnegative ternary quartic six zeros Hilbert projective design icosahedron spherical quadrature fourth moments
site:arxiv.org "transverse" positive semidefinite polynomial matrix quartic acoustic tensor Maxwell orthogonality syzygy rank isotropy wave equations
"causality" "transverse projector" photon Coulomb gauge k^2 local retarded Green functions commutator instantaneous arxiv
site:arxiv.org "transverse" causality photon Coulomb gauge nonlocal projected field instantaneous physical observables Chu Liu
site:arxiv.org "Pauli-Jordan" electromagnetic field strengths commutators locality electric and magnetic fields Maxwell Wightman momentum
site:arxiv.org image plane polarization "projective frame" 4 points 3 eigenvectors determine linear map projective geometry theorem
site:arxiv.org cross product "acoustic axes" anisotropic waves optic axes quartic zeros degeneracy 4 directions eigenvectors elasticity Christoffel transverse
site:arxiv.org positive semidefinite "matrix polynomial" transverse "acoustic tensor" extremal quartic ternary elasticity zeros rank one convex
site:arxiv.org Maxwell transverse tensor compact support Fourier Green function equal time sum rules B field causality spectral representation dielectric
site:arxiv.org "nonnegative ternary quartics" zeros real projective points Hilbert Gram spectrahedra
site:arxiv.org Chu Liu "acausal" photon transverse traceless gauge electromagnetic causal field
"photon" "transverse" "microcausality" spectral functions HTL equal time transverse commutator Henning
site:arxiv.org "Maxwell" "Pauli-Jordan" electromagnetic tensor spacelike commutators field strengths 2025
"projective frame" projective transformation uniqueness four points dimension two any three independent homogeneous coordinates
~~~
