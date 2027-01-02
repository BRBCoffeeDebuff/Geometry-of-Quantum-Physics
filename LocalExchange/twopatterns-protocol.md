# 87O · Do the first individual gains determine the later ones for shared phase commands?

2 January 2027 UTC · [Source 12d40c5b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/12d40c5bf3914a291c85e103f292f57d1b515b6e) · [Plan](../RESEARCH_PLAN.md)

## Small claim and earlier results

Launch from the center and keep the output as in [87M](sweepagain.md). Allow any prescribed sequence of *common* phase commands, constant during each individual forward leg. Keep the angle-free $U$ fixed. Check whether the first vector of action gains fixes all later signed vectors, or whether a second intensity pattern is needed. The extended apparatus includes a separate central probe through the calibrated inverse. No rotor angle is inferred from outcomes.

[Høyer Eq. (3)](https://arxiv.org/pdf/quant-ph/0006031#page=2), [PRA](https://doi.org/10.1103/PhysRevA.62.052304), already reduces generalized amplification to two dimensions. [Gilyén et al., Definitions 11–12, pp. 15–16](https://arxiv.org/pdf/1806.01838#page=15), [STOC 2019](https://doi.org/10.1145/3313276.3316366), explicitly separate left and right singular subspaces for projected unitaries. The marked direction in [Brassard et al., Eq. (8)](https://arxiv.org/pdf/quant-ph/0005055#page=7) is fixed. The paired subspaces are established prior work. Here a single port can receive the difference between two **different** intensity profiles because the two legs couple differently to a dial. Search included unequal transitions, coherent charge transport and subsequent uses. Several hits were unrelated. The cited equations were checked in public versions. No priority inference.

## Design

Use identical undisturbed waves as the baseline. Challenge the shortcut that each dial always gets its initial fraction of the signed total. Include a pair of three-dimensional unitary operators with identical first columns. Test a 70/30 sweep with $X=.10$, $T=5$ at a common half-turn and held-out ties, slower sweeps, balanced gains and different common commands. Compare with full integrated rotors and time slicing. Also test 12 commands changing between cycles, with shared angles then deliberately split angles, in dimensions 3, 4, 9. Seed 8715. Tolerances $10^{-7}$ canonical, $10^{-5}$ refined slices and $10^{-9}$ exact matrices. Retain false passes.

Use one second-cycle signed port at a common half-turn as the planned precision test. Allow .001 absolute error on each normalized first total, first port, reverse probe and second reading, including departures from the ideal controls. Derive the threshold before running. Keep all records. Changing angles between cycles requires external phase control whose direct effect on the meters must be calibrated.

## Search log

~~~text
site:arxiv.org amplitude amplification relative probability distribution marked states invariant good subspace Grover arbitrary phases amplitude ratios
site:arxiv.org Grover search arbitrary initial amplitudes Biham individual amplitudes marked states relative amplitude preserved amplification
site:arxiv.org forward backward subspaces Grover singular vectors amplitude amplification Jordan lemma left right rank one quantum singular value transform projected unitary
site:arxiv.org phase phase matched generalized Grover rotation SU2 Hoyer Long recurrence arbitrary phase exact formula
site:arxiv.org repeated two level pulse train transition probability SU2 exact recurrence arbitrary phases Vitanov Chebyshev
site:arxiv.org Floquet pumped charge arbitrary pulse multiport nonreciprocal transition probability symmetric time dependent Hamiltonian reverse drive reciprocity
site:arxiv.org multistate Landau Zener bow tie forward backward transfer counterintuitive transition reciprocity star swept single crossing branch populations
site:arxiv.org coherent driven pumping counting statistics direction forward reverse transition probabilities single mode channel charge transfer unitary transmissions
site:arxiv.org singular vectors unitary quantum alternating amplitude amplification projectors cycle 2026
"amplitude amplification" "relative" probabilities marked states amplified 2026 uniform conditional distribution Grover algorithm
"pumped charge" "amplitude amplification" coherent transfer pump multiport signed differences repeated sweeps
~~~

## Supplemental screen before the checks

Reused the marked-state search below. The second-port prediction involves a squared coefficient $(3-4q)^2$ multiplying the forward gain and $-4(1-q)$ multiplying the reverse probe. Their absolute values are at most 9 and 4. Varying $q$ costs at most 28 per unit on the unit cube, so use .042 as the conservative residual limit including meter error.

~~~text
site:arxiv.org amplitude amplification relative probability distribution marked states invariant good subspace Grover arbitrary phases amplitude ratios
~~~
