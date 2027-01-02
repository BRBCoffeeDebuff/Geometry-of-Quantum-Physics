# 70C · Can a time-independent wave equation follow from distances along one history?

31 December 2026 UTC · [Source 91d14d06](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/91d14d065cc6c574b4f07d527d89420b43999dff) · [Plan](../RESEARCH_PLAN.md)

## Claim to challenge

Return to the time geometry in [60D](angles.md). Given a continuous pure history on a real open interval, suppose that all pair angles depend only on time difference. Allow the surrounding space to be arbitrary, but bound the rank of the measured squared-overlap kernel. Seek a representation on that history by one fixed frequency generator. Compare elapsed time, shortest ray angle and accumulated length. Test whether positivity of the distance kernel is enough. Check homogeneous isotropic spatial analogues in dimension at least two. Remove finite rank with a multi-tone oscillator version of [70B](cloudloop.md).

## Originality check

* [Andersson and Carlsson, Eq. (1.3) and Theorem 7.1](https://arxiv.org/pdf/1506.05566#page=2), [published](https://doi.org/10.1007/s11785-016-0596-6), characterize finite rank positive Toeplitz kernels by finite sums of characters. This gives an action on the real space of projectors. Lifting a single curve of pure projectors to vector dynamics is a separate question. [Goloshchapova, Malamud and Zastavnyi, Theorem 3.6](https://arxiv.org/pdf/1701.06436#page=5), arXiv version, implies nonconstant globally radial positive definite kernels in two or more Euclidean dimensions have arbitrarily large rank. Give the local proof using the first result.
* [70A and its screen](turnloops-protocol.md) cover the finite rotation case and cyclic equivalence. The usual one-parameter unitary group theorem starts with unitaries. The prior [60D example](angles.md) and [phase retrieval, Theorem 2.2](https://doi.org/10.1093/imaiai/iaw018) show why determining a particular spectrum from magnitudes would be too strong. The [cycle readout, Fig. 1b](https://doi.org/10.1088/1367-2630/ad1a27) measures phase separately.
* Searched earlier, adjacent and recent work on stationary Hilbert helices, invariant distances, spectral reconstruction, positive kernels, translation symmetries, projective trajectories and Hamiltonian orbits. Some older helix results and textbooks were available only in excerpts. No priority claim. Compare to standard complex wave motion, which immediately implies stationarity on each fixed orbit. The input Born metric and the identification of the time parameter are retained.

## Prospective checks

Recover a generator on projector space from a short segment and predict held-out times, including noncommensurate frequencies. Compare direct exponentials with local translation extrapolation. Vary the step, use a smooth clock distortion, a sampled alias, the two histories of 60D, a proposed stationary kernel with gaps 1 and 3 only, and finite angular sums approaching an isotropic field. Test the oscillator trajectory $\alpha(t)=(a\cos t+ia\cos 2t,a\sin t,a\sin 2t)$ with $a=1/\sqrt8$. Seed 70003. Exact comparisons $10^{-9}$ and five standard errors on sample means.

Primary comparison — cyclic product at $0,\pi/2,\pi$ and the same triple shifted by $\pi$ in normalized time. Randomize between first and shifted, measure the imaginary quadrature with reversed sign for the first, preserve absences with unbiased signs. Assume .8 joint efficiency, .01 absolute bias on mean sign. Reject equal mean loop quadratures at 3,195 or more positive signs in 6,000 independent triples. Require both risks below .001 for the named rival or withdraw the design. All other checks diagnostic.

## Search log

~~~text
site:arxiv.org "stationary" transition probabilities Wigner time evolution transformation survival probabilities orbit Stone unitary representation stationary pure state curve Frenet
"stationary transition probabilities" "unitary" pure state one parameter group orbit time differences homogeneous Wigner orbit quantum theory state
"stationary transition" overlaps "unitary" Gram matrix trajectory time translations stationary quantum evolution Wigner distance only
site:arxiv.org Schoenberg stationary curves Hilbert space helical curves translation invariant distances finite dimension von Neumann screw lines two point homogeneous
"helix" "quantum" stationary orbit unitary time evolution geometric phase Bargmann states stationary distance Hilbert space Frenet curvatures
site:arxiv.org finite-dimensional representation Poincare translations rotations finite dimension trivial Euclidean group continuous unitary representation translations no-go
"stationary" "finite rank" isotropic covariance kernel on Euclidean space constant translation rotation finite rank spectral measure Bochner radial
site:arxiv.org time independent Hamiltonian reconstruction from survival probability phase retrieval autocorrelation homometric spectral measure quantum
site:arxiv.org translation invariant quantum kernel stationary absolute square inner product Hamiltonian orbit irreducible feature map spectral representation unitary generator
site:arxiv.org time translation invariance quantum speed limit stationarity quantum orbit curve survival probability distances time Hamiltonian unitary homogeneous projective symmetry 2026
"stationary" "transition probabilities" curves projective Hilbert space orbit translation unitary operator law time shift unitary reconstruction overlaps Wigner theorem Berg
"isometric" "stationary curves" Hilbert space screw line von Neumann Schoenberg spiral translations unitary representation proof time differences
"Schoenberg" screw curves Hilbert space screw line translation invariant distance theorem von Neumann helix rotation finite Euclidean
"transition probability" "unitary orbit" "stationary" projective space curve homogeneity survival probabilities Bargmann overlap kernels time evolution Fubini Study time differences
site:arxiv.org finite rank difference kernel Anselone Korevaar local translation invariant subspaces finite dimensional continuous exponential polynomial interval Toeplitz positive definite
site:arxiv.org "Hamiltonian" time independent reconstruction trace survival probabilities energy spectrum spectral phase retrieval autocorrelation spectrum gap superpositions
site:arxiv.org Schoenberg Bochner strictly positive definite radial functions Euclidean dimension greater than one Konstantinov Goloshchapova strict positive definite radial kernels
site:arxiv.org continuous projective unitary representations of real line finite dimension lift Stone Bargmann Wigner theorem quantum mechanical symmetry group
"Born" "autocorrelation" stationary transition probability measure Bochner cosine difference frequencies unitary spectral gaps necessary sufficient positive definite quantum motion
"positive definite" "survival probability" no Hamiltonian representing given survival probability autocorrelation difference quantum characteristic functions
"finite rank" "positive" Toeplitz truncated correlation exponential sums Andersson Carlsson multidimensional general domains arxiv
site:arxiv.org "translation invariant" spaces exponential polynomials finite-dimensional Anselone Korevaar translation local distribution theorem
site:arxiv.org "time" "Bargmann invariant" Hamiltonian time independent quantum states transition probability equally spaced times orbit Schrödinger evolution spectral reconstruction
site:arxiv.org "geometry" "time-independent Hamiltonian" curve quantum state geodesic curvature torsion time invariance non-stationary state reconstruction orbit
"energy differences" survival probability quantum reconstruct two spectra phase retrieval Fourier positive probability autocorrelation homologous sets collision frequencies overlap
"positive definite" autocorrelation of a probability measure independent identically distributed difference distribution positive definite characteristic nonnegative square root divisibility Bernoulli
site:arxiv.org "survival probability" positive cosine Fourier coefficients inverse problem quantum mechanics frequencies overlaps unitary
"restricted" finite dimensional translation invariant positive kernel shift invariant isometric immersion quantum stationary trajectory 2026 Hilbert
~~~
