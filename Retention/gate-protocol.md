# 31B · Does waiting for every path suffice?

28 December 2026 UTC · [Source a946b10](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a946b1047031a05aad148bf7e803bb99fc3caf11) · [Receiver boundary](pad.md)

## Small claim

A passive balanced interferometer delivers two delayed copies of an unknown finite pulse to one surface. Monitor only the difference output, starting at the earliest possible arrival. What fraction of incident energy is guaranteed to be visible by a given deadline? Compare a general pair of independent waves, a known splitting of one wave and an incoherent propagation model. Ask for the worst pulse at fixed duration, including the endpoint at the last possible arrival and observation that stops just short of that time. Do not count the energy in the other port as missing from the physical balance.

## Prior work before derivation

* The [Bardos–Lebeau–Rauch boundary result](https://doi.org/10.1137/0330055) concerns observation of the scalar wave equation under geometric and boundary hypotheses. A projection of two fields onto one outgoing combination is a different observation. [Cui, Laurent and Wang, ESAIM COCV (2020)](https://doi.org/10.1051/cocv/2020004), [Eqs. (1.10)–(1.11), Theorem 1.3](https://arxiv.org/abs/1810.00512), require a positive matrix along the ray for the coupled problem without boundary. [The Graph Geometric Control Condition, manuscript](https://arxiv.org/abs/2503.18864), Theorem 1.2 and p. 11 examples, uses open observation sets and Kirchhoff conditions. No direct application of those wave theorems here.
* **Full gate already covered.** [Kolountzakis and Révész, Canadian J. Math. (2006)](https://doi.org/10.4153/CJM-2006-017-8), [§4, Corollary 1 and (18)–(19)](https://arxiv.org/abs/math/0302193), give the Boas–Kac extremum for supported positive definite functions via Fejér. Autocorrelation is such a function. Equivalently [Haagerup and de la Harpe, Proc. AMS](https://doi.org/10.2307/2159255), Theorem 1, give the numerical radius of a nilpotent shift. [Krenedits and Révész](https://arxiv.org/abs/1304.0071) study the corresponding group problem. Use a direct interval argument to handle actual endpoints and complex phases.
* **First-difference matrix already solved.** [Kaarnioja, JCTA (2021)](https://doi.org/10.1016/j.jcta.2020.105353), [Theorem 3.1 and proof](https://arxiv.org/abs/2002.03337), determines the largest squared singular value of the triangular summation matrix via its inverse tridiagonal problem. [Subsequent resolvent study, manuscript](https://arxiv.org/abs/2505.12901), Theorem 1, treats a wider class of contractions. The remaining calculation assembles the different chain lengths and terminal conditions produced by a **partly closed** time gate. Treat this as an application unless a genuinely different claim emerges.
* [Time-bin superposition experiment](https://arxiv.org/abs/2308.05523), Fig. 3 and discussion on p. 4, compares time-resolved discrimination with postselected interferometer trees. [Dark-state analysis](https://arxiv.org/abs/2404.12677), Eqs. (7)–(10), concerns repeated projective interrogation. Consulted as manuscripts. We ask about total integrated output on every launch in a single pass. Searches included earlier and later matrix work, optical interference, pulse trains and distributed control. Access varied from indexed abstracts to full preprints. No priority claim.

## Frozen comparison

Use square-integrable complex envelopes supported in a window of width W, a nondispersive relative delay d and constant phase. Normalize energy to one. The unknown shape may concentrate in any part of the window. At each instant apply two unitary balanced splitters and pure propagation, spare input empty. Under ordinary wave optics both output energies are integrals of squared fields. Standard quantum optics gives the identical probabilities for one ideal photon in that temporal mode. A classical particle taking either path and then either port with equal independent probabilities gives an incoherent sum. A shortest-only rule using the near arm and a balanced output cannot produce delayed interference. Also test two independent occupied paths, either arm blocked, d = 0, port exchange and a deliberately wrong phase.

* Seek a sharp guarantee in each of the three regimes before the last direct arrival, between the direct and delayed deadlines, and after both. Try to falsify any jump at the end by refining the time coordinate with noninteger W/d and a closing gap smaller than a sample. Do not impose a bandwidth unless needed. State whether the result can control a real wave with finite bandwidth or leakage. Flag any device premise introduced.
* Use d as the time unit, widths .5, 1, 1.25, 2, 3, 3.5, 5, 8 and 16. Hold out 2.375 and 4.125 with phase 1.13. Test gates before W, at W, between deadlines, exactly at W+1 and later. Compare direct optical propagation and a matrix spectrum constructed independently of the analytical solution. Identity tolerance $10^{-9}$, numerical eigenvalue tolerance $10^{-7}$. Refine time and number of random trials separately. Store all failures.
* One prespecified physical comparison uses W = 3d and the gate ending at W, with an extremizing coherent three-slot input. An incoherent equal-path equal-exit model must give at least .25 at the watched exit in this gate. On 512 independent normalized launches, score in [0,1], challenge it for mean below .15 with total adverse systematic error .010. Require size below .005 and power above .95. Include 99% simultaneous sampling checks. Record both outputs including the late tail, with every launch retained. No assumption that a coherent wave makes a count is needed.


## Search ledger

~~~text
n5836  geometric control condition exact observability wave equation Bardos Lebeau Rauch all rays boundary time counterexample system graphs coupled waves destructive interference observation graph
n5837  simultaneous observability multi speed wave equations single observation geometry network graph star node trapped modes equal lengths wave reflection shortest time
n5838  interferometer dark port intensity finite duration pulse time delay autocorrelation maximum numerical radius truncated shift Haagerup de la Harpe optical delayed coherence
n5839  two arm interferometer visibility maximum compact support delay numerical radius finite translation exact time duration pulse train autocorrelation cos
n5840  minimum detection probability quantum walk dark states survival finite time repeated projective measurements unobservable subspace hitting times stroboscopic detection
n5841  observability passive linear systems one output photon dark modes trapped light optical bound states in continuum shared channel reflection two resonators passive quantum linear systems Yamamoto
n5842  sharp maximum normalized autocorrelation finite support function shift interval Boas Kac Caratheodory Fejer problem positive definite functions discrete cyclic intervals
n5843  maximum coherence time interferometer finite duration pulse visibility unequal delays temporal quantum eraser bound autocorrelation finite train states optical pulses
n5844  observability differential delay time shifted series boundary observability transport networks multi paths branches cancellation minimum time
n5845  observable wave optical dark state interferometer broadband pulses spectral phase Michelson delay coherent perfect absorption temporal coupled mode zero output energy through port
n5846  Haagerup de la Harpe numerical radius nilpotent operator theorem truncated shift equality DOI cosine
n5847  graph geometric control wave networks boundary observation interior vertices hidden modes coupled waves exact observability geometric control matrix rays time
n5848  bound states in continuum two cavities Friedrich Wintgen cancellation symmetry breaking Q inverse square law review coupled mode theory
n5849  smallest singular value lower triangular Toeplitz difference matrix first difference order n 2 sin pi 4n+2 inverse summation finite horizon
n5850  norm powers of the Volterra operator matrix of ones triangular spectral norm exact 1/2sin(π/(4n+2)) Cesaro
n5851  wave equation systems partially observed coupled waves observability constant Gramian along ray polarization Klein Lissy Zuazua
n5852  upper bound modulus autocorrelation function finite support time pulse delay Boas Kac Fejer positive definite extremal function interval real line
n5853  optical pulse train delay interferometer adjacent visibility bit phase coding quantum time bins error probability sine coefficients optimal states
n5854  Mach Zehnder time bin QKD optimal states sine amplitudes cosine error minimum block sequential differential phase shift encoding
n5855  finite observation energy optical pulse train interferometer optimal minimum error phase adjacent time slot detector pulse loss initial final bins observation window
n5856  first order difference lower bidiagonal matrix singular values boundary conditions discrete Laplacian eigenvectors Dirichlet Neumann 2n+1 sine tridiagonal Yueh 2005
n5857  singular values triangular matrix ones exact Strang sine cosine transforms type VI odd denominator 2n+1 discrete Laplace
n5858  finite observation time delay interferometer optical autocorrelation complex field time domain balanced beam splitter signal optical coherence Michelson classical photodetectors visibility phase
n5859  Bardos Lebeau Rauch geometric control condition observation wave equation every ray optimal time observability GCC DOI 1992
n5860  Haagerup de la Harpe numerical radius nilpotent proof theorem DOI 1992 proceedings
n5861  observability wave system coupled geometric condition Gramian high frequency Cui Laurent Wang 2023
n5862  "Bounds on the spectrum of nonsingular triangular" DOI
n5863  "On pointwise estimates of positive definite functions with given support" journal DOI
n5864  "Observability Inequality of Coupled Wave Equations" DOI Cui
n5865  "graph geometric control condition" Kirchhoff 2026 publication
n5866  Mach-Zehnder interferometer pulse interferometric autocorrelation time domain pulse duration coherent fields autocorrelation delay visibility experiments femtosecond beamsplitter pulse train
n5867  delay interferometer finite pulses beamsplitter arrival time bins single photon phase controls temporal shift interferometer first and last peaks time resolved output equal amplitudes wavepackets arxiv
n5868  optical multi pulse delay line interferometer two output detectors phase shift time domain balanced power signals energy overlapping output fields equation Mach Zehnder pulses arrival time photodetection two time bins Franson experiment
n5869  optical pulse time frequency measurement first order field autocorrelation delay interferometer equations pulse replicas constructive destructive integrated intensity
n5870  "Haagerup" "numerical radius of a nilpotent" subsequent generalizations power inequality 2025
n5871  "Theorem 3.1" triangular 0,1 matrices Kaarnioja sin spectra refinement 2025
n5872  Boas Kac problem subsequent pointwise estimates Fejer 2026 LCA groups interval Kolountzakis Revesz
~~~
