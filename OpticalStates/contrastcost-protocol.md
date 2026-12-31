# 44N · Information for the whole contrast curve

30 December 2026 UTC · [Source 1ab72ce](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/1ab72ce55e15b9478222003d2d7ae06f7876b1e4) · [Plan](../RESEARCH_PLAN.md)

## Comparison

Replace the ideal qubit table in [44L](bias-proof.md) by $(1+\gamma x\cdot y)/2$ with a single externally calibrated visibility $0\le\gamma\le1$. Ask whether arbitrary measurable records in that same model need as much information as a rotationally symmetric hemisphere construction. Compare a diluted pure model with a variationally chosen density. Probe reliability of the bound under systematic rate errors without assuming an exact qubit table on measured runs.

## Screen

* [Montina, Pfaffhauser and Wolf, Eqs. (10)–(15)](https://arxiv.org/pdf/1301.4441#page=4), [Phys. Rev. Lett.](https://doi.org/10.1103/PhysRevLett.111.160502), **already use** a threshold decision and weights of the form $f+\sqrt{\lambda+f^2}$ on a finite planar configuration with depolarization. Treat this construction as prior work. The remaining issue is a continuum proof, especially on the sphere, for general randomized records and a witness usable at finite precision.
* [Montina and Wolf, Theorems 1–2 and Lemma 1](https://arxiv.org/pdf/1402.6299), [Phys. Rev. A](https://doi.org/10.1103/PhysRevA.90.012309), give dual conditions and cap reductions. See [44L's broader search](bias-protocol.md) including their [subsequent algorithm, Fig. 2](https://arxiv.org/pdf/1512.03257#page=11). Compare the distinct task including entangled effects in the [2025 manuscript](https://arxiv.org/abs/2501.15807). Here the receiver answers a single binary question. No requirement of a finite record alphabet or a prescribed physical channel.
* Also searched for later analytic noisy cases, one-sided measurement dependence, classical channel simulation and communication rates. Some sources limited to preprints and indexed extracts. No priority claim for the density, method or value. The previous [stability study](lean-proof.md) altered a record at fixed ideal response. Here change the response.

## Tests fixed before extension

1. Solve the noisy problem on a circle and test the sphere independently. Compare zero noise, no signal, .5, .8, .95 and .99. Try the best hemisphere posterior, the known discrete planar expression and a uniform admixture. Require normalization, reversal symmetry and the correct binary rates. Investigate whether a bounded angular weighting can certify the optimum and give an explicit systematic-error penalty. Do not use perfect self-match.
2. Independently integrate conditional rates and compute the classical lower bound from angular kernels. Vary polynomial truncation, quadrature and simulation trial count separately. Test dual saturation to $10^{-8}$ on resolved interior cases. Find the one-bit crossing on each surface. An apparent gain caused by losing probability mass or an inconsistent noise calibration invalidates the inference.
3. One prospective sphere test assumes .95 ideal visibility and asks if any record carrying at most one bit of mutual information can explain the observations. Include .002 probability bias, size and miss at most .01, random independent settings, every trial used. If the exact bound is below one, retain that failure and make no unsupported rejection claim. Other cases exploratory.

## Queries

~~~text
1 site:arxiv.org Montina depolarizing noisy qubit classical communication simulation asymptotic capacity exact optimal Kochen Specker isotropic noise visibility 1.2088 Eq 15
2 site:arxiv.org "depolarizing channel" "asymptotic communication complexity" Montina Pfaffhauser analytical noisy qubit 1.238 optimization gamma
3 site:arxiv.org qubit classical record communication cost depolarizing channel hidden variable mutual information optimal entropy asinh hemisphere classical simulation posteriors
4 site:arxiv.org simulating noisy spin measurements classical communication noisy qubit visibility cost qubit channel Renner two bits 2025 2026 classical simulation
5 site:arxiv.org optimal classical information simulation noisy qubit hemisphere projective measurements nonlocality one sided measurement dependence Werner states communication entropy qubits sinh
6 site:arxiv.org depolarizing channel Montina analytical solution asymptotic rates probability plane qubit mutual information lower bound simulator classical message noise Wolf
7 site:arxiv.org noisy hyperbit optimality mutual information measurement information lower bounds classical qubit random access coding sphere Kochen Specker hidden variable information cost variable signaling
8 site:arxiv.org sphere cosine law nonlocality local classical model Werner states continuous one sided measurement dependent entropy shared randomness information cost 0.278 bits
9 site:arxiv.org noisy qubit channels optimality Kochen Specker POVM simulation communication Montina Wolf noise 2026 shared randomness entropy mutual information hyperbit lower bounds
10 site:arxiv.org optimal necessary sufficient dual conditions classical simulation arbitrary quantum communication processes qubit noisy symmetric analyzer analytic solution Kochen Specker depolarizing
11 site:arxiv.org 1.238 bits classical simulation noiseless qubit 1.2088 analytical solution 2d noisy depolarization plane communication cost two-way entanglement
12 "Montina" "depolarizing channel" "1.2088" planar one qubit asymptotic solution necessary sufficient 2014 optimality proof noisy phase channels mu
13 site:arxiv.org Montina Wolf "planar" channel "qubit" "asymptotic" optimizing proof validity analytical formula plane Kochen Specker
14 site:arxiv.org "cosine" probability hemisphere simulation "depolarizing" noisy qubit optimal simulation shared randomness Renner Werner state measurement 2026 response law
~~~
