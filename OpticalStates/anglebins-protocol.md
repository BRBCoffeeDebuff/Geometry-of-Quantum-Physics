# 51V · Is measuring a phase and compressing it the best use of a finite record?

30 December 2026 UTC · [Source 2dbdd94](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/2dbdd94befde925269ca1d4f830ef9da47ea4909) · [Plan](../RESEARCH_PLAN.md)

## Two classes of apparatus

Keep the clock in [51U](clockbits-proof.md). Compare arbitrary $k$-valued measurements to the following restriction. First produce one shift-covariant angle with no side label, then compress that angle to one of $k$ classical values before the late list. Allow arbitrary bins, classical randomness and list decoding. Fixed finite $k\ge m\ge2$. Seek the exact tradeoff in the restricted class and a proof or counterexample to equality with the unrestricted one. First test $m=2,k=3,B=0.5$. Check if a distinction survives even at very low mean and if there is a strict high-energy rate penalty compared with an unlimited record. Do not assume that a difference at finite budget proves an exponent gap.

## Overlap

* [Christ and Iliopoulou, Theorem 1.5, Eq. 1.18](https://arxiv.org/pdf/1808.08368#page=5) is the required Riesz–Sobolev comparison for three sets on a circle. See also [Tao, Thm 1.1](https://arxiv.org/pdf/1711.04337#page=2) on popular sums. [51U](clockbits-protocol.md) covers finite phase estimators and the difference between outcomes and angular orders.
* [Quantum metrology under coarse-grained measurement](https://doi.org/10.1364/OE.592671), abstract, concerns homodyne Fisher information. [Prior phase observables](onlyclock-protocol.md) distinguish post-processing of a canonical measurement from optimization over instruments. The conditional error in a late discrete classification is a different target.
* [Bae and Kwek, §2.2.3, Eq. 15](https://arxiv.org/pdf/1707.02571#page=11), [J. Phys. A](https://doi.org/10.1088/1751-8113/48/8/083001), give the established off-diagonal necessary condition for minimum-error decisions. Apply it in a dilation to the score operators for candidate regions, checking carefully whether the phase measurement can be optimal. Coverage is limited to accessible sources. No claim of priority.

## Tests

Compare an analytic interval overlap, normalized Toeplitz matrices, independent phase integration, an explicit change of three-output instrument at fixed input, and a fixed-budget trial optimized directly for the recorded alphabet. Bound omitted modes before comparing. Include irregular bins, the binary zero-energy control, and $m=3,k=4$. Require absolute agreement $10^{-8}$ in finite risk integrations. Search for both a strict finite gap and a failure of overly broad claims about memory.

## Queries

~~~text
1 optimal quantization phase binary side information finite messages error exponent circle covering antipodal sets clock phase estimation angular interval probability error tail
2 site:arxiv.org isodiametric inequality circle one dimensional torus Kneser Kemperman set difference diameter normalized Haar measure
3 site:arxiv.org phase estimation clock discrimination finite memory binning binary phase postmeasurement information covariance quantization error exponent nonadaptive finite outcomes
4 site:arxiv.org Riesz inverse problem circle circle covering potentials polarization max min Riesz energy squared cosecant kernels antipodal configurations distance inequality
5 site:arxiv.org entropy relative likelihood measurement energy time continuity phase translated mean energy finite outcomes clock discrimination phase discrete memory 2026
6 site:arxiv.org circle Riesz-Sobolev inequality compact Abelian groups equality arcs Christ Iliopoulou Kneser near popular sumsets convolution three sets
7 site:arxiv.org discrete coarse grained phase POVM canonical postprocessing phase covariant measurement post-processing equivalence angle finite partition phase observables optical measurements
8 site:arxiv.org Kneser Macbeath theorem torus Haar measure one-dimensional circle sumsets connected abelian group
9 site:arxiv.org quantized covariant phase measurement bins cost optimal coarse graining classification with shifted noise circular parameter estimation measurement outcomes 2026
10 site:arxiv.org uncertainty principle coarse graining phase and photon number angle angular momentum bins entropic uncertainty phase probability
11 site:arxiv.org optimal discrimination measurements Yuen Kennedy Lax Helstrom necessary condition P_i rho_i-rho_j P_j stationary cost optimal POVM Bayes phase operators
12 site:arxiv.org guessed phase finite outcomes postprocessing binning suboptimal quantum state discrimination phase canonical measurement coarse graining Yuen necessary conditions optimisation
13 site:arxiv.org time phase observable Hardy projections effects regularity coexistence support arcs phase operators range canonical measurement analytic kernel phase measurement Hardy unique effects
~~~
