# 44S · Can the least-energy surface predict a binary fringe?

30 December 2026 UTC · [Source 45d8c9c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/45d8c9cd1c7bc1c9a9e20de059a04b8464e14ff0) · [Plan](../RESEARCH_PLAN.md)

## Screen before extension

Translate the waveform construction of [33G](../ActionScale/boundary-proof.md) and [36H](clock-proof.md) to a dimensionless yes contrast $C(t)=2P(t)-1$ on a phase dial. Study its normalized harmonic filling energy $\sum_{n\ne0}|n||C_n|^2$. Is the minimum the cosine under reversal symmetry, perfect matches and exact local calibration? Compare fixing $C=\cos t$ within radius $\delta$ of both ends to fixing only the infinitesimal quadratic coefficient. If the answer fails, find what is actually predicted at 60°. Separate specifying a signed phase from observing a probability.

* The harmonic trace norm, logarithmic capacity of small planar sets and harmonic extension are prior mathematics. See the [extension sources](../ActionScale/boundary-protocol.md), [Björn, Björn and Lehrbäck, §1](https://arxiv.org/pdf/1312.1668#page=2), [Math. Z.](https://doi.org/10.1007/s00209-016-1797-4) for annular capacity estimates and [Parini and Ruf](https://arxiv.org/abs/1607.07681), manuscript on critical fractional Sobolev norms. Point evaluation in a critical trace norm needs special care.
* [Hakula, Quach and Rasila, §2.1, Eq. (2)](https://arxiv.org/pdf/1103.4930#page=3), [J. Comput. Appl. Math.](https://doi.org/10.1016/j.cam.2012.06.003) use alternating fixed and insulated arcs with constant data to find a conformal modulus. [Eremenko, pp. 2–3](https://www.math.purdue.edu/~eremenko/dvi/jet.pdf#page=2), lecture notes, points to the Keldysh–Sedov method for alternating real and imaginary boundary data. This is a classical mixed boundary problem. Try the Joukowski coordinate and a complex derivative for the specified **nonconstant** calibrated data on the fixed arcs.
* [Deng, Sun and Wei, Theorem 1.3](https://arxiv.org/pdf/2107.08521#page=4), later work and the [36H literature screen](clock-protocol.md) cover degree and half-harmonic circle maps. [43K](foldcopies-proof.md) also uses both signed quadratures. [43W and related studies](winding-and-selection.md) concern different boundaries. [44Q](endbands-proof.md) addressed classical mutual information on the sphere. Compare [De Raedt et al., Eqs. (11)–(13)](https://doi.org/10.1016/j.cpc.2005.12.013) on a Fisher cost. Other angular costs must not be silently identified with harmonic filling.
* Searches extended through capacity, complex analysis, electrode problems, later degree studies and probability reconstructions. Several texts were available only as preprints or excerpts. No claim of a new method or of priority for this example.

## Frozen checks

1. Compare a balanced ideal single-quantum interferometer and normalized coherent-wave intensity with an independent binary draw, both giving $P=(1+\cos t)/2$. Require a continuous even contrast with $C(t+\pi)=-C(t)$, range $[-1,1]$, and exact matches. Separate a local quadratic onset, exact bands of positive radius, bounded calibration noise, and a separately supplied unit vector with the same symmetry. Count the extra assumptions and check smoothness.
2. Compute the minimum and the held-out value at $\pi/3$ for $\delta=\pi/12$. Include $\pi/6$, near-zero radii and the full-calibration limit. Test the analytic expression by an independent unconstrained Fourier-grid solver on the free arcs, refining the grid. Target $10^{-7}$ for resolved integral checks and .003 for the primary extrapolated probability. Include deliberately broken controls such as minimizing a local gradient instead or imposing one harmonic. Retain numerical limits.
3. One prospective binary decision only, at $\pi/3$, allowing aggregate .005 systematic probability error per model with conditional size and miss probabilities below .01. Keep all launches. No claims about the physical implementation of surface minimization or observed data.

## Queries

~~~text
1 site:arxiv.org fractional Sobolev W 1/2 2 circle points zero capacity logarithmic cutoff critical harmonic extension trace Dirichlet energy
2 site:arxiv.org Moser Trudinger fractional H 1/2 dimension one logarithmic cutoff functions annuli fractional capacity Moser sequence
3 site:arxiv.org capacity boundary electrodes disk harmonic extension energy scalar obstacle mixed Dirichlet Neumann circular arcs minimizer capacity two antipodal arcs
4 site:arxiv.org Malus law deriving probability by minimizing Dirichlet integral energy on circle phase response harmonic energy least action polarization probability
5 site:arxiv.org qubit Born rule minimal Sobolev norm Dirichlet energy harmonic extension angular response binary detector relative phase Fisher information minimum
6 site:arxiv.org half harmonic maps circle stability Blaschke degree one trace energy fractional Sobolev Fourier degree circle angular antipodal
7 site:arxiv.org smallest energy extension trace fractional Sobolev functions oscillation critical boundary point capacity planar disk Dirichlet trace condenser
8 Malus law derivation minimum energy harmonic boundary contrast binary response circle measurement polarization antipodal probability variation calculus
9 site:arxiv.org point capacity critical logarithmic Sobolev H^1/2 cutoff function critical seminorm capacity points Moser function 1 dimension Parini Ruf
10 site:arxiv.org critical fractional capacity annuli logarithmic point estimates Sobolev Bjorn Bjorn 2023
11 site:arxiv.org capacity disk boundary electrodes modulus quadrilateral two arcs mixed boundary Dirichlet Neumann conformal mapping unit disk elliptic integrals
12 site:arxiv.org fractional Laplacian Dirichlet problem interval exterior data explicit Poisson kernel harmonic measure Cauchy process half laplace power ball Green function
13 site:arxiv.org circle half Laplace operator fractional harmonic extension constrained boundary interval Dirichlet solution conformal mapping arcs
14 site:arxiv.org fractional Laplacian on sphere conformal covariant circle Poisson kernel Cauchy process fractional factorization interior interval
15 site:arxiv.org Schwartz Christoffel mixed Dirichlet Neumann problem upper half-plane two intervals electrodes finite Hilbert transform slit potential linear boundary two plates
16 site:arxiv.org electrostatics coplanar strips odd linear external field complex potential two disjoint intervals elliptic integrals inverse logarithmic equilibrium densities small gaps
17 site:arxiv.org mixed Dirichlet Neumann conditions harmonic functions multiple intervals Keldysh Sedov formula conformal mapping upper half plane problem explicit
18 site:arxiv.org finite Hilbert transform union intervals analytic solution square root polynomial endpoint integrals singular integral equations electrostatics
19 site:arxiv.org planar logarithmic potential Chebyshev constant equilibrium two intervals field linear weighted equilibrium measure square root projection ellipse
20 site:arxiv.org conformal dipole uniform electric field parallel two conducting strips potential coplanar finite strips capacitance elliptic integral induced charge
21 Keldysh Sedov formula mixed problem prescribing imaginary real parts alternating intervals analytic function Riemann Hilbert problem fluid impact solution
22 Zaremba problem alternating Dirichlet Neumann arcs disk complex plane explicit solution integral kernels Riemann Hilbert problem mixed boundary conditions general data square root
23 site:arxiv.org Keldysh Sedov mixed boundary jet plate velocity problem solution square root complex potential fluid impact Dirichlet
24 mixed Dirichlet Neumann problem unit disk alternating arcs complex explicit solution Green function two electrodes mixed Zaremba Laplace theorem
~~~
