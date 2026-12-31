# 26A · Which free fields permit independent spacelike operations?

28 December 2026 UTC · Input [a43c38d](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a43c38d63754f22567e4bdc342408e743405f08f) · [What rotations did not fix](../Matter/spin.md)

**Question before calculation.** A pair of disjoint regions can have correlated fluctuations without either being able to influence the other. In conventional positive-norm, positive-energy free complex scalar and Dirac fields, what happens if the particle exchange rules are interchanged? Test the ordinary commutator of charge-neutral products of smeared fields on the vacuum. Look for a common quantitative description of both wrong cases and a state exposing the failure even when the vacuum mean hides it.

## Priority screen

* [Pauli, Phys. Rev. 58, 716 (1940), abstract postulates I and II](https://doi.org/10.1103/PhysRev.58.716) connects spin and statistics using relativistic free waves, energy and commutativity. [Greenberg, Phys. Lett. B (1997), assumptions 1–5, Eqs. 5–8 and the intervening paragraph](https://arxiv.org/pdf/hep-th/9707220) gives the central comparison for both charged fields. With reversed statistics their currents involve nonlocal kernels. Particle statistics, locality of observables and graded field locality are distinct propositions. His Eq. 9 and following discussion explain the ghost exception. [Fujikawa, Int. J. Mod. Phys. A (2001), pp. 11–12 and 16–17](https://arxiv.org/pdf/hep-th/0107076) obtains norm failures starting with local propagators. We instead keep positive norms.
* [Buchholz and Summers, J. Phys. A (2007), Prop. 3.4](https://arxiv.org/pdf/math-ph/0512060) prove maximal nonlocality in their measure even on the even subnet of the scalar Fermi model. Their local substructures also warn against identifying a field with the only possible observable algebra. [Doplicher, Foundations of Physics, p. 8 and references 13–16](https://arxiv.org/pdf/0907.5313) discusses prior observable-sector theorems, isolated mass, finite multiplicity and counterexamples outside the assumptions. No general spin-statistics discovery is at issue.
* [Zych et al., Phys. Rev. D 81 (2010), Eqs. 7–9](https://arxiv.org/pdf/1003.3354) use collective modes on compact spatial regions to test vacuum entanglement. [Martín-Martínez, Phys. Rev. D 92 (2015), §IV](https://arxiv.org/pdf/1509.07864) tests spurious communication from ultraviolet cutoffs. [Simmons et al., preprint v3 (2026), Eqs. 30, 36 and discussion p. 9](https://arxiv.org/pdf/2511.21644) separate commuting observables from an implementable relativistic measurement. A signal in a mode emulator is not an experiment in spacelike communication.
* The remaining calculation concerns two fixed charge-neutral mode intensities per field. Can the squared norms of the two wrong commutators on the vacuum be expressed together through just one cross-region kernel after fixing a common normalization? This would be a pedagogical identity in a specific model. The earlier theorems already exclude the wrong signs. No priority inferred.

Searches included Greenberg's references to Pauli and Jost, later papers citing Greenberg and Buchholz–Summers, locality of operations, reversed quantization, commutator squares, sum rules, regional detectors and ultraviolet controls. Full texts were checked where indicated, with only abstract access used for Pauli. Coverage of recent papers, books and citations is incomplete.

## Frozen comparison

1. Use $3+1$ flat dimensions, $\hbar=c=1$, one fixed positive mass $m$, free particles and antiparticles. Compare $\sqrt m$ times a complex scalar and a fixed upper Dirac component in the rest basis. At one time smear each with two real normalized translates $f,g$ of a nonnegative compact profile. For each field $F$ set $A=F(f)^\dagger F(f)$ and $B=F(g)^\dagger F(g)$. The test is $\|[A,B]|0\rangle\|$ and separately its vacuum matrix element. Use both ordinary bosonic and fermionic particle Fock spaces for each. Conventional relativistic fields require the first test to vanish with disjoint supports. A classical commuting random field gives zero operator commutator automatically. Its causal response requires a separate dynamical law.
2. Compare the two **wrong** squared norms added together to $\tfrac12|\langle f,m(m^2-\nabla^2)^{-1/2}g\rangle|^2$. Look for counterexamples on removing matched mass, the choice of component or disjointness. Check charge conservation, the vacuum average and the effect of changing the sign of a neutral local phase pulse on a coherent vacuum plus particle-antiparticle input.
3. Use normalized profiles proportional to $(1-|x|^2/R^2)_+^2$. Primary example $mR=1$, center spacing $D/R=2.25$. Hold out $mR=0.25,4$ and spacings 2.05, 3, 5. Deliberately overlap at 1.5 and truncate Fourier modes sharply. Compare real-space convolution with radial Fourier integration, refining both separately. Check the field steps with explicit Fock matrices for the two independent particle and two independent antiparticle modes generated by the profiles. Require absolute agreement within $10^{-9}$ on the normalized kernels at final resolution and $10^{-11}$ on matrix identities. No random sampling. Do not interpret small relative errors on vanishing signals from an absolute check.
4. As a prospective simulator check only, use the scalar with Fermi rules. A pair superposition with the vacuum is neutral. Normalize $A,B$ by the self anticommutator $s$ so each is a projection. Compare the mean of $B/s$ after pulses $\exp(\mp i\pi A/(2s))$. Primary contrast is the plus-angle mean minus the minus-angle mean with the pair phase chosen for positive response. Include the vacuum-only control. Independently bound absolute biases by 0.002 per mean, require a simultaneous 95% interval for four means and plan for a total half-width of at most half the primary contrast. If the precision requirement cannot be met, declare the comparison unresolved. A discrepancy tests this gate implementation only. No claim that the same pulse and readout are available for a physical charged field.

## Query log

28 December 2026 UTC. Scholarly index m374, m400 and m402. Web search otherwise. Includes unsuccessful variants.

~~~text
m369  site:arxiv.org proof spin statistics connection scalar spinor free fields spacelike positivity Weinberg locality wrong statistics Cahill
m370  site:arxiv.org integer half integer spin statistics free fields proof observables composite fields commutator bilinear spacelike wrong statistics nonlocality
m371  site:arxiv.org wrong statistics scalar fermion local observables locality bilinear observable spin-zero fermion wedge local nets Buchholz
m372  site:arxiv.org spin-statistics theorem local observables fields causal commutativity charged fields Fermi Bose locality Dirac Pauli proof
m373  site:arxiv.org spin statistics energy positivity negative norm Pauli ghost Faddeev Popov free quantum field spinor with commutation wrong statistics
m374  spin-statistics connection proof from locality of observables free fields wrong statistics massive commutator Wightman spacelike
m375  site:arxiv.org observable violation microcausality free scalar fermion bilinear commutator detectors signature spin statistics
m376  site:arxiv.org spin statistics theorem free Dirac field positive norm spacelike commutator 2025 2026 proof
m377  site:arxiv.org "wrong statistics" bilinear locality commutator field scalar spinor observables Greenberg
m378  site:arxiv.org spacelike Pauli Jordan Wightman Bessel positive frequency vacuum correlations causality signaling detector smeared commutator localized
m379  site:arxiv.org quantum field theory spin statistics "observables" commutator bilinear Dirac propagator spinor scalar violations
m380  site:arxiv.org "spin-statistics" "local observables" wrong statistics charged fields locality proof distribution
m381  site:arxiv.org free scalar field commutator locality smeared spacelike cluster product state light cone sharp momentum cutoff nonlocality communication Unruh DeWitt
m382  site:arxiv.org fermionic scalar fields local observables bilinear locality strong nonlocality free fields Buchholz Summers maximal nonlocality scalar fermions
m383  site:arxiv.org Buchholz Summers maximally nonlocal scalar fermion field local observables higher dimensions 2025 2026
m384  site:arxiv.org spin statistics first principle proof Weinberg field theory 2026 massive field elementary spin zero spinor positive definite Hilbert space
m385  site:arxiv.org "wrong statistics" free fields spacelike locality observables bilinear spin-statistics quadratics scalar fermion signal detector vacuum response
m386  site:arxiv.org fermionic scalar commutators "nonlocal" even observable locality CAR quadratic vacuum observable signal
m387  site:arxiv.org "spin-statistics" Weinberg free field scalar Dirac field commutator spacelike separation proof equal time Fermi Bose Cahill
m388  site:arxiv.org "spin statistics" field "commutator" locality spin zero one half violation positive metric Dirac scalar fields bilinear charged observable
m389  site:arxiv.org free scalar "spin-statistics" fermionic spacelike separated number density nonlocality commutator vacuum local field fermions
m390  site:arxiv.org QFT squared commutator spacelike local probe protocol out-of-time-order correlator microcausality signalling local conjugation detector
m391  site:arxiv.org "out-of-time" "microcausality" light cone commutator squared nonlocal free field Klein Gordon scrambling
m392  site:arxiv.org commutator unitary field violation causal signaling witness measure coupling spacelike UDW cutoff ultraviolet non-compact
m393  site:arxiv.org detector measurement signaling free field observables locality vacuum equal time smeared field response bilinear charged field fermion vacuum
m394  site:arxiv.org "spin and statistics" implications wrong statistics Wightman nonlocal charged free fields Weinberg
m395  site:arxiv.org "Strongly Nonlocal Model" locality Buchholz Summers fermionic field 2025 2026
m396  site:arxiv.org proof free field spin statistics theorem half integer spin equal time scalar Dirac Lorentz group relativistic causality Greenberg Cahill Peskin
m397  site:arxiv.org smearing compact support massive Klein Gordon vacuum correlations equal time modified Bessel spatial integral Fourier spacelike
m398  site:arxiv.org "non-local" "fermionic scalar" ghost commutator anticommutator negative metric positive energy observable nonlocality field
m399  site:arxiv.org "spin-statistics" "observable" vacuum expectation bilinear Wick polynomial observables commutativity sign non-locality
m400  local detector wrong statistics test vacuum spacelike squared commutator scalar Dirac field wrong anticommutators microcausality observable spin statistics
m401  "spin statistics" scalar Dirac vacuum norm commutator of number operators spacelike "wrong" smeared fields correlation K1
m402  "spin-statistics" scalar Dirac vacuum squared commutators bilinears spacelike separated wrong statistics positive norm common kernel
m403  "fermionic scalar" "bosonic spinor" commutator spacelike smearing composite bilinear microcausality anticommutators
m404  site:arxiv.org spacelike norm squared commutator "spin-statistics" vacuum bilinear fields free charged scalar Dirac out of time order correlation microcausality
m405  site:arxiv.org microcausality charged field quadratic coupling smeared "commutator" vacuum excitation signaling detectors free fields
m406  site:arxiv.org "commutator squared" Dirac fields vacuum scalar fields Pauli Jordan massive fields OTOC relativistic QFT
m407  site:arxiv.org "scalar" "commutator" vacuum state "quadratic" Unruh-DeWitt signalling commutators bilinear bi-local measurements charged spinor Fermi
m408  site:arxiv.org Wightman function spacelike Bessel K1 massive scalar vacuum propagator 3+1 Lorentz invariant
m409  site:arxiv.org no signaling spacelike separated unitary operations local algebra commutator linear response local operations Sorkin nonlocal smeared field
m410  site:arxiv.org Pauli spin-statistics theorem positive energy spacelike locality observables integer spin half integer Nakano 2026
m411  Pauli 1940 connection spin statistics spinor invariant observables locality commutation equations Pauli 1940 PhysRev 58 716 original
m412  site:arxiv.org QFT charged particles antiparticles fermionic statistics scalar local bilinear observable spacelike commutativity Greenberg spin-statistics 2026
m413  site:arxiv.org "spin-statistics" "anticommutator" massive Dirac equation "locality" positive frequency particles spin 1/2 commutator equal time textbook Peskin fields
m414  site:arxiv.org scalar Dirac Rosen quantum fields wrong statistics commutator free spinor "observables" causality Pauli Jordan relative locality
m415  site:arxiv.org "spin-statistics" violation 2025 2026 "locality" Pauli Lorentz quantum field theory Wrong statistics wrong sign
m416  site:arxiv.org compactly supported smearing Fourier transform Bessel function 3 dimensions detector vacuum entanglement harvesting spatial profiles
m417  "spin-statistics" "vacuum" "norm of the commutator" scalar Dirac spinor fields locality squared commutators bilinear free fields
m418  site:arxiv.org "Spin-statistics, spin-locality" Greenberg locality observables later work spin zero 2026 references
m419  site:arxiv.org "Buchholz" "quantum statistics and locality" strongly nonlocal quantum fields measurements projections
m420  "scalar" Dirac "wrong statistics" "sum rule" squared norm vacuum spacelike commutator particle antiparticle quadratic detector
m421  site:arxiv.org boson Dirac fermionic scalar field two-point function vacuum spacelike separation "spin-statistics" equal time covariance
m422  site:arxiv.org Dirac "scalar field" "spin statistics" particle antiparticle commutator vacuum amplitudes electron spinor quadratic charge locality spacelike signalling probability
m423  site:arxiv.org quantum simulator relativistic field vacuum correlations digital local commutator interaction causal measurement squared commutator controls randomized
m424  site:arxiv.org measuring "squared commutator" short time expansion interferometer order unitaries weak interactions vacuum quantum simulator
~~~
