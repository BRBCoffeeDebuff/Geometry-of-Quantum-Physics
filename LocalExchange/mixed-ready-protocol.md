# 61Q · How much room does one mark need with a mixed ready state?

31 December 2026 UTC · [Source f9565769](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f956576902754dadae45b32054bd34cc34bef626) · [Plan](../RESEARCH_PLAN.md)

## Screen and precise target

Replace the pure ready state of [61P](after-click.md) by a density operator independent of a single-excitation input in $N$ modes. Retain a closed isometry acting on the input times every occupied device state. Count the entire physical output subspace for a click with specified vacuum or payment, including any discarded dynamical modes. An untouched purifier of a mixed input is excluded. Ask for a bound on this dimension $k$ from the effect $E$ of acceptance. Check whether a single direction ever suffices. Look for sharpness at uniform acceptance, including the four-slot comparison of 61P. Make no assumption that a dark coordinate of the input remains free of clicks.

* The central algebra is already present in [54J, geometric constraint and construction](../OpticalStates/silentletter-proof.md#the-geometric-constraint). A rank-one projection applied to orthogonal copies of an unknown state has $\operatorname{Tr}\sqrt E\le1$. [54J's screen](../OpticalStates/silentletter-protocol.md) includes [Sedlák et al., PRL 122, 170502 (2019), supplement after Eq. S.1](https://arxiv.org/pdf/1809.04552#page=2), [DOI](https://doi.org/10.1103/PhysRevLett.122.170502). One Bell result has probability $1/N^2$. Credit this mechanism and the trace norm inequality as prior. The earlier question priced a reversible optical encoding with a pure source and read its vacuum projection. Here the physical preparation itself can be mixed and no recovery guarantee is imposed.
* [Pellonpää and Tukiainen, Rep. Math. Phys. 79 (2017), Proposition 1](https://arxiv.org/pdf/1509.08886#page=16), [DOI](https://doi.org/10.1016/S0034-4877%2817%2930040-X), count the ancillary Hilbert space in a normal measurement, leaving a system output. Counting an entire accepted sector is different. [Buscemi, D'Ariano and Sacchi, PRA 68, 042113 (2003), Theorem 1 and Lemma 2](https://arxiv.org/pdf/quant-ph/0305180#page=3), [DOI](https://doi.org/10.1103/PhysRevA.68.042113), address dilation. [Mohammady and Miyadera, PRA 107, 022406 (2023), Definition 1](https://arxiv.org/pdf/2209.06024#page=3), [DOI](https://doi.org/10.1103/PhysRevA.107.022406), consider full-rank preserving channels. We allow extra initially blank coordinates. No claim about the thermodynamic cost of their preparation.
* Check the remaining connection to an observable finite-error bound with two optical calibrations and a leakage measurement. Compare with [30J](../Absorption/room-protocol.md) which bounds the rank in each pure component before averaging a linear score. Related measurement, absorption, teleportation and marginal problems were searched, including recent work. Only selected accessible texts and references were traced. No priority inference.

## Frozen comparison

Use the [61P apparatus](after-click-protocol.md) and hypothetical fresh samples of the same size, $w=1/4,F=1/2,P=1/8$. Target $k\le1$ against fully absorbed, flat acceptance. Keep the same uncertainty, now testing the lower bound on $\operatorname{Tr}\sqrt E$ obtained by combining the volume and leakage restrictions. Reject if calibrated bounds are inconsistent or imply a value above one. Propagate the 0.012 margin for each rate simultaneously. Test 20,000 simulated experiments per case with all failures kept. Try to defeat any stronger conclusion with a mixed-state isometry. Compare the transparent device, one accepted direction at lower flat probability and a model violating optical order.

Test the matrix inequality by direct evolution of mixed states, via a purification, and by computing singular values. Try $N=2,3,4,8$ and hold out 5 and 6. Include nonuniform weights, repeated eigenvalues, an absent direction, nondivisible dimensions and a nonisometric control that identifies distinguishable inputs. Algebraic tolerance $10^{-8}$. Separate numerical feasibility and analytic attainability. Do not assign an energy or an irreversible mark to a dimension.

## Search log

~~~text
quantum measurement mixed probe ancillary state minimum dimension pointer rank measurement model sharp effect rank one nonprojective initial mixed state minimal normal measurement quantum instrument
site:arxiv.org quantum measurement effect determined by rank one projection on system ancilla mixed state trace square root POVM conclusive teleportation entanglement swapping inverse Schmidt coefficients probability
site:arxiv.org maximum mixed state probability quantum teleportation postselection 1/d^2 single pure outcome bound arbitrary Schmidt numbers Renyi one half
site:arxiv.org minimal ancilla dimension POVM mixed state implementation projective measurement pure effect Schmidt number mixed ancilla pointer rank 2026
site:arxiv.org physical realizability quantum effects unitary mixed state ancilla arbitrary dimension rank constraint projective measurement POVM quantum thermodynamics third law full rank apparatus
site:arxiv.org effect eigenvalues partial trace projector rank one bipartite weighted partial trace mixed state quantum marginal quantum Fan inequalities optimal bound projection
site:arxiv.org minimal rank joint state maximally mixed marginal ceil rank inequalities quantum marginal maximally mixed states bipartite
site:arxiv.org probability state conversion maximally entangled state stochastic postselection inverse Schmidt coefficients effective dimension pure teleportation 2025 2026
site:arxiv.org cross norm partial trace Schatten norm rank constrained conditional state Rényi 1/2 fidelity maximally entangled state projections
site:arxiv.org absorption probability many modes by single quantum detector mixed state thermal rank bound absorption efficiency mixed environment
site:arxiv.org partial trace rank projector ancilla mixed state exact realization effect minimal number von neumann projection dimension 2026
~~~
