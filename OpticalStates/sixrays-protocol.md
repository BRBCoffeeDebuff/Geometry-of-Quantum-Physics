# 49U · Can a classical record replace the unknown input?

30 December 2026 UTC · [Source 9b958ef](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9b958ef4ba8fcf4cc1b6be41488ebf76e7e8c13c) · [Plan](../RESEARCH_PLAN.md)

## Test

Now give the [49C device](phaseprice-proof.md) one ideal qubit with unannounced equatorial phase $t$. No label, copy or correlated reference is available. Compare standard quantum propagation with an arbitrary quantum measurement on this input made once, **before** the analyzer settings, followed only by classical processing. Allow any classical alphabet and even centralized decoding of the three signs. Equivalently for a planar input disk require a probability law affine in both input coordinates and positive on the disk. [49T](allangles-proof.md) did not require this.

Use the three axes $-60^\circ,0^\circ,60^\circ$ and their simultaneous rotation by $30^\circ$. Retain all eight signs. Identify the induced input effects, paying attention to the six consecutive directions obtained by flipping signs. Check whether two common orientations give incompatible measurements, and derive a sharp noise test if possible. Compare with ignoring all but one reader. Include coincidence loss without selecting successful trials. Defer optimization over more angles.

## Earlier work

* [Pellonpää, Theorem 1](https://arxiv.org/pdf/1308.3154#page=9), [published](https://doi.org/10.1088/1751-8113/47/5/052002), relates compatibility of a rank-one observable to postprocessing. Here there may also be full-rank outcomes. The elementary range restriction on joint effects still applies.
* [Skrzypczyk and Cavalcanti, Eqs. 6–8](https://arxiv.org/pdf/1502.04926#page=2), [published](https://doi.org/10.1103/PhysRevA.92.022354), penalize a null record using the overlap between different projective bases. They establish the $1/n$ loss threshold for sharp projective tests. Use that logic for the effective multi-outcome qubit readout. Derive the tightness conditions for our rotated rank-one effects and scalar outcomes separately.
* [Uola et al., Prop. 1 and optimality section](https://arxiv.org/pdf/1604.08724#page=7), [published](https://doi.org/10.1103/PhysRevA.94.022109), cover the binary planar measurement benchmark. [D'Ariano and Macchiavello](https://doi.org/10.1103/PhysRevA.67.042306) study optimal phase-covariant cloning. An optimal individual fidelity does not identify the joint input measurement. [49C](phaseprice-protocol.md) has earlier channel comparisons.

The searches included later work on loss, compatibility, cloning and preparation constraints. They do not establish priority. This test uses an ordinary trusted qubit assumption. No claim of a Bell violation or of an assumption-free contextuality test.

## Frozen controls

Compute input effects by pulling projectors back through the Kraus operators. Test the formula at the maximally mixed state, aligned and opposite pure states, and held-out angles with seed 4921, absolute tolerance $10^{-10}$. Include a repeated orientation and a deliberately wrong sign map. Check any proposed sharp trade by an explicit positive joint measurement and a separate convex calculation. Distinguish visibility multiplying the incident transverse vector from recording efficiency. An experimental design needs unconditional frequencies, error bounds and independent preparation calibration. No simulated trials count as measurements.

## Queries

~~~text
1 compatibility equatorial qubit POVMs lossy rank-one effects detection efficiency 1/n exact joint measurability threshold zero click state steering classical measurement simulation
2 site:arxiv.org joint measurability lossy measurements 1/n rank one effects Skrzypczyk Cavalcanti detection loophole efficiency n steering rank one projectors 2026
3 site:arxiv.org equatorial qubit joint measurability noisy n symmetric observables thresholds 2/pi Uola Designolle steering binary regular polygon phase covariant cloning
4 site:arxiv.org preparation noncontextuality equatorial qubit parity oblivious multiplexing all measurements finite set preparation equivalence joint measurability 2025 2026
5 site:arxiv.org joint measurability measure prepare channels quantum cloning multiple copies sharpness phase covariant cloner three majority measurement compatibility broadcasting measurements Bell steering unknown input
6 site:arxiv.org phase covariant cloning symmetric extensions steering activation collective measurement projective equatorial joint measurement statistics majority qubit measurements entanglement breaking
7 site:arxiv.org joint measurability planar symmetric qubit measurement n sine pi 1/(n sin) steering inequality Jones Wiseman phase covariance compatibility Andrejic Kunjwal
8 site:arxiv.org n symmetric planar qubit observables joint measurability criteria sin sharp noise threshold Theorem 2026
9 site:arxiv.org Werner state steering equatorial measurements 2/pi tight bound linear steering inequality Jones Wiseman phase measurement homodyne
10 site:arxiv.org preparation noncontextuality single system measurement incompatibility equivalent steering equivalence state discrimination universal quantum prepare measure equivalence
11 site:arxiv.org rank-1 POVMs joint measurability post-processing Pellonpää compatible rank-1 observable post-processing maximal incompatibility loss two POVMs rank one
12 site:arxiv.org jointly measurable symmetric planar qubit POVMs regular hexagon trines rotated coarse graining noise robustness compatibility rank 1 unbiased polygons
13 site:arxiv.org phase covariant cloner clones local phase estimation three qubits optimal phase estimation independent local measurements trine phase POVM independent readouts 3 qubits six outcomes
14 site:arxiv.org multioutcome lossy measurements rank one steering compatibility threshold two mutually unbiased noise efficiency qubits joint measurements 2026
15 site:arxiv.org measurement incompatibility symmetric qubit measurements polygons joint measurement POVMs rotated POVM compatibility criterion phase observables
~~~
