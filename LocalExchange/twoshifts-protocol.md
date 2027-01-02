# 89J · Can two physical shifts calibrate energy without assuming a linear ruler?

2 January 2027 UTC · [Source 8445750c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/8445750c6355e193992538ea1f9211a616f3dbf3) · [Plan](../RESEARCH_PLAN.md)

## Claim to challenge

Take one repeatable excitation family with unknown nondecreasing energy E versus angular frequency on a band. Assume energy and time generator balances are independently calibrated. Two suppliers can exchange fixed angular frequencies a and b with repeatable, independently measured energy changes U and V. Require every allowed placement in a band of width $a+b$, or only a preselected finite set. Does an affine ruler follow? How much curvature can hide with a uniform absolute balance error? Look for a sharp worst deviation for monotone E, and a finite verification scheme at positive tolerance. Separate the energy offset, numerical scale, and assumption of individual exchanges.

## Prior work

* The exact periodicity core is **known**. [Fine and Wilf, Theorem 3](https://doi.org/10.1090/S0002-9939-1965-0174934-9) give the sum-of-periods length for continuous irrational periods. [84G](threecalibrations.md) already applies this to dilation comparisons and demonstrates a positive-tolerance failure with unrestricted continuous responses. [OutcomeGeometry](../OutcomeGeometry/order.md) uses ordering of multiples. [71O](twoledgers.md) assumes proportional rulers for each part. [31M](../Retention/recoil-proof.md) tests four-vector balance for a single scattering event.
* Compare [Spohn, proposition](https://arxiv.org/pdf/math-ph/0605069#page=2), [J. Stat. Phys.](https://doi.org/10.1007/s10955-006-9180-1), on smooth dispersion and collisional invariants with a family of pair collisions, and [Harper, Bustamante and Nazarenko, Thm. 1](https://arxiv.org/pdf/1212.3156#page=4), [J. Phys. A](https://doi.org/10.1088/1751-8113/46/24/245501), on the null space for wave triads. A clock resonance alone does not give a single packet's energy. [Zheng-Johansson](https://arxiv.org/abs/1302.2572), preprint, considers a thermodynamic approach to the common scale.
* [Galatolo and Sorrentino, Theorem 14](https://arxiv.org/pdf/2006.15937#page=10) obtain a Wasserstein stability rate for invariant measures of perturbations of Diophantine rotations. The operational quantity here is a worst **pointwise** energy error, with two independently priced shifts. Compare the usual [asymmetric distance approach](https://arxiv.org/abs/2002.02647) and shortest path bounds for systems of difference inequalities. Credit these ideas, test whether the exact envelope on the frequency band is attainable by ordered energy assignments, and count the finite settings needed to reach the same guarantee.
* Searched by periodicity, monotone calibration, discrepancies of translates, rotation stability, additive energy transfer, gas and wave collisions and envelope methods. Public versions and some snippets, no priority inference.

## Design before computing

Normalize the band and endpoint energy difference to one for the sharp comparison. Test the golden ratio conjugate, a rational quarter, a near-quarter and a nonzero price mismatch within tolerance. Center the main design on normalized per-exchange error .001. Try to reach the full bound with a finite orbit, refining the menu separately from the error. Compare to an independent linear program using general monotone ordinates and individual exchange inequalities to $10^{-7}$. Test the extremal curve via direct energy differences at all breakpoints and a dense mesh to $10^{-9}$, both shifts, zero error, a finite frequency calibration tolerance, and a deliberately broken nonmonotone variant. Preserve failures. Give an instrument precision rule and distinguish a conditional affine law from quantization.

## Search log

~~~text
"Fine and Wilf" approximate periods stability real periodic functions two irrational monotone cumulative distribution discrepancy
"approximate periods" monotone function irrational rotation stability uniform discrepancy interval bounded variation serious Fine Wilf
site:arxiv.org quantitative rigidity rotation number discrepancy approximate invariant measure irrational rotation Diophantine cumulative distribution conjugacy stability Lipschitz C0
site:arxiv.org statistical stability irrational rotations quantitative perturbation measure discrepancy circle rotations modulus continuous Diophantine exponent C0 conjugacies
site:arxiv.org inverse discrepancy single interval translates fixed length uniform distribution irrational arc probability discrepancy bound diophantine
site:arxiv.org discrepancy translates one interval irrational length rot circle stability uniform von Neumann equidistribution finite shifts bounded remainder
site:arxiv.org "discrepancy" "fixed length" interval rotations uniform measure single length all translates circle lower discrepancy arcs
site:arxiv.org quantitative "Pompeiu" problem interval torus discrepancy irrational arc measure all translations uniform one interval Diophantine
site:arxiv.org "bounded remainder sets" "translations" discrepancy irrational measure on circle fixed test arc norm approximation
site:arxiv.org "approximate invariance" "rotation" rigidity monotone circle homeomorphisms commutator rational denominator Diophantine modulus convergence
site:arxiv.org calibration frequency conversion conservation two incommensurate spacings energy affine quantum thermodynamics virtual temperatures resonance interactions Hamiltonian energy
site:arxiv.org collision invariants functional equations energy frequency exchange quantum Boltzmann resonances discrete velocities nonlinear energy affine constraints exchange network
site:arxiv.org energy quanta common Planck constant resonance conservation law nonlinearity exchange rates frequency conversion E proportional omega derivation harmonic frequencies
site:arxiv.org interaction energy conservation closes loop two qubits common scale different Planck constants experimentally quanta derivation linearity De Broglie action spectrum
site:arxiv.org empirical thermal equilibrium two incommensurate gaps universal thermometer virtual Gibbs distribution frequency gap increments uniqueness steady states passivity
site:arxiv.org shortest path bound sharp calibration monotone regression systems of difference constraints directed distance error approximate invariance one shift
site:arxiv.org two incommensurate energy gaps affine monotone two differences near translations Pexider finite interval stability approximate periodicity functions irrational
"discrepancy" "arcs of fixed length" probability measure circle translated intervals upper bound irrational test discrepancy Korn discrepancy interval measures
"discrepancy" fixed test interval rotation "discrepancy" arcs irrational length quantitative equidistribution measure inverse stability bounded slopes
"discrepancy" translates "fixed interval" torus circle normalized measure all translates one dimensional inversion gap
site:arxiv.org quantitative stability irrational rotation discrepancy invariant measure diophantine exact modulus bounded continued fraction Lipschitz rotations noise Wasserstein metric exponent one half circle
site:arxiv.org "cohomological equation" circle rotation monotone Lipschitz small divisors quantitative uniform norm derivative constrained modulus KAM
site:arxiv.org "difference constraints" shortest path sharp bounds Lipschitz extension asymmetric metric McShane Whitney graph feasible solutions
site:arxiv.org "semi-Lipschitz" asymmetric metric infimum extension directed distance McShane semi Lipschitz theorem
site:arxiv.org lattice covering triangles cyclic groups diameter directed Cayley graphs weighted circle Kronecker discrepancy covering radius optimization
site:arxiv.org covering density triangle lattice Fejes Toth Fary directed tile circle cyclic group two generator distance diameter difference inequalities
site:arxiv.org function oscillation modulus continuity translations noninteger rotation continued fractions single shift sharp monotone uniform derivative discrete
site:arxiv.org thermometry "incommensurate" "energy gaps" Gibbs state temperature ratios partial thermalization nonthermal steady state levels gap interactions arithmetic
site:arxiv.org "Planck constant" universal different particles value frequency energy proportionality interaction nonuniversal phenomenology
site:arxiv.org optical frequency conversion energy per photon proportional to frequency Manley Rowe relations non quantum proof energy conservation classical arrows photon flux
site:arxiv.org "conservation of energy" "Multiple Planck" different Planck constants interaction experiment systems universal unit
site:arxiv.org resonant wave turbulence Manley Rowe invariants isolated triad chains functional equations wave energy additive dispersion relation null space quadratic invariants clusters
site:arxiv.org non-local Poincare inequality two distances on interval irrational monotone translation discrete jump sharp stability
site:arxiv.org subadditive invariant Lipschitz extension prescription circle irrational arc interval energies directed modulus optimal monotonic functions envelope
~~~
