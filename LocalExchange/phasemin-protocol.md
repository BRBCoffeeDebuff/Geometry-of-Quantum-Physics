# 74D · Does minimizing delivered action at a fixed interference reading select a universal unit?

1 January 2027 UTC · [Source 390b55e6](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/390b55e6c351343a95ac373a236dd9d6cbdc3e8b) · [Plan](../RESEARCH_PLAN.md)

## Small claim and literature checkpoint

Use the calibrated phase law of [74B](onecontrast.md) with nonnegative left and right actions and an independent phase reference. Fix both real quadratures of the mean phase at **one** strength. Among all laws matching those data, minimize total mean action. Classify the least costly records and ask if **one unchanged source** can attain the separate optima when only the strength of this probe changes. Ordinary randomized classical deposits and a commuting quantum preparation give identical statistics for the same instrument. Neither requires minimization.

* [Chau, Fig. 1 and Eqs. (5)–(7)](https://arxiv.org/pdf/1003.0726#page=2), [Phys. Rev. A](https://doi.org/10.1103/PhysRevA.81.062133), supplies the symmetric cosine support and three contact points. The central regime follows immediately. The reference for action here is physical zero.
* [Chau and Zeng, Lemma 1, Corollary 1 Eq. (15), Theorem 1 Eq. (20) and Eqs. (23)–(24)](https://arxiv.org/pdf/2310.08813#page=4), [J. Phys. A](https://doi.org/10.1088/1751-8121/ad4c32). The shifted cosine and one-sided tangencies for exponent 1 already supply the method of supporting lines for asymmetric data. They allow separate costs on either side and optimize a speed bound for fidelity and energy moments. Their reference energy can be varied. Here both signs have the same absolute cost and a complex phase relative to a fixed reference is part of the data.
* [Hörnedal and Sönnerborn, Eq. (4), §§II–III and Appendix B](https://arxiv.org/pdf/2301.10063), [Phys. Rev. Research](https://doi.org/10.1103/PhysRevResearch.5.043234), prove a sharp arbitrary-fidelity bound above a spectral floor with an effective two-level extremizer. See also [later saturation work](https://doi.org/10.1016/j.physleta.2026.131465) by indexed record. Fixing the modulus discards data used here.
* Backward and later work on speed limits, circular dispersion, helix hulls, characteristic functions and moment problems screened by the queries below. Selected full preprints and indexed results only. I did not locate the whole fixed-reference disk classification with a test under a change of probe. No claim of priority for this convex optimization or for the inequalities.

## Register before calculation

* Compute the whole disk, including the rim, reflection, vacuum, the negative real endpoint, one-sided sources, unobservable full turns and simultaneous delivery. Check matching mixtures, dual bounds and ordinary laws with seed 74004. Reject any analytic identity failing by more than $10^{-9}$. Compare independently with linear programs on nested regular phase grids of 64 through 1024 intervals on a fixed set inside radius .98. Require the last maximum cost discrepancy below .001 and no negative error below $-10^{-7}$. Grid errors and repeated measurements have different meanings.
* Fix an external unit $a$ for the source. Launches are blank with probability .25, left with .525 and right with .225. A nonblank launch deposits $a$ in one port. Keep the source fixed, tag the stored result without changing it. Scan strengths in radians per $a$. Use the cosine contact of 74B as control. The sole confirmatory challenge is 1.8. Compare the directly calibrated physical mean with the least cost allowed by the phase data at that setting. Do not fit a new source to make both settings optimal.
* For each quadrature on fresh launches measure a sign with expectation the corresponding component. Allow .002 absolute bias per component and .002 in the independent mean expressed in units of $a$, as hard bounds. Assume exact strength for this calculation. Use 65,536 launches per component with simultaneous 99.9% Hoeffding coverage over four one-sided tails. Reject only if the entire box is in the three-contact triangle and even its largest minimum cost lies below the lower calibrated cost. Check the worst covered deviation for power and compare with repeated trials to five standard errors plus .0001. Show 512 per component and the control descriptively. Keep all blanks. A null only tests the stated minimum rule at the probed strength and sensitivity.

## Search log

~~~text
site:arxiv.org fixed complex overlap minimum energy evolution expectation absolute deviation Chau "phase" energy quantum speed limit exact bound arbitrary overlap real imaginary
"complex overlap" phase fixed optimal quantum speed limit expectation absolute energy centered state time evolution Margolus Levitin convex hull
site:arxiv.org "complex plane" "quantum speed limit" overlap amplitude unit circle mean energy gap cost arc cosine convex hull fixed phase
site:arxiv.org Chau extensions absolute moment energy quantum speed limits symmetric spectrum real phase optimal CZ multiple moments arbitrary fidelity 2026
minimum E |X| given E cos X E sin X absolute first moment characteristic function trigonometric moments extremal distributions circle inequalities convex envelope
"convex envelope" geodesic distance on circle fixed complex mean angles measures average angular distance circle first trigonometric moment minimum wrapped mean absolute deviation
circular statistics sharp bounds "mean resultant length" "mean absolute deviation" angular deviation trigonometric first moment around reference distribution
"first trigonometric moment" "absolute deviation" circular random variable inequality mean deviation directional statistics median bounds length averaged cost angular
site:arxiv.org H F Chau unified derivation quantum speed limit exact attainable bound fidelity arbitrary time p-th absolute moment "Chau"
site:arxiv.org "Chau-Zeng" quantum speed limits mean absolute energy p optimal cosine inequality saturating states
site:arxiv.org Margolus Levitin arbitrary fidelity geometric proof tangent "cos" "sin" overlap complex coefficients weighted mean arccos
site:arxiv.org "quantum speed limits" "moment problem" convex hull trigonometric moment optimization average energy phase return nonorthogonal state
site:arxiv.org "energy" "fixed overlap" quantum speed limit arbitrary phase evolution given complex overlap lower bound speed p norm moments survival amplitude
"maximum speed" "cosine" "absolute" "Chau" quantum state evolution lower bounds moment generalization tangent contact angles
"mean circular deviation" "mean resultant length" inequality expected arc length sharp bound first moment circle distributions median
convex hull angle cos sin 3D helix two helices absolute angle cost restricted trigonometric moment cone convex hull curves ruled surfaces edge
"quantum speed limit" "complex amplitude" overlap absolute first moment geometric phase survival amplitudes fixed expectation energy spectral distance cosine tangent all energies bound
site:arxiv.org "quantum speed limit" "slope" mean energy helix geometric proof convex support curve phase Margolus Levitin overlap 2026
"first absolute moment" "survival amplitude" quantum speed limit actual complex return prescribed real part imaginary unitary eigenvalue weighted cost
"tight" "energy" fixed complex transition amplitude maximal phase quantum state speed limit overlap optimal angles two-level consecutive time energy speed limit arbitrary angle
site:arxiv.org Margolus Levitin "tangent" geometric proof cosine inequality sharp universal QSL minimal expectation complex overlap coefficients cos sin mixed systems
"Margolus" "x" "cos x" "sin x" Hörnedal Sönnerborn Chau Zeng arbitrary fidelity speed limit inequality supporting plane angle tangent cosine quantum amplitude
site:arxiv.org mean energy sin x cos x inequality Margolus Levitin trigonometric Chau Zeng Hörnedal Sönnerborn Ness tangent 2026 "x" arbitrary fidelity
site:arxiv.org "geometric" Margolus Levitin helix speed limit shortest path surfaces convex hull Sönnerborn tangent plane proof
site:arxiv.org "Chau" "Zeng" quantum speed limits unifying mean absolute deviation moment 2026 tight bound general formula fidelity
site:arxiv.org "survival amplitude" energy "convex hull" mean energy speed boundary complex argument phase amplitude extremal time unitary energy cost
~~~
