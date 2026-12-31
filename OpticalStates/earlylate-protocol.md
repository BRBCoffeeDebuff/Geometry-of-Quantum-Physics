# 47X · How much light must be collected before and after the shift?

30 December 2026 UTC · [Source d7e3349](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d7e3349c57378837d92311962cb9ebe9ea5b1190) · [Plan](../RESEARCH_PLAN.md)

## Sources and question

Replace a continuum with a balanced interferometer whose arms differ by one orthogonal time bin. Feed one signal port, vacuum at the other. Collect one output. The signal is shifted in one known bin by an unknown sign. How does the minimum in [47V](lostfield-proof.md) depend on the two ends of the collection window? Test [47W](edgecost-proof.md) with both a finite excitation budget and finite duration.

* [Lupo, Giovannetti and Mancini, (1)–(6)](https://doi.org/10.1103/PhysRevLett.104.030501) analyze bosonic memory channels and collective attenuation modes. [An optical implementation of a differential interferometer, Fig. 5](https://doi.org/10.1109/JLT.2020.2965825) uses two photodiodes. Here the other output is unavailable. [Tsang, introduction](https://doi.org/10.1103/PhysRevLett.102.250403) addresses estimation with records on both sides of an event.
* [Tan, Theorem 1](https://arxiv.org/pdf/1803.04516#page=6), manuscript, treats a tridiagonal family. Discrete Green functions, least squares for first differences, colored-noise filtering and variance identities are established methods. See [38F](memory-protocol.md) for the distinction between a stored past and a fresh receiver and [41I](halftime-protocol.md) for other delayed paths. The intended comparison is exact discrete decision under a one-output restriction and the joint budget cost. No priority claim from indexed sources and excerpts.

## Fixed checks

Label the incident shift time zero, with output copies at 0 and 1, collect $l$ bins ending at 0 and $r$ starting at 1. Allow all preparations of the relevant incident modes plus one untouched memory, with no access to uncollected light. Compare balanced, off-center, long future only, and disconnected bins. Use unit coherent displacement difference for rates. Compare 3+3 and 1+5 at difference .6 with [47V](lostfield.md) preparation budget 16 in each of two modes. Fair blind signs, .002 maximum absolute error bias per model and .01 risks. Check per-bin null outcomes before the shift. Verify by explicit passive optics and independent linear solves to $10^{-7}$, include 2+7, 7+2, and 16+16. For simultaneous growth of resources test geometric sequences, track numerical saturation and compare Gaussian versus confined directions.

## Queries

~~~text
1 quantum sensing delay interferometer discrete time bin displacement coherent field finite observation time loss matched filter dark port shot noise waveform
2 site:arxiv.org interferometer delay memory channel intersymbol interference finite duration Gaussian additive bosonic channel correlated noise Toeplitz displacement detection time-bin entanglement
3 site:arxiv.org finite integration time noise zero matched filter singular noise spectral density first differences Toeplitz inverse shifted pulse optimal detector pretrigger
4 site:arxiv.org time delay interferometry zero noise power spectrum matched filter sensitivity window waveform finite time boundary displacement
5 site:arxiv.org causal waveform detection smoothing retrodiction quantum estimation delayed observations Tsang quantum sensor smoothing light noise
6 site:arxiv.org Gaussian bosonic memory channels quantum capacity temporal delay unitary decomposition nearest neighbor passive singular values noise
7 site:arxiv.org time bin delayed interferometer discrete Laplacian finite key photon quantum coherent signals phase differences measurement path graph
8 site:arxiv.org Lupo Mancini bosonic lossy memory channels singular value modes transmissivities attenuation memory eigenmodes
9 site:arxiv.org tridiagonal discrete Laplacian inverse Green function path Dirichlet interval Brownian bridge covariance Toeplitz difference matrix inverse
10 site:arxiv.org time bin pulse interference Mach Zehnder imbalanced one bin optical delay input output beam splitter difference consecutive pulses two mode displacement
11 site:arxiv.org sensing optimal mode mixing loss continuous variable waveforms homodyne bosonic unitary matched filters ancilla distributed sensing optimal design
~~~
