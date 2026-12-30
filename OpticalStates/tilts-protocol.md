# 45B · Can random arm angles test every phase harmonic?

30 December 2026 UTC · [Source 6397724](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/63977241418663b7ea8d9e71ce56d9264e5be438) · [Plan](../RESEARCH_PLAN.md)

## Smallest claim and literature

In [45A](fourcopies-proof.md) a path-pair contribution $g(t)$ is continuous and $2\pi$-periodic. At each tilt setting compare the two paths to a reference via unconditional rates. Test if a small error in replacing one weak path by four controls the distance of $g$ from a sine plus cosine, with **no** assumed harmonic cutoff. Vary two pairs of opposite angles with cosines $u$ and $1/2-u$, where $u$ is uniform from $-1/2$ to $1$. Their wave sum always equals one. Compare fixed, finite and continuous choices of tilt.

* [Caves, Fuchs, Manne and Renes, published](https://doi.org/10.1023/B%3AFOOP.0000019581.00318.a5), [§IV.B.1, Eqs. (4.11)–(4.13)](https://arxiv.org/pdf/quant-ph/0306179#page=7) already exclude higher spherical harmonics using every spatial rotation of a trine frame. Compare [rotation boxes, Lemma 2](https://doi.org/10.1007/s00220-024-05123-2) on degree bounds from spin. The present variable is one optical phase. Neither a full sphere of inputs nor a bounded spin representation is given.
* [45A's survey](fourcopies-protocol.md) covers [Sorkin's bi-additivity](https://doi.org/10.1142/S021773239400294X), the [five-path experiment, Eq. (4)](https://doi.org/10.1088/1367-2630/aa5d98) and detector issues. The extra premise here concerns the effect of a phase-preserving replacement on one particular pair statistic. A zero third difference alone fails.
* Compare [integral Wilson equations, Eq. (1.1), manuscript](https://arxiv.org/pdf/1603.02064#page=2), Fourier multipliers for convolution and [oscillatory integral estimates](https://doi.org/10.1007/s00209-017-1956-2). For measurement see [Zhu and Ying, §1](https://arxiv.org/abs/1912.00304) on the need for independent conditional samples to estimate a squared mean in another field. These methods are established. No priority asserted for an optical application. Coverage includes references in 45A and subsequent indexing of frame functions, stability and optical measurement. Some access by indexed excerpt or preprint.

## Comparison fixed before derivation

1. Compare the norm of the full discrepancy on independent uniform phase and tilt, the discrepancy after averaging over tilt, and the strongest possible pointwise inference. Seek a fully explicit constant valid to unbounded order and test a proposed sharp value by independent quadrature. Check small noninterchangeability, a constant background, a phase spike, a finite menu and high multiples. No smallness condition on $g$ except what probabilities imply.
2. Use the same input and optics as [45A](fourcopies-check.md), with weights $(1/3,1/6,1/6,1/6,1/6)$. Check actual blocked and unblocked trials with the reference on and off. Include $k=1,2,3,5,7,144$ and 882768, and at least one unequal copy. Check low harmonics to $10^{-8}$ using a separate propagation algorithm, refine quadrature separately from random draws, retain broken assumptions. Record seeds. No fits on held-out cases.
3. Primary comparison concerns root mean square observed replacement error at most .01 versus at least .10, including all contamination in those bounds. Use independent repeated measurements, size and miss each below .01. Give the number of launches, a finite hardware warning and the conventional single-excitation comparison. No claim of a new count law.

## Queries

~~~text
1 site:arxiv.org higher order interference experimental phase tests Fourier harmonic Born rule multiple paths phase tomography random phases generalized interferometer Sorkin
2 stability of Wilson functional equation cosine translation operators on compact group spectral gap circle L2 approximate d'Alembert
3 site:arxiv.org finite differences characterization Fourier harmonics circle convolution spectral gap random translation compact abelian group Rajchman irrational walks
4 site:arxiv.org functional equation characterize first harmonic sphere frame functions Gleason dimension two POVM trine polygon angles group rotations tight frames
5 site:arxiv.org phase-only interference Sorkin random phases replacing weak paths phase modulation linear quantum tomography robustness high harmonic test
6 site:arxiv.org Fourier sampling stability rotational correlations quantum Jones harmonic bound operational multiple paths
7 site:arxiv.org squared regression error two replicates noisy binary repeated observations estimate conditional variance double sampling problem randomized inputs
8 site:arxiv.org Fourier integral van der Corput lemma second derivative stationary phase explicit constant inequality Stein oscillatory
9 site:arxiv.org error harmonic estimation average squared conditional probability repeated trials double sampling Bellman residuals impartial unbiased estimate squared error
10 site:arxiv.org approximate Gleason theorem quantitative frame function stability qubit Bloch covariant uniform L2 harmonic group Born
11 site:arxiv.org general frames restricted POVMs qubits spherical harmonics trine POVM polygons Caves Fuchs higher harmonics
12 site:arxiv.org double sampling problem Bellman residual independent unbiased squares two samples random design
13 site:arxiv.org stability of translations mean value equation Fourier support circle approximation functional equation Wilson convolution character stability sup-norm
14 site:arxiv.org phase measurement rotation boxes operational restriction Fourier coefficient degree 2026 rotation metrology spin-bounded semidefinite
15 site:arxiv.org qubit Gleason theorem trine tetrahedral constraints 2025 frame functions noncontextual qubit effects
~~~
