# 70F · Can a continuous range of frequencies still force a common shift law?

31 December 2026 UTC · [Source 8c6b629f](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/8c6b629f8b944b5bb513092ab7fc1343fd504032) · [Plan](../RESEARCH_PLAN.md)

## Target

[70C](clocklift.md) assumes finite rank. Test one pure trajectory of time or position with stationary matches, possibly infinite rank. Start with compact Fourier support of those **matches**, then try tails whose exponential moments grow at most like the exponential of a polynomial. Construct the analytic continuation of the projector in its Hilbert–Schmidt space. Seek shift invariance of its cyclic traces. Separate an ordinary unitary law from a projective action of translations and test whether two axes must commute. Check the cost of the premise against [70B](cloudloop.md) and a coherent displacement plane.

## Prior art

* [Bochner theorem, Theorem 3.2 here](https://arxiv.org/pdf/1701.06436#page=5), [positive-definite extensions, introduction](https://arxiv.org/pdf/1212.3047), arXiv versions, represent stationary positive kernels by a Fourier measure. [Hadamard factorization, after Definition 2.2](https://arxiv.org/pdf/1712.06322#page=8), [J. Spectr. Theory](https://doi.org/10.4171/JST/290), recalls the entire function theorem. [Paley–Wiener phase retrieval, p. 2](https://arxiv.org/pdf/2103.05937#page=2), arXiv version, uses this for ambiguities. These theorems by themselves act on scalar functions or the real space of projectors.
* [Marvian and Spekkens, Eq. (2) and characteristic functions](https://arxiv.org/pdf/1105.1816#page=3), [Phys. Rev. A](https://doi.org/10.1103/PhysRevA.90.014102), characterize state asymmetry for given representations. The usual spectral theorem, Stone's theorem, Weyl relations, the [coherent state phase formula](cloudloop-protocol.md) and static [cycle equivalence](sharedtime-protocol.md) are prior. Seek a sufficient condition for the existence of the representation from squared matches of one orbit. No inference for arbitrary devices outside that orbit.
* Screened compact spectrum, convolution support, stationary curves, projective representations, quantum clocks, finite order, displacement kernels and isometries. Access limited to indexed material and available full texts, including earlier references and later applications. No priority claim.

## Tests fixed first

Compare continuous uniform and Gaussian spectra, displaced oscillator states on a plane and the multi-tone counterexample of 70C. Check the analytic Fourier law by independent integration, shifted loop phases, behavior of the exponential moments and the tails under refinement. Compare compact circular plane waves to a Gaussian kernel. Include arbitrary gauge phases and a rotated path. Seed 70006, $10^{-9}$ algebra or refined quadrature tolerance, five standard errors for simulated means.

Primary comparison — ordered square $(0,0),(1/2,0),(1/2,1/2),(0,1/2)$. Use the imaginary cycle quadrature of the full states. Compare commuting translations to oscillator displacement $x+iy$. Assume .8 joint efficiency and .01 absolute bias on the mean sign, assign fair signs on absence. Reject the zero imaginary result at 890 positives in 1,600 independent blocks. Require each directional risk below .001. All other tests diagnostic.

## Search log

~~~text
site:arxiv.org quantum mechanical stationary curve time translation complex projective space unitary group lift bounded spectrum positive definite kernel survival probability bandwidth support
site:arxiv.org time translation symmetric quantum clock survival probabilities time covariant symmetry unitary orbit reconstruction kernel compact support time Wigner
"stationary" "bounded spectrum" unitary orbit time evolution projectors distance preserving spectral gap pure-state quantum mechanics projective representation Wigner theorem
site:arxiv.org "phase retrieval" compact support Akutowicz Walther Hofstetter entire functions zero flipping Fourier phase retrieval stability continuity
site:arxiv.org compact spectrum bounded band limited unimodular constant absolute value exponential type entire function modulus constant phase Hadamard Titchmarsh
site:arxiv.org "Bargmann" "Stone" one-parameter projective representation lifts continuous phase unitaries infinite dimensional theorem Hilbert space
site:arxiv.org compactly supported probability measures convolution Titchmarsh support characteristic function Paley Wiener endpoint Fourier
site:arxiv.org matrix valued Bochner kernel stationary maps reproducing Hilbert space analytic vector valued entire positive definite compact support bandlimited trigonometric polynomial time shift
site:arxiv.org time energy translation symmetry quantum evolution survival probability difference distribution spectral measure bounded support
site:arxiv.org time series phase retrieval zero flipping real line compact support entire phase exponential type uniqueness phase modulation parameter continuous
site:arxiv.org "Wigner" "stationarity" one-parameter transformation group transition probabilities spatial rotations continuous homogeneous unitary covariant family of pure states
site:arxiv.org clocks continuous energy band quantum time operator translation degeneracy probability phase estimator Pauli theorem covariant timeline 2026
site:arxiv.org "Bargmann's theorem" lifting unitary representations simply connected Lie group ray representations Stone theorem one-parameter strongly continuous
site:arxiv.org positive definite functions on real vector space Bochner theorem generalized resolvent extension Jorgensen spectral representation Fourier measure
site:arxiv.org translationally covariant rank one projective representation Weyl commutation relation phase space coherent states Euclidean translations noncommuting projective unitary bounded generators
site:arxiv.org overlap modulus projective curve stationary metric unitary covariance coherent states magnetic translation spectral band-limited kernel
"unimodular" "bandlimited" signals pure tone Paley Wiener phase only spectrum compact support entire plane constant modulus signal
site:arxiv.org bandlimited functions modulus one Paley-Wiener unit magnitude exponential form Hadamard bounded signal interval frequencies
site:arxiv.org reconstruction Stone theorem quantum mechanics translation invariant kernel fidelity characteristic functions stationary state overlap group orbits pure quantum geometry
"projective" "positive definite" modulus kernel transition probabilities translation invariant continuous quantum symmetry representation screw lines Hilbert time state
site:arxiv.org quantum clock covariance group characteristic function compact support asymmetry pure states U(1) translation Fourier probability measure Marvian Spekkens
site:arxiv.org bounded entire finite order characteristic function zero free exponential polynomial Hadamard Marcinkiewicz theorem
site:arxiv.org entire functions of finite order zero free factorization Hadamard characteristic function unitary phase Paley Wiener
site:arxiv.org "Bargmann" one parameter ray unitary groups projective lift one parameter unitary groups Wigner strongly continuous unitaries
site:arxiv.org stationary quantum geometry subgaussian overlaps shift invariance pure states Fourier Gaussian tail number distribution coherent state rotations
site:arxiv.org quantum time signal bounded spectrum Paley Wiener dynamics bandlimited frequency Hamiltonian representation energy time parametrized quantum state family
~~~
