# 60T · Can three complementary measurements quantify entanglement with threshold counters alone?

31 December 2026 UTC · [Source 6cb608be](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/6cb608bef65b50bea0ede7d1e119e5518fad2ded) · [Plan](../RESEARCH_PLAN.md)

## Proposed leverage

Keep two modes per lab, arbitrary photon statistics. Put matched on/off counters on both outputs locally, allowing different efficiencies between laboratories. Use a signed click difference in each of three orthogonal polarization or path bases. Score no clicks and double clicks as zero, retaining every trial. Compare the measured correlation matrix to simultaneous nonempty gates. Seek a sharp negativity bound directly on the optical state. Try to break the inference that the same data always define a physical pair of qubits.

## Closest results

- [Moroder et al., Proposition III.1, Theorem V.1, Eqs. 8–14, 18–19](https://arxiv.org/pdf/0909.4212#page=6), [PRA 81, 052342](https://doi.org/10.1103/PhysRevA.81.052342) already give the threshold operators, the odd Pauli subset expansion, the three-axis ball and the resulting entanglement test. Their quantitative bounds use map norms to correct for lack of complete positivity. [Beaudry et al.](https://doi.org/10.1103/PhysRevLett.101.093601) and [Gittsovich et al., Eqs. 37–42](https://arxiv.org/pdf/1310.5059#page=10), [PRA 89, 012325](https://doi.org/10.1103/PhysRevA.89.012325), distinguish the two- and three-basis channel questions. [Stobińska et al., Eqs. 7–11](https://arxiv.org/pdf/1205.1979#page=3) use Stokes variances on bright squeezed states.
- [Verstraete and Verschelde, p. 4 before the dual program](https://arxiv.org/pdf/quant-ph/0303007#page=4), [PRL 90, 097901](https://doi.org/10.1103/PhysRevLett.90.097901) recall the two-qubit singlet-fraction bound using twice our negativity. [Bowles et al., Definition I.3 and Lemma 2](https://arxiv.org/pdf/1801.10446#page=2), [PRA 98, 042336](https://doi.org/10.1103/PhysRevA.98.042336) describe the transposition freedom of Pauli triples. [Kołodyński et al., Appendix C, C1–C2](https://arxiv.org/pdf/1903.08663#page=6), [PRA 101, 020303(R)](https://doi.org/10.1103/PhysRevA.101.020303) distinguish decompositions with and without trace-preserving branches.
- Remaining comparison after the indexed and title searches is to retain **both handedness signs** of the odd Pauli subsets when bounding the optical negativity. Test whether they allow the qubit coefficient without a norm correction for this particular statistic. This is an application of established witness methods. Priority unresolved.

## Test design

Use direct optical rotations in fixed sectors, unrestricted partial transposition, random states, deliberately entangled eigenvectors, losses, vacuum, both signs of the orthogonal matrix and a held-out larger unequal sector. Independently compare to the odd subset algebra in small sectors. Require all claimed bounds to $10^{-9}$. Check the one-pair equality case and a broken setting-dependent apparatus. Specify a single fixed three-setting trial test before addressing optimization or other hardware.

## Search log

~~~text
site:arxiv.org Moroder Guhne entanglement verification realistic measurements squashing six state polarization positive squashing model threshold detectors double clicks
site:arxiv.org squashing model detection six state Beaudry Moroder BB84 threshold double random assignment photon loss
site:arxiv.org direct simple proof positive squashing map six state entanglement witness arbitrary number photons Pauli uncertainty anticommuting Pauli odd strings
site:arxiv.org entanglement witness threshold six state two on off detectors normalized Stokes bright squeezed vacuum polarization entanglement separability rate
site:arxiv.org quantum correlations reference frame independent cross correlations tomography entanglement witness phase insensitive C matrix trace norm arbitrary phase polarization three bases dark counts squashing
site:arxiv.org "squashing" threshold detectors positive entanglement witness experiment 2025 2026 multiple Stokes polarization higher harmonics
"Entanglement verification with realistic measurement devices" negativity decomposable positive squashing maps six state polarization sharp bound 2025 2026
site:arxiv.org sharp negativity lower bound qubits trace norm correlation matrix fully entangled fraction partial transpose Verstraete de Vicente
site:arxiv.org positive squashing operation six-state decomposable completely copositive maps anticommuting Pauli polarization multiphoton quantitative negativity
site:arxiv.org quantum entanglement Clifford algebra chirality transpose correlation self testing complex conjugation flagged Pauli anticommutation qubit subalgebra
site:arxiv.org entanglement witnesses triple of anticommuting observables partial transpose Clifford spin factors positivity decomposability trace norm negativity
site:arxiv.org entanglement quantification with threshold detectors squashing map negativity photon numbers entanglement verification single threshold coincidence compensation triple measurement
"negativity" "fully entangled fraction" negativity bound Verstraete Verschelde singlet fraction qubits trace norm matrix 2002 site:arxiv.org
quantitative entanglement negativity "correlation matrix" qubit sharp bound spin-spin correlation from measurement two qubits negativity 2024 2025
site:arxiv.org Pauli triples self testing complex conjugation chirality operator algebra transposition flag correlations Bell measurements simultaneous self-testing Y transpose
site:arxiv.org "Optimal teleportation with a mixed state of two qubits" Verstraete negativity maximal singlet fraction Eq.
"decomposable" "negativity" monotonicity decomposable positive maps tensor product entanglement negativity under local positive maps squashing dimension reduction
~~~
