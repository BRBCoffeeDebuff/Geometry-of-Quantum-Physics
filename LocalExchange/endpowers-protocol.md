# 77C · Can two total action settings protect the transfer between them?

1 January 2027 UTC · [Source 9d3f622b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9d3f622b45405529c5f23da1e588852f018e8ddc) · [Plan](../RESEARCH_PLAN.md)

## Smallest target

Use one time independent canonical interaction $H=(A+NB)\cdot (Nn)/2+f(N)$ of fixed duration one. Require rigid rotation at each total by this generator, not just a rigid final state. Can upper bounds on transfer error and **local** rotation speed at two totals control worst fractional error at all intermediate totals with no known bound on $|A|,|B|$ or hidden whole turns? Try norms and convexity. Test the assumptions separately.

## Prior results

* [Pang and Brun, Eq. (28) and spin example](https://arxiv.org/pdf/1407.6091#page=6), [PRA](https://doi.org/10.1103/PhysRevA.90.022117). [Maximal quantum Fisher information for general su(2) parametrization processes, Eqs. (15)–(16)](https://arxiv.org/pdf/1503.05697#page=3), [PRA](https://doi.org/10.1103/PhysRevA.92.012312). This already gives the exact local rotation speed squared at spin one half, including the parallel and transverse contributions. We need its consequences between measured settings.
* [Robustness of quantum algorithms against coherent control errors, Thms. II.1–II.3](https://arxiv.org/pdf/2303.00618#page=4), [PRA](https://doi.org/10.1103/PhysRevA.109.012417) uses Lipschitz bounds. Compare [76Z](threehigh.md) with independent coefficient bounds. [Dragomir, Theorem 2, Eq. (2.3)](https://rgmia.org/papers/v10e/SBDFCGE.pdf#page=2), open manuscript, treats a convex function's deviation from its chord. A radial estimate needs an additional argument for the rotation axis and the observable.
* [77B references](wrappedprobes-protocol.md) cover random phase measurements and [76Y](edgetests.md) covers analytic finite witnesses and hidden whole rotations. Screen limited to indexed and accessible sources. No assertion of novelty.

## Predeclared design

Use only $N=1.2,1.8$. At each end use [76Z](threehigh.md) with zero distortion, three equally spaced phases, the same .012 angular margin, .003 independent calibration allowances for preparation and threshold, nine readings each. Use [77B](wrappedprobes.md) at **both** ends, same 32 independent pairs, .02 window, .01 angular error, .01 distribution error and .02 outlier ceiling. Reserve .001 joint calibration risk for the entire design. Require all six majorities and both 29-of-32 tests. Target a conditional worst error below .04 of total, .95 power at constant perfect exchange and sampling risk below .001. State which measurements can rule out which models. Keep losses.

Check the algebra against matrix derivatives and direct propagators. Stress large whole turns, noncommuting axes, zero speed, singular radii, missed endpoints and changes of interaction. Seek a matching bad example for exact endpoints. Refine the interior search and time or matrix calculation separately. Target reference agreement to $10^{-6}$ on moderate cases. Seed 77003. Simulated parameter searches have no bearing on the confidence level.

## Search log

~~~text
two level Hamiltonian linear parameter Bloch rotation sensitivity local generator radial transverse sinc quantum Fisher information Pang Brun SU2
SU(2) qubit estimation vector parameter Fisher information magnitude rotation direction sinc generator formula arxiv
SO(3) rotation vector exponential map left Jacobian singular values angular speed derivative sinc arxiv
Bloch rotation ensemble transfer two endpoint fidelity slope bounds robust quantum control worst case affine uncertainty static spin
spin inversion broadband pulse error analytic bounds interpolation pulse ensemble controllability composite pulses worst-case endpoint derivatives
sharp interpolation error convex function endpoints derivatives reverse Jensen Lipschitz Dragomir bound chord
geometric control no go robust complete population transfer spin uncertainty static Hamiltonian derivatives phase optical readout
site:arxiv.org SU(2) parameterization local generator n theta derivative angular velocity Fisher information exact SU2 formula Hamiltonian estimation
site:arxiv.org robust ensemble qubit performance worst case Lipschitz sensitivity bounds pulse spin transfer error uncertain hamiltonian
site:arxiv.org SO(3) right jacobian exponential map formula SO(3) derivative rotation vector Sola micro lie theory
~~~
