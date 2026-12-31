# Note 23A · What can one phase dial reach?

Prior work, 27 December 2026 · [Plan](../RESEARCH_PLAN.md) · [Input revision 73bac42](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/tree/73bac42b0a377558b117c2d30c0b6f3f06e7af76)

**Smallest proposed comparison.** Give a two-path system a Euclidean ball of states, a fixed path analyzer, calibrated sharp binary tests and a continuous periodic reversible control preserving the path odds. From one balanced pure seed, what is the highest possible worst-target return probability as a function of the dimension? How close can the dial's own return statistics come to isotropic preparation? Include arbitrarily fast integer harmonics. No assumption of spacelike separation, tensor products or local operations in separate arms.

## Closest results

The screen used public publications, arXiv texts and web and scholarly search. Equation references use the linked manuscripts. I followed the phase group work into the two-arm reconstruction and later rotation-box and circuit work, checked the mathematical equivalents under torus actions, orbitopes and spherical designs, and followed the experimental phase-order test through its published critique and reply. This is a targeted comparison, with incomplete citation access and no claim of priority.

| Location and status | Overlap and remaining question |
|---|---|
| [Garner et al., Eqs. 2–3 and §5.3](https://arxiv.org/pdf/1304.5977), [New J. Phys.](https://doi.org/10.1088/1367-2630/15/9/093044) | A phase transformation preserves all probabilities for a specified measurement. This permits a group larger than one control. |
| [Garner, Müller & Dahlsten, A1–A3, Theorems 1–2](https://arxiv.org/pdf/1412.7112), [Proc. R. Soc. A](https://doi.org/10.1098/rspa.2017.0596) | Closest physical theorem. They assume reachability at fixed path probability using pairs of local groups. Exchanging the order of spacelike operations constrains those groups. With identical groups their list includes classical, real and complex bits. With isomorphic groups the quaternionic bit survives. Our single periodic control is a restriction on the controls. Exact reachability is a familiar issue. Seek a quantitative deficit when reachability fails. |
| [Sanyal, Sottile & Sturmfels, Eq. 5.1 and Lemma 5.1](https://arxiv.org/pdf/0911.5436#page=21), [Mathematika](https://doi.org/10.1112/S002557931100132X) · [Barvinok & Blekherman, Theorem 2.2](https://arxiv.org/pdf/math/0312268), manuscript consulted | An orthogonal circle orbit splits into rotating planes. The convex hull is a Carathéodory orbitope up to affine isomorphism. The enclosing ellipsoid encodes component lengths. Rescaling these away changes the metric on the physically normalized unit ball. Our objective is the minimum support in a unit direction and its optimum over integer frequencies. |
| [Bukh & Karasev, Theorem 2.2](https://arxiv.org/pdf/1212.5351#page=3), [Bull. London Math. Soc.](https://doi.org/10.1112/blms/bdt088) | A fixed positive separation from any torus orbit for the sphere in a three-dimensional subspace, even inside a larger space. We take the whole transverse sphere and seek a sharp dimension-dependent constant for a single periodic subgroup. |
| [Aloy et al., Lemma 2 and following spin-half example](https://arxiv.org/pdf/2312.09278#page=8), [Commun. Math. Phys.](https://doi.org/10.1007/s00220-024-05123-2) | Angular responses are trigonometric polynomials at bounded spin. Here the probe is its own matched analyzer. Its real autocorrelation has nonnegative cosine weights. No common spin cutoff assumed for the mathematical bound. |
| [Müller, Dahlsten & Vedral, Lemma 13](https://arxiv.org/pdf/1107.6029#page=15), [Commun. Math. Phys.](https://doi.org/10.1007/s00220-012-1605-x) · [Nakata et al., opening definition of phase-random states](https://arxiv.org/pdf/1111.2747), [Phys. Rev. A](https://doi.org/10.1103/PhysRevA.86.012301) | Isotropic second moments and random phases at fixed magnitudes are established. Test the fourth return moment of one random clock setting shared by four independent launches. |
| [Mohammadpour & Waldron, Theorem 2.2](https://arxiv.org/pdf/2308.02499), [J. Approx. Theory](https://doi.org/10.1016/j.jat.2024.106047) | Characterizes polynomial averages for every orbit of a finite unitary group. We want a numerical lower bound for one real orbit under a continuous circle, with a fixed test axis. |
| [Procopio et al., Fig. 1](https://arxiv.org/pdf/1602.01624), [Nat. Commun.](https://doi.org/10.1038/ncomms15044) · [Adler, scattering argument](https://doi.org/10.1103/PhysRevA.95.060101) · [reply](https://doi.org/10.1103/PhysRevA.96.036101) | Tests commutation of particular physical phases. The critique concerns which scattering phases can be observed. No use of those data to infer all accessible state dimensions. |
| [Krumm & Müller, Theorem 1](https://arxiv.org/pdf/1804.05736#page=5), [npj Quantum Information](https://doi.org/10.1038/s41534-018-0123-x) | With local tomography, no signalling, full local rotations and connected reversible composition, nontrivial interactions between balls force dimension three. Reserve those extra assumptions for the composite case. |
| [Barnum, Müller & Ududec](https://doi.org/10.1088/1367-2630/16/12/123029), abstract and discussion of energy observability · [previous qubit control](../PhaseRouting/FollowUp/qubit-control.md) | Existing routes using energy or importing unitary dynamics. This comparison gives no generator-to-energy conversion. |

**Decision.** Treat the exact qualitative dimension restriction, spherical parameterizations, rotational second moment and ordinary interference as established. The useful checks are the extremal quantitative constants, their simultaneous attainability despite periodicity, the difference between a dial and the full sphere, and a finite observation protocol that respects this distinction.

## Query log

Runs s1–s24, with s7 using the scholarly interface. Includes exploratory and unsuccessful searches. The search did not establish whether these quantitative optimizations have appeared in another form.


~~~text
s1  site:arxiv.org phase group Bloch ball generalized probabilistic theories qubit quaternionic bit phase rotations continuous transitive equal probability reversible transformations U(1) uniqueness Mach Zehnder Garner
s1  site:arxiv.org locally acting phase groups two branch interferometer quaternionic quantum bit commuting phases Mach Zehnder dimension ball Muller Ududec transitivity
s2  site:arxiv.org reconstruction quantum theory ball Hamiltonian observability dimension 3 energy observable Bloch ball spin factors energy conserved reversible transformations Barnum Muller Masanes
s2  site:arxiv.org spin factors Bloch ball three dimensions energy observable Jordan dynamical correspondence skew rotation assign Hamiltonian unique qubit cross product
s3  site:arxiv.org quaternionic bit generalized Bloch sphere phase time transitive phase rotations fixed probabilities bit reversible U(1) rebit continuous group phase shifter
s3  site:arxiv.org reconstructing quantum mechanics one dimensional phase group complementarity transitive phase transformations phase implies complex numbers uniqueness real quaternionic qubit
s4  site:arxiv.org reconstruction operational assumptions quantum information theory Bloch ball dimension 3 qubits interaction theorem no interaction ball direction bit Masanes Mueller quaternionic
s4  site:arxiv.org ontological single spin factor reversible interactions classification Jordan generalized probabilistic theory hypersphere bits Masanes de La Torre complexity
s5  site:arxiv.org interferometry "phase" "quaternionic" spacelike transitive branch locality Garner Dahlsten Muller phase group commuting upper bound Bloch dimension quaternionic bit
s5  site:arxiv.org "phase group" "transitive" real quantum theory interferometer phase group qubit quaternionic GPT branch locality
s6  site:arxiv.org orbit covering radius subgroup one parameter torus large sphere minimum diameter distance almost transitive orthogonal representation flat Clifford torus omega geodesic Riemannian
s6  site:arxiv.org torus orbit sphere approximation subspace circle action one parameter subgroup quantitative orbit dense radius distance sphere moduli invariant worst covering radius
s7  complex quantum theory spherical bits phase group U(1) transitive all states fixed path probabilities relative phase abelian connected interference reconstruction qubit GPT dimensions quaternionic
s7  "transitive" "phase group" operational quantum theory ball phase interferometry two-level systems real qubits
s8  site:arxiv.org why complex numbers quantum theory distinguishability probability phase dimension time parameter Goyal reconstruction information geometry global gauge conjugate variables state space real sphere
s8  site:arxiv.org geometrical reconstruction quantum mechanics metric probability phase angular coordinates one real phase per outcome Fisher information Kähler Reginatto Hall
s9  "covering radius" "orbit" circle torus cyclic group action sphere orbit convex hull inradius trigonometric moment curve Carathéodory orbitopes Fourier spectra
s9  site:arxiv.org connected abelian group orbit dense torus orthogonal actions approximating sphere covering radius optimal tori Knaster suborbits Clifford torus small diameter quotient
s10  site:arxiv.org quantum interferometer reconstruction dimension phase group approximate transitivity robust tests quaternionic quantum bit phase group operations finite data Garner Bouland Mueller
s10  site:arxiv.org dimension witnesses phase Fourier spectrum correlations rotation box generalized probabilistic theories single phase parameter interferometers tomography higher harmonics
s11  "inradius" "Carathéodory orbitope" circle "harmonics" inradius orbit trigonometric moment curve symmetric group orbit polytope ball
s11  "orbitopes" inradius orthogonal orbit unit vector circle action weights frequencies Sanyal convex hull Barvinok largest ball inradius spectra
s12  site:arxiv.org Fourier spectrum rotation group SO(2) dimension lower bound prepare measure restricted spin bandlimit semi device independent phase quantum theory direction states frequency harmonics
s12  site:arxiv.org "quaternionic" test interferometry phase shifts limits quaternionic quantum mechanics single photons order Peres Sagnac commutation general theory
s13  site:arxiv.org SO(2) rotation boxes general probabilistic theories probability functions spin bounds harmonic dimension spin rotation boxes beyond quantum theory
s13  site:arxiv.org interferometer "rotation boxes" group phase Fourier frequencies quantum theory spin
s14  "inradius" "orbitopes" minimum distance origin boundary convex hull SO(2) Caratheodory trigonometric moment curve harmonic orbitope
s14  site:arxiv.org inradius orbitope group orbit fundamental weights orthogonal minimum support functions trigonometric polynomials convex hull inscribed ball
s15  site:arxiv.org quaternionic tests single photon Sagnac Procopio hypercomplex phases Adler physically phase noncommuting QFT neutral
s15  site:arxiv.org "Carathéodory orbitope" inradius inscribed ball John ellipsoid Fourier moment polynomials
s16  site:arxiv.org random measurements purity dimension Bloch sphere random moments second generalized probabilistic theories Haar overlap norm random states Muller Dahlsten
s16  site:arxiv.org quaternionic quantum theory real dimension witness overlapping independent random states Haar measure estimates Bloch ball dimension via collision probabilities quantum thermalization GPT
s17  "trigonometric moment curve" "inradius" convex hull symmetric largest ball Barvinok Novik minimum trigonometric polynomial maximum mean zero Fourier coefficients circle extremum
s17  site:arxiv.org inradius convex hull symmetric moment curve largest ball nonnegative trigonometric polynomials sparse frequencies circle group orbit SO(2) torus sampleing
s18  site:arxiv.org quantum theory interferometry GPT qubit phases quaternionic limited transitivity phase groups postulates space dimension robust theorem stabilizer ball rotation generalized probabilistic theorem 2026
s18  site:arxiv.org group orbit covering radius sphere minimax abelian compact group orbits uniform distance Walsh trigonometric approximate transitivity torus action
s19  spherical designs cyclic group orbit 4-design abelian group torus subgroup harmonic invariant tensors no 4 design tight frame potential moment bound degree four orbit
s19  site:arxiv.org harmonic tight frames cyclic abelian groups spherical designs fourth moment Welch bounds frame potential equal radii character orbit
s20  site:arxiv.org fourth frame potential Clifford torus orbit circle group spherical design gap harmonic frames Sidon sets projective 2-design realification fourth power deviation positive trigonometric polynomials
s20  site:arxiv.org compact abelian groups spherical t designs frame potential unweighted real harmonic frames 4th order moments projective toric designs
s21  site:arxiv.org phase randomized states moment 4 vs Haar ensemble phase-random ensemble diagonal unitary t-design Nakata probability distinguish toric designs balanced states single quantum coin
s21  site:arxiv.org cosines series powers of three lacunary cosine series fourth moment Sidon sequence extremal trigonometric polynomial fourth moment positive cosine coefficients harmonic
s22  "Complex spherical designs from group orbits" Waldron DOI
s22  "Convex geometry of orbits" Blekherman DOI
s22  "Experimental test of phase commutativity" Procopio DOI
s23  quaternionic two level systems Bloch parametrization quaternionic Hopf fibration S7 S4 rebit quaternionic qubit five ball matrix step trace projector transition probabilities arxiv
s24  Procopio experimental Test of phase commutativity hypercomplex quantum theories Nature communications DOI single photons
~~~

## Supplement before replacing the ball postulate

27 December 2026, after freezing the ball tests above. This concerns a separate logical step. [Müller & Masanes, “Why bits are balls”](https://arxiv.org/pdf/1203.4516#page=10), [book chapter](https://doi.org/10.1007/978-94-017-7303-4_5), give a strict convexity and symmetry route. [Barnum & Hilgert, Theorem 6.1 and Appendix A](https://arxiv.org/pdf/1904.03753#page=26), preprint version consulted, isolate the role of transitivity on **pairs**. Use that established result with the pair premise explicit. Make no claim about the sufficiency of transitivity on single pure states alone. Public search found related later versions but did not resolve all publication metadata.


~~~text
b1  site:arxiv.org transitive pure states ball generalized probabilistic theories every state mixture antipodal unique orthogonal pair spectrality dimension two theorem Bloch ball bit Masanes Mueller
b1  site:arxiv.org "Bloch ball" transitivity generalized bits spectrality every state convex combination two perfectly distinguishable states bit state space ball unique maximally mixed reversible
b2  site:arxiv.org strongly symmetric spectral convex bodies are Jordan algebra state spaces two level systems ball capacity two proposition Barnum Hilgert 2 frames dimension proof
b2  site:arxiv.org state space ball central symmetry transitive pure states every boundary point pure transitive dynamical ball bit theorem direction bits
b3  "Strongly symmetric spectral convex bodies are Jordan algebra state spaces" DOI Barnum Hilgert
b4  site:arxiv.org reversible transitivity spectral bits are balls weak symmetry two frames 2026 spectral compact convex bodies Barnum conjecture 2 bits dimensional postulates after Barnum Hilgert
b4  "Strongly symmetric spectral convex bodies" Barnum Hilgert 2020 Algebras Representation Theory Jordan DOI Quantum
~~~
