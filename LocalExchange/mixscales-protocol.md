# 71N · Does a reversible mixer force two wave fields to use the same action scale?

1 January 2027 UTC · [Source ac8854b2](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ac8854b2f4de27ba34b6b80d8750f99a44ae0ab4) · [Plan](../RESEARCH_PLAN.md)

## Claim under scrutiny

Take one calibrated canonical pair per field with the central brackets of [70W](onecenter.md). Can a closed nontrivial rotation of the pairs, in *physical energy* coordinates, preserve distinct central scales? Distinguish their equality, either scale being constant and a numerical value. Compare a fixed angle in canonical coordinates after hidden rescaling. Seek a bounded test on two commuting amplitude records in the explicit conditionally Gaussian model. Check which assumptions are required for interpreting it.

## Prior results and differences

* [Sahoo, Theorem 2, (40)–(43)](https://arxiv.org/pdf/quant-ph/0301044#page=13), [J. Phys. A](https://doi.org/10.1088/0305-4470/37/3/031), obtains a common constant from algebraic composition and restriction. See [24A](../Composition/contact-protocol.md). [Diósi, 1995 preprint, (6) and the noise proposal on pp. 3–4](https://arxiv.org/pdf/quant-ph/9503023#page=3) discusses interactions with two scales in a different dynamical framework. The restriction to a closed, calibrated linear transformation matters.
* [Pawłowski and Czachor, Phys. Rev. A (2006)](https://doi.org/10.1103/PhysRevA.73.042111), [Eq. (22) and following bracket](https://arxiv.org/pdf/quant-ph/0512253#page=4), have mode-dependent central operators in a reducible representation and discuss beam-splitter states. A particular superposition does not specify an exact two-port Heisenberg map. [Sichani and Petersen, Theorem 1](https://arxiv.org/pdf/1609.07595#page=3), [IEEE TAC (2018)](https://doi.org/10.1109/TAC.2017.2726340), give the symplectic transfer condition for physically realizable linear quantum systems. Preserving commutators under closed mixing is standard.
* [A stable quantum Darmois–Skitovich theorem, Theorem 7 and Corollary 8](https://arxiv.org/pdf/1902.05298#page=6), [J. Math. Phys.](https://doi.org/10.1063/1.5122955), treats independent input states with product output under a nontrivial beam splitter. Here correlated gains are allowed and only one scalar statistic in a narrower mixture family is sought. [26M](../Fields/energy.md) already demonstrates the ambiguity of common noise in energy exchange.
* Search covered earlier and later composition, irreducibility, frequency-domain realizability and Gaussian mixing. It is incomplete. Treat the algebraic step as established reasoning. The question is which additional calibration is necessary and what can be measured.

## Before computation

Compare a lossless mixer on two equal-frequency modes with a hidden rescaling and with a purely digital rotation. Calibrate squared quadratures to energy per angular frequency, or label results as dimensionless only. Check cross-port brackets on the vacuum by truncated matrix products, and compare to the exact algebra on low occupations. Require agreement within $10^{-10}$ at two cutoffs. Keep a failure at the truncation edge. Cover no mixing, full exchange, balanced and held-out unequal angles.

For the primary illustrative test, given gains $V,W$, draw independent centered normal readings with those variances. Use one pair per launch. Subtract the mean cosine at argument twice each digitally balanced reading from the corresponding original mean. Compare a shared scale against independently sampled scales, each equally likely .05 or 1.95. Include constant, anti-correlated and held-out continuous examples. Calibrate linearity, phase, electronics, relative gains, loss, independent launches and all missing readings within .01 total bias on this bounded score. Reject zero expected contrast at a sample average above .08 with 30,000 independent pairs. Require both one-sided error bounds below .001. Check sampling separately at 3,000 and 30,000 within five standard errors plus $10^{-10}$ against integration, seed 71014. Ordinary quantum and classical Gaussian sources with random amplifier settings are comparators. Do not infer commutators from two simultaneous classical readings.

## Search log

~~~text
"different Planck constants" "commutators" interaction quantum mechanics mixing beam splitter quantum universality Sahoo scale invariance
"universality of Planck" "commutator" interaction different particles fields effective planck constant quantum mechanics Sahoo Lorenzo
site:arxiv.org "Planck constants" interaction quantum systems "different" universality Planck standard quantum mechanics algebra
"commutation relations" beam splitter passive mixing "different" noncanonical CCR central commutator reducible quantization Czachor photon beam splitter
site:arxiv.org "reducible" "beam splitter" CCR representations Czachor photonic fields Mach Zehnder correlations vacuum different modes
site:arxiv.org "central" "commutation relations" beam splitter input output CCR quantum optics passive transformation commutator loss noise
site:arxiv.org "different Planck" species interaction universality Planck constant Sahoo Terno composition Caves CCR
"central commutator" generalized free fields interacting "commutation" mixed sectors field normalization locality canonical commutation non irreducible
"beam splitter" commutation relations unitary two channel photon input output loss Leonhardt quantum optics passive modes Caves commutation coefficient
"passive" "commutation relations" linear quantum systems physical realizability commutators general symplectic unequal matrix scattering two mode theorem
site:arxiv.org "physical realizability" linear quantum systems general commutation relations matrix scattering preserves CCR loss theorem
quantum oscillators "different values of Planck" universality action constant interferometer experiments interacting particles proof
site:arxiv.org "Degree of entanglement as a physically ill-posed problem" Czachor beam splitter I1 I2 CCR commutators
site:arxiv.org "beam splitter" quantum Darmois Skitovich covariance product identically Gaussian stability universality bosonic states
site:arxiv.org passive beam splitter quadrature vacuum invariant quantum Gaussian product fields quantum central limit theorem Darmois Skitovich independence de Finetti
site:arxiv.org "Hamilton" "universality" Sahoo "Planck" composition quantum mechanics universal algebra later derivation
site:arxiv.org independent scale mixture Gaussian orthogonal mixing Maxwell theorem independence kurtosis two variables uncorrelated squares rotational test
site:arxiv.org beam splitter non Gaussianity cumulants fourth quadratures kurtosis entanglement passive linear optics mixing non-Gaussian scale mixtures
site:arxiv.org "beam splitter" "commutation relations" "reducible" Pawlowski Czachor canonical modes rotating I_1 I_2 interferometer
site:arxiv.org "universality of Planck" interactions scattering hbar Sahoo quantum mechanics composition systems different Planck constants revisited
site:arxiv.org "Degenerate" "Planck constants" Diósi consistency hbar interactions quantum systems
site:arxiv.org "physical realizability" lossless linear quantum system symplectic transfer function beam splitter unitary Boson scattering matrix
"two Planck constants" Diósi dynamics DOI 1995 1996 semiclassical limit interaction journal
"A Modified Frequency Domain Condition for the Physical Realizability" DOI physical realizability 2018
"beam splitter" "scale mixtures" Gaussian scale mixture mixing characteristic functions homodyne test independence randomized
"Gaussian scale mixture" homogeneity variance Laplace transform Jensen gap characteristic function equal variance test Gaussianity common scale
"beam splitter" Gaussian scale mixture test common random variance two homodyne rotations mixture thermal states shared hidden gains
"quantum Darmois" characteristic beam splitter quantum Gaussian test single quadrature shared scale characteristic Gaussian mixtures
site:arxiv.org "beam splitter" "central" noncanonical vacuum representations "Czachor" photonic field mode mixing commutator symmetry
~~~
