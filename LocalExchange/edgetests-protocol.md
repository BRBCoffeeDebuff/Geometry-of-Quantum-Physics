# 76Y · How many exact preparations replace a continuum of threshold tests?

1 January 2027 UTC · [Source 314cef40](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/314cef40849de6d14cae045da5de3e239d6058ad) · [Plan](../RESEARCH_PLAN.md)

## Screen first

The claim concerns [one autonomous polynomial contact](onefixedcoupling.md). Can a fixed number of paired measurements at the two threshold circles force continuous exchange? Count relative parameters at fixed degree. Compare exact readings, small errors on bounded sets, and removing the strength bound. Do not treat comparator signs as equalities.

* [Sontag, Theorems 1 and 2](https://arxiv.org/abs/math/0111135), [J. Nonlinear Science](https://doi.org/10.1007/s00332-002-0506-0), gives $2r+1$ generic experiments for pairwise analytic identifiability. **Closest theorem** [Amir et al., Appendix A, Theorem A.2, Eqs. (13)–(14)](https://proceedings.neurips.cc/paper_files/paper/2023/file/84b686f7cc7b7751e9aaac0da74f755a-Paper-Conference.pdf#page=14), NeurIPS 2023. For testing membership in the common zero set use dimension plus one. Their Theorem 3.4 instead tests pairs. Use their full result directly. This is an application with a specific physical zero set.
* [Cârstea, Theorems 2.3, 3.1, 4.3](https://arxiv.org/abs/2605.06354), preprint, uses the classical Łojasiewicz distance bound for finite-dimensional analytic inverse problems. We only need the distance inequality for a scalar loss on a compact parameter set. Transfer can be unique when the parameters are not. Constants need not be practical.
* [System aliasing, Theorems 1–3](https://arxiv.org/abs/1605.06973), preprint, discusses matrix logarithm ambiguity. [Recurrence in Floquet dynamics, introduction and §2](https://arxiv.org/abs/2508.09933), [Quantum](https://doi.org/10.22331/q-2026-04-20-2074). [Nonlinear directional coupler](https://arxiv.org/abs/physics/0311030), [Optics Communications](https://doi.org/10.1016/j.optcom.2003.12.056), is a specific optical example. Here vary total action at fixed time. Public texts, preprints and indexed excerpts. No priority claim.

## Registered comparisons

Keep the threshold at one and measure at $x=1$ and $c=1$ at common total and relative phase. Compare literal exchange, a quartic generator with speed affine in total, a noncommuting quartic perturbation, the analytic change of variables in 76X, and bounded versus unbounded strength. Use a rational grid as a deliberate bad control, independent continuous settings as a check, and one fixed total. Avoid claiming that numerical rank proves a global theorem. Compare direct integration with an exact matrix solution and a separate sphere formulation. Tolerance $10^{-8}$ after refinement. Seed 76025.

One diagnostic for the alias control. On independent fresh launches draw total uniformly on [1.2,1.8] and the split and phase uniformly on its sphere. Use paired shifted scales of width two under [76V](betweenlines.md). Compare perfect transfer with an error giving at least .06 double flags. For 2,000 trials allow .005 total systematic rate error, .001 one-sided risk, .001 joint calibration risk, power target .95. Test 20,000 campaigns. Other cases exploratory. The generic theorem alone makes no fixed numerical precision claim.

## Search log

~~~text
resonant two mode quartic Hamiltonian finite time near swap action error threshold labels polynomial rigidity measurement stability
nonlinear optical coupler bichromatic beam splitter two mode Josephson tomography characterize quartic Hamiltonian population imbalance phase measurements finite
perturbation spin precession Bloch sphere quadratic nonlinear spin Hamiltonian finite reconstruction latitude population dynamics frequency harmonics
Hamiltonian learning from coarse grained one bit observation classical spin Bloch sphere binary threshold
one bit compressed sensing sign measurements on sphere uniform wedge probability hyperplane angular error Grothendieck
site:arxiv.org quantitative stability continuous dependence zeros Lojasiewicz restricted analytic finite dimensional parameters compact subanalytic distance inequality
site:arxiv.org spin dynamics tomography few settings measure quadrupole Fourier phase sphere Hamiltonian identification cubic optical contact
site:arxiv.org approximate swap classical nonlinear directional coupler power dependent coupling transfer nonlinear switching Kerr interaction
site:arxiv.org first-order perturbation nonlinear classical Hamiltonian finite time propagator interaction picture averaging bounds Gronwall
site:arxiv.org spherical polynomial samples latitudes Fourier interpolation harmonics few circles polynomial sphere quadrature
finite witness theorem real analytic generically injective determination functions Amir Gortler semi algebraic neural moments
site:arxiv.org finite witness theorem analytic functions non polynomial functions finite measurements dimension subanalytic Łojasiewicz
Sontag 2r+1 experiments suffice parameter identification analytic differential equations theorem 2002
site:arxiv.org phase retrieval finite witness theorem generic real analytic family point cloud injective moments Holder stability
site:arxiv.org tame inverse problems stable measurements Łojasiewicz subanalytic compact analytic map Hölder stability embedding
site:arxiv.org identifiability Hamiltonian learning finite number of experiments generic analytic systems Sontag
site:arxiv.org Hamiltonian learning threshold queries coarse grained output projective dynamics finite measurements
Lojasiewicz inequality compact set zeros containment functions real analytic theorem explicit inequality references
site:arxiv.org analytic zero set finite sampling characteristic functions injectivity finite witness Hölder stable functions
"For differential equations" "experiments" Sontag DOI 2r+1
"finite witness theorem" Amir applications equality finite witness generalization 2025 2026 Hölder stability
"restricted analytic" stability polynomial systems parameters "finite witness" measurements spatial evaluation
"finite witness" "Lojasiewicz" analytic combinatorial neural moment estimates
aliasing Hamiltonian learning times unknown bounded spectrum two incommensurate sample times recurrence continuous-time system identification
system aliasing temporal sampling lower bound inverse matrix exponential continuous time system reconstruction Nyquist
site:arxiv.org Hamiltonian learning aliasing irrational times Poincare recurrence finite measurements unbounded strength
site:arxiv.org "quantum recurrence" theorem simultaneous approximations dynamics torus finite Hamiltonians
site:arxiv.org state transfer time recurrence large frequencies simultaneous times quantum system identification bounded Hamiltonian
~~~
