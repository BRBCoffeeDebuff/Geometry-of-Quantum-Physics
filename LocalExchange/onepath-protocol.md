# 63V · Can one empty port and one delay force the action of a wave?

31 December 2026 UTC · [Source 6834eb3d](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/6834eb3d92087660762bd3bbc8472ebae27ee60a) · [Plan](../RESEARCH_PLAN.md)

## Smallest target

[33Y](../ActionScale/boost-proof.md) takes a quadratic form as input. [36H](../OpticalStates/clock-proof.md) uses a balanced mixer with arbitrary waves in **both** inputs on a circle. Try to use only conservation of a real nonnegative cost through one fixed delay interferometer with an empty input for every band-limited plane wave. Allow time shifts and all collinear Doppler changes, with ordinary energy stability on each compact band away from zero. Test whether this forces the entire form without assuming scalar attenuation, phase invariance or a particular amplitude exponent.

## Prior work and difference

* [Jordan and von Neumann](https://doi.org/10.2307/1968653), Annals of Mathematics (1935), give the parallelogram criterion. Using two independent illuminated arms would supply that identity almost directly. Here the second copy is a time shift of the first. [33G](../ActionScale/boundary-proof.md) already connects the target to a harmonic boundary cost.
* [Bauer and Bernard, p. 2, ii–iii](https://arxiv.org/pdf/1106.4953#page=2), [Physical Review A](https://doi.org/10.1103/PhysRevA.84.044103), and [Ballesteros et al., Assumption 2.1 and Theorem 2.2, Eqs. 11–12](https://arxiv.org/pdf/1706.09584#page=6), [Contemporary Mathematics](https://doi.org/10.1090/conm/717/14452), cover inference from repeated indirect quantum measurements, including compact continuous spectra in the second work. They use conditional probability laws and the quantum measurement framework. Take the separation idea, with no inference here that a physical collapse or a distribution of records occurs.
* [Choi et al., Eqs. 1–3](https://arxiv.org/pdf/2009.04092#page=2), [Physical Review Letters](https://doi.org/10.1103/PhysRevLett.127.040505), use the cosine filter of controlled time evolution to select energies. We must keep **both** outputs at every step. Searches also covered orthogonally additive functionals and later citations. Disjoint additivity is the intermediate question here, not a hypothesis. No priority claim from this public search.

## Design before derivation and computation

Take real fields specified by complex positive spectra $f$ with energy norm $\|f\|_2$. Assume
$|C(f)-C(g)|\le L_K(\|f\|_2+\|g\|_2)\|f-g\|_2$ on each fixed band $K$. This is stronger than continuity. Test whether repeated splitting separates disjoint frequency intervals in aggregate, then whether a single narrow rectangle fixes the amplitude law. Check a cost proportional to $(\int |f|\,d\log\omega)^2$ and, without boosts, frequencies aliased by a fixed delay.

Use unit delay and two equal log-width rectangles centered geometrically on $\pi/3$ and $2\pi/3$, half log-width 0.04. Keep an upper copy translated by $2\pi$ and another narrow gap as controls. Compute the output overlap by direct complex propagation, with binomial grouping as an independent check through depth eight. Check energy and action to $10^{-9}$, refine spectral mesh separately to a change under $10^{-7}$. Standard waves and single-excitation amplitudes have the identical linear splitting. Score an additive **total**, not normalized counts. At 1% absolute error per normalized total, a discrepancy above 0.04 challenges a conservation law. No universal calibration follows from observing only fields.

## Search log

~~~text
site:arxiv.org cascaded unbalanced Mach Zehnder interferometer frequency sorting cos squared measurement resolution photonic frequency bins demultiplex
site:arxiv.org repeated quantum nondemolition measurement collapse observables Bauer Bernard information relative entropy repeated readout photon number cos
site:arxiv.org orthogonally additive functionals on Lp spaces continuous homogeneous representation disjoint support integral representation Hammerstein theorem
site:arxiv.org invariant functional lossless beamsplitter vacuum port alone quadratic Born rule derivation quantum unitarity norm conservation interferometer
site:arxiv.org Born rule probability invariant conservation repeated experiments interferometer gambler ruin relative frequencies disjoint supports powers weights derivation 2026
site:arxiv.org action photon number norm uniquely determined Maxwell dilation Lorentz invariant photon number nonlinear invariants empty port beam splitter repeated weak measurements
"orthogonally additive" "Lp" continuous functional theorem representation integral theorem disjoint supports nonlinear functional Mizel representation
site:arxiv.org "interleaver" "frequency" photonic delay Mach-Zehnder frequency bins even odd entanglement interleaver equation
site:arxiv.org "frequency" "sorting" photons cascaded interferometers timing temporal modes Mach Zehnder wavelength demultiplexing network
site:arxiv.org repeated non demolition measurements continuous spectrum convergence posterior 2026 Bauer Bernard Ballesteros
"disjointly additive" functionals Lp nonlinear representation theorem Mizel Sundaresan DOI additive
site:arxiv.org repeated binary filters frequency discrimination phase estimation Bayesian eigenstate filtering cosine Rodeo algorithm probability overlap scaling 2026
"Non-demolition measurements of observables with general spectra" doi Ballesteros journal general spectra followup
site:arxiv.org "Non-demolition measurements of observables with general spectra" 2026 indirect identifiability repeated nondemolition general spectra
~~~
