# 66P · Can coherent light distinguish the blocked link from random independent efficiency?

31 December 2026 UTC · [Source 9aa79952](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9aa799523d65e7969d8f7e3b72031f3b8f0e679f) · [Plan](../RESEARCH_PLAN.md)

## Prior and question

Keep the [66O link](blockedpair.md). Compare its *coherent* response with mixtures of independent Poisson thinning and a setting-independent chance of a false light. Can a negative blank moment at an early read time survive **all** photon numbers? The negative two-photon effect at .8 is known from the 66O scan. The new test uses coherent intensities selected before propagating higher sectors.

* [Akhlaghi, Majedi and Lundeen, Eq. (1) and Fig. 2](https://arxiv.org/pdf/1108.3815#page=3), [Optics Express](https://doi.org/10.1364/OE.19.021305), already compare nonlinear response with exponential silence and probe with coherent states. [Hloušek, Straka and Ježek, Eq. (1)](https://arxiv.org/pdf/2109.08347#page=3), [published](https://doi.org/10.1063/5.0106987), compare two separate beams with their sum in **rates**.
* [Click moments, Eq. (3) and Supplement Eqs. (5)–(6)](https://arxiv.org/pdf/1503.08028#page=2), [PRL](https://doi.org/10.1103/PhysRevLett.115.023601), already use moment positivity to test states. Here the input is specified and the detector is tested. [64C](twoprices.md) uses two different transforms for a payment spectrum. Positivity of a variance is elementary.
* [Faupin, Lemm and Sigal, Theorem 1](https://arxiv.org/pdf/2110.04313#page=2), [PRL](https://doi.org/10.1103/PhysRevLett.128.150602), and [Elgart and Lemm, Theorem 2.2 and §3.2](https://arxiv.org/pdf/2611.02263#page=5), preprint, concern propagation in boson lattices. Seek an elementary bound for one cut at fixed time in this specific one-dimensional junction. Searches through later work and references on coherent detectors and photon subtraction give no priority guarantee. The remaining task is a controlled prediction for the device.

## Comparison before higher sectors

Launch a coherent pulse in site 0 with means $0,x,2x$, $x=.5$, s=.8. Compare $B(0)B(2x)-B(x)^2$ for unconditional blank probabilities, allowing dark probability .01 independent of the field after evolution. Test against any common nonnegative mixture of exponential blank responses in the launch mean. No nuisance parameters fitted. Include a two-efficiency example, real blocking versus a restricted final display, and a deliberately dose-dependent response. Check sensitivity at smaller doses. Only the .5 comparison is primary.

Use integer occupation walks through six photons, bound the omitted Poisson weight, the finite-box correction and polynomial truncation separately. Require total determinant interval width under .0005, agreement with an independent normalized sparse exponential on the same box within $10^{-9}$ per sector, and the 66O finite calculation within its boundary allowance. Start with radius 7. Refine if needed.

Use 15 million independent blocks *each* of vacuum plus double and two fresh singles, seed 66016. A success requires two confirmed blanks. Count everything else as zero, including incomplete blocks. Reject the common mixture below a difference of −.002 with adverse systematic allowance .0005 on the difference. A null constrains the specified transient model only if this demanding allowance is supported.

## Search log

~~~text
site:arxiv.org detector tomography no-click quantum detector coherent probes click probabilities nonlinear detectors coherent response Lundeen Feito
site:arxiv.org no-click probability nonclassicality witness vacuum probability inequality split two detectors arbitrary detectors click correlation positive covariance detector independent
site:arxiv.org single photon detector nonlinearity experimental superposition two beams detector response probabilities supralinearity photon statistics superlinear
site:arxiv.org nonlinear detection photon number response coherent probe click probabilities superlinear detector no clicks log-convexity classical mixed efficiency
site:arxiv.org Lieb Robinson bosons moment transport particle current few site leakage propagation light cone boundaries hopping bosonic lattice macroscopic transport
site:arxiv.org observation photon blockade waveguide detector no click probability saturable coherent state nonlinear two photon blockade scattering arrival
site:arxiv.org single-photon extraction deterministic two-level absorber no-click probability coherent pulse independent photons vacuum superposition
site:arxiv.org click statistics no click moment matrix Mandel Q nonclassicality criterion no click probabilities Chebyshev inequality multiplex Sperling Luis Bohmann
site:arxiv.org single photon detector superlinear detector tomography coherent state light 2025 2026 supralinearity two beam multiphoton nonclassicality detector
site:arxiv.org "no-click" inequality "log" classical states probability two intensities detector tomography nonlinear response random quantum efficiency
~~~
