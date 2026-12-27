# Note 22 · Prior work and test design

27 December 2026 · [Source 6a37755](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/tree/6a37755b407e1ffc4cacf644ce55e725ae944ef4) · [Finite-duration routing](../PhaseRouting/FollowUp/README.md)

**Claim under test.** Bound uncommitted trials at a fixed time for a continuous record on the binary residual ray. Then try to beat the earlier infinite mean waiting time by changing what the detector amplifies. Audit the extra access, noise, threshold, retention, energy source and reset. An exact selector for a supplied hidden input would still leave open the physical source of that input and the link to action.

## Originality screen

Targeted searches used public web indexes, manuscripts and publication metadata. I followed the metastability line into measurement models, checked the earlier spherical inequality via its use in similarity queries and checked one-dimensional exit theory against the older Kramers calculation. The exact combination with the project variables was not established as prior or new. The components below are prior knowledge. The screen is limited by searchable access, with no exhaustive forward citations.

| Location and status | What it buys |
|---|---|
| [Bassi & Ghirardi, §6](https://arxiv.org/pdf/quant-ph/0009020), [journal](https://doi.org/10.1016/S0375-9601%2800%2900612-5) · [Allahverdyan, Balian & Nieuwenhuizen, final discussion on p. 4](https://arxiv.org/pdf/cond-mat/0203460#page=4), [journal](https://doi.org/10.1209/epl/i2003-00150-y) | Linear measurement and macroscopic definiteness have a known tension. A magnet plus bath supplies a concrete registration mechanism. The toy latch here is classical with a hidden seed. |
| [Ingber, Courtade & Weissman, p. 20 near Eqs. 80–82](https://arxiv.org/pdf/1307.6609#page=20), [journal](https://doi.org/10.1109/TIT.2015.2402972) | Spherical caps minimize expansion, the classical spherical isoperimetric inequality. Translate it to two tolerance intervals on the binary complex ray. No new isoperimetric theorem. |
| [Ginosar, pp. 26–27, Fig. 7 and following text](https://www.ee.technion.ac.il/~ran/papers/Metastability-and-Synchronizers.IEEEDToct2011.pdf#page=5), [IEEE Design & Test](https://doi.org/10.1109/MDT.2011.113) | Electronic decisions with arbitrarily long resolution times and exponential tails are known. Starting at exact symmetry is singular for the noiseless amplifier. |
| [Berglund, §3.1, Eqs. 3.11–3.14](https://arxiv.org/pdf/1106.5799#page=9), Markov Processes Relat. Fields 19 (2013) | Exact diffusion generator, splitting probability and first hitting time integral. Apply them to the gain-dependent initialization and distinguish first registration from loss of retention. |
| [Proesmans, Ehrich & Bechhoefer, Eqs. 3, 6–9](https://arxiv.org/pdf/2006.03242), [Phys. Rev. Lett.](https://doi.org/10.1103/PhysRevLett.125.100602) | Finite-time work in a controlled symmetric memory includes a cost in addition to quasistatic erasure. Use free energy only for a lower bound, without a claim of an optimal protocol for this latch. |

## Freeze the comparison

1. Use a residual complex ray with uniform invariant probability, angle distance $\arccos|\langle z,z'\rangle|$, and a scalar Lipschitz pointer. Require opposite signs with margin $h=.8$ at a fixed deadline. Allow all other values and report them as unresolved. Seek the best area bound without assuming the score ordering.
2. Use $X=|z_1|^2$, $y_0=.5(p-X)$, dimensionless time $s=\lambda t$, and drift $y-y^3$. Compare exact threshold times with direct ODE events at positive and negative offsets down to $10^{-6}$, absolute time error below $10^{-6}$. Test deadlines 1, 2, 3, 5, 8. Check uniform masses by a separate midpoint grid and refine it. Compare with the same flow at zero gain of the amplifier and with an exact tie. A failure on a positive-measure set or an infinite mean rules out the proposed improvement.
3. Add thermal white noise with variance rate $2D$ in $s$. Use $D=.01,.025,.05$ and $p=.5,.7$ plus held-out $.1,.9$ and limiting settings $0,1$. Compare first-hit probabilities by exact integrals and independent finite-difference backward equations. Require agreement within $10^{-6}$ on the final mesh. Compute the mean first sign loss from $h$. Keep all finite-deadline unresolved cases in the noiseless study. Treat the thermal first-hit rates as eventual probabilities, with a separate bound on incomplete mass for finite gates. No estimated photon response or exact stable memory is assumed.
4. Scope the test to a programmable comparator. Compare a matched ordinary random threshold, and a quantum measurement with the same classical registration noise if such noise is imposed. No additional finite-time photon prediction is available without a detector coupling. Specify sampling, drift and hold-time limitations. Analyze reset in physical units.

## Search log


~~~text
r1  site:arxiv.org quantum measurement amplification stable records bistable pointer Curie Weiss measurement ferromagnet instability symmetry breaking amplification time logarithm quantum apparatus
r1  quantum measurement metastable detector pitchfork bifurcation random seed log time threshold noise exit overdamped double well instability sign probability single shot outcome
r2  site:arxiv.org unstable equilibrium small noise exit time logarithmic scaling Bakhtin first exit unstable equilibrium overdamped quartic Kramers metastability law time switching
r2  metastability comparator flip flop exponential time resolution latch Marino impossible metastability continuous analog latch logarithmic resolution time uniform noise
r3  site:arxiv.org Lipschitz margin lower bound spherical isoperimetric neighborhood measure classification uncertainty rejection binary labels adversarial robustness radius sharp separation
r3  site:arxiv.org quantum adversarial machine learning Levi isoperimetric bound concentration classifier separation sphere radius Lipschitz certainty binary outputs
r4  site:arxiv.org quantum measurement deterministic Lipschitz pointer continuous hidden variables quantitative no go imperfect measurement amplification Born stable outcome probability thresholds apparatus Bassi Ghirardi decoherence
r4  site:arxiv.org Landauer reset finite errors bit thermodynamic work heat bistable finite time double well colloid erasure thermal stability memory barrier
r5  Marino 1981 general theory metastable operation impossibility metastable latch arbiter input exponential probability metastability resolution time uniform exponential window Chaney Molnar metastability PDF
r5  site:arxiv.org metastability arbiter impossibility continuous Lipschitz exponentially vanishing resolution time flip flop metastability
r6  site:arxiv.org Levy Gromov spherical isoperimetric inequality measures of metric neighbourhood sets spherical caps geodesic distance theorem sphere neighborhoods exact
r6  site:arxiv.org quantum state adversarial classification sphere classification binary region isoperimetry concentration measure lower bound robust classification an example spherical cap
r7  site:arxiv.org bistable quantum measurement collapse pointer deterministic unstable equilibrium random seed Born rule double well threshold measurement decoherence alternatives no outcome
r7  site:arxiv.org measurement problem decoherence improper mixture outcome single definitive result Schlosshauer Bassi Ghirardi measurement impossibility linear
r8  site:arxiv.org Brownian double well potential exit probability committor one dimensional integral e^V stochastic dynamics mean first passage time exact Kramers overdamped double well splitting probability
r8  site:arxiv.org first passage bistable pitchfork reset memory cost Landauer double well reliability retention exact mean first passage escape time
r9  site:arxiv.org mean first passage time exact one dimensional overdamped potential double integral Berglund Kramers law double well committor 1D absorbing stochastic differential Eq
r10  stochastic computing uniform random comparator probability sigmoid bias additive noise endpoints comparator uniform dither exact linear clipping bias uniform input
r10  site:arxiv.org Born probabilities threshold detector additive noise detector uniform threshold nonlinear response exact signal probability normalized hidden variable mixture comparator measurement detector
r11  Marino General theory metastable operation DOI 1981 Ginosar Metastability and Synchronizers tutorial DOI
~~~
