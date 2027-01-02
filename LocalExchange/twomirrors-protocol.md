# 87N · Can one total predict every subsequent signed total?

2 January 2027 UTC · [Source 937a12eb](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/937a12eb9f465c9336917011c5b7adf3cfb4c963) · [Plan](../RESEARCH_PLAN.md)

## Screen before testing

Keep the [87M](sweepagain.md) central launch once, a fixed forward unitary between one center and any number of branches, and its angle-independent inverse for reset. All leaves have offset $\pi$. Measure the signed action gain summed over the leaves per cycle. Can the first alone fix the rest, including when the source takes action back?

* The plane and the forward-turn probability are prior. [Brassard, Høyer, Mosca and Tapp, Eqs. (5)–(8) and p. 7](https://arxiv.org/pdf/quant-ph/0005055#page=7), [Contemporary Mathematics 305](https://doi.org/10.1090/conm/305/05215), give the two amplitudes after repeated reflections. [Høyer, Eq. (4)](https://arxiv.org/pdf/quant-ph/0006031#page=2), [PRA](https://doi.org/10.1103/PhysRevA.62.052304), gives the rotation. [Suzuki et al., §2, Eqs. (1)–(3)](https://arxiv.org/pdf/1904.10246#page=3), [QIP](https://doi.org/10.1007/s11128-019-2565-2), use the same effect for estimation.
* The remaining step is the **difference** between the physical occupations at the turn and at entry, imposed by this rotor coupling. Compare the closed-system pumping literature in [87M](sweepagain-protocol.md). Treat this as an application of known amplitude amplification. Searches cover repeated passages, echoes, charge pumping and subsequent uses. One search returned no results. Selective access to online texts and abstracts cannot establish priority.

## Registered comparison

Use the same linear propagator as the short conventional prediction. Compare with an actively recentered wave on every pass, constant first reading, and with a literal inverse. Primary 70/30 tie at $T=4$ with the half-turn. Reserve $T=2,8,32$, an unequal start, different gains, zero links, a fresh launch and deliberately unequal offsets. Compare 12 cycles against direct canonical torques, tolerance $10^{-7}$. Check arbitrary unitaries of dimensions 2, 3, 4 and 9 including asymmetric links, endpoint and half-transfer controls, 200 trials per dimension, seed 8714, tolerance $10^{-9}$. Preserve passing controls.

Before looking at the numbers use the second total for rejection. Bound errors on both normalized totals by .001 and each programmed offset by .001 radian. Derive the required threshold by worst-case propagation. No individual winner, fitted phase or hidden share is available. Include a control with a phase mismatch within budget. Ordinary analog waves can already realize this test.

## Search log

~~~text
site:arxiv.org "amplitude amplification" phase matching two dimensional invariant subspace general phases inverse transformation repeated sin exact power equation
site:arxiv.org two rank one projectors reflections product principal angles rotation unitary Jordan lemma common phase occupation repeated coherent return
site:arxiv.org integrated current Floquet two site quantum pump counting field product projector phase counting statistics multiple cycles characteristic function adiabatic
site:arxiv.org "coherent excitation" double passage phase repeated pulse transition probability SU2 Chebyshev arbitrary single pulse Vitanov phases multiple pulses
site:arxiv.org Landau Zener Stückelberg repeated transitions exact coherent build up leakage measurement return probability periodic pumping charge Josephson phase
site:arxiv.org spherical phase visibility Floquet dynamics pump "Cooper pair" pumped charge dynamical phase derivative current interference adiabatic sluice two level
site:arxiv.org "quantum stirring" "multiple cycles" accumulated charge time averaged current phase amplification full counting coherent repeated sweeps
site:arxiv.org 2026 exact amplitude amplification arbitrary phase rotation matched phase geometric SU2 identical reflections probability formula
site:arxiv.org "two projectors" "counting statistics" coherent detector integrated current two state closed ring quantum measurement state difference rotations
site:arxiv.org "universal" "phase" two level multiple pulse sequence probe small transition probability repeated amplification Vitanov SU2 angle
Brassard amplitude amplification repeated reflections measurement difference two successive counts quantum estimation 2025 Grover
differential amplitude estimation Grover difference successive probability current quantum pumping Grover oscillations charge transport
"amplitude amplification" pumped charge "pumping" Grover phase Floquet integrated current site population signed repeated
"Grover" "sin" "amplitude estimation" without phase estimation Suzuki theorem probability 2026
~~~
