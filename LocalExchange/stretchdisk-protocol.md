# 80Y · Can one deterministic chord supply an arbitrary sequence of qubit signs?

1 January 2027 UTC · [Source 7c8784af](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/7c8784af194239db5778d7e4a812b5263850c87b) · [Plan](../RESEARCH_PLAN.md)

## Prior work and smallest claim

Use a **known** initial pure direction $s$ and a hidden cosine-law arrow. After each recorded sign update $s$ to the reported pole, then choose the next axis, possibly as a function of earlier signs. Compare all finite histories with the ordinary product of conditional squared overlaps. Seek a map on the projected disk preserving the transverse slice common to the old and new projection planes. Try stretching the surviving interval of each chord over the full chord. Quantify the necessary area expansion in projected coordinates and its significance for finite precision.

* [Aerts and Sassoli de Bianchi, Ann. Phys. (2014)](https://doi.org/10.1016/j.aop.2014.09.020), [Fig. 3 and Eqs. (56)–(57)](https://arxiv.org/pdf/1404.2429#page=17), already give the elastic-band representation of a binary projective reading. [80Q](freeaxis.md) resolves the input into independent latitude and longitude on a given branch. [80K](mandatory.md) excludes a universal deterministic arrow-only update without the preparation label.
* [Mihailescu and Urbański, Def. 5.1 and Eqs. (5.1)–(5.2)](https://arxiv.org/pdf/1907.13476#page=23), [journal DOI](https://doi.org/10.1017/etds.2020.42), and [Watanabe and Han, interval algorithm](https://arxiv.org/abs/1904.09782) cover affine expansions and interval coding. [79U](resetprice.md) already reuses a uniform balance by that expansion. We are looking for a geometric embedding with freely changing axes. There is no new random-number generation principle here.
* [Geiger and Kubin, arXiv:1303.6409, Proposition 7, Eqs. (35)–(37)](https://arxiv.org/pdf/1303.6409#page=6) give an information loss and Jacobian identity for piecewise bijections, and the pointwise density inequality. For input and output uniform on different areas this is already the needed expansion inequality. Use [the area formula in 80X](diskclock-protocol.md) for countably many Lipschitz pieces. This is a coordinate-specific statement, without a thermodynamic interpretation.
* Screened sequential hidden-state models, deterministic samplers, coding, Jacobian bounds, measurement resets and related conservation questions. The component theorems are known. No priority claim for the combination. Energy traffic is a separate question for the next checkpoint.

## Registered checks

Generate actual three-dimensional arrows and sign tests, with at least 200,000 samples, seed 80025. Include collinear and almost opposite axes, repeated measurements and adaptive noncoplanar axes with a held-out final choice. Compare the complete record frequencies with matrix projectors, tolerance .004 absolute on word frequencies. Test the inverse update and the local Jacobian by finite differences in two independent planar coordinates, refining the step. Keep round-off and finite seed support separate. Break the update by skipping the stretch, then test a finite-resolution version on a known unbiased sequence. Assess exactly which hidden and visible variables have to be carried forward.

## Search log

~~~text
site:arxiv.org generalized Luroth series map interval partitions probability digits independent Shannon entropy log slope dynamical systems
site:arxiv.org arithmetic coding inverse generalized Bernoulli shift piecewise linear full branch map log derivative entropy cylinder length
site:arxiv.org random number generation interval algorithm random target process uniform points recursive arbitrary adaptively chosen probabilities variable entropy Han Hoshi
site:arxiv.org measurement entropy hidden variable deterministic qubit projective consecutive measurements Kochen Specker simulation entropy area expansion continuous measurement trajectories
site:arxiv.org "Kochen-Specker model" qubit post measurement classical deterministic hidden variable uniform continuous entropy Jacobian update
site:arxiv.org deterministic Bernoulli shift measurement outcomes probability qubit projective repeated measurement Stern Gerlach deterministic shift map doubling hidden variables
site:arxiv.org entropy production hidden variable measurement deterministic maps invertible on each branch entropy gain Jacobian area formula information lost Geiger Kubin
site:arxiv.org dynamics entropy of random measurement qubit reset deterministic hidden variable area phase space dimension conditional entropy stochastic classical model measurement simulation cost
site:arxiv.org Lüroth map Lebesgue entropy generalized number expansions iid uniform affine maps partition probability Jacobian interval algorithm
site:arxiv.org Aerts generalized Bloch hidden measurement deterministic detector same random variable repeated measurements classical mechanism uniform disk chord probability
site:arxiv.org area preserving projection qubit hidden variable Kochen Specker qubit update rescale chord deterministic successive measurements affine stretch conditional states probability
site:arxiv.org linear expansion measurement trajectories interactive projective states quantum simulation "arithmetic coding" qubit hidden variable sequential measurements entropy Jacobian
site:arxiv.org energy conservation hidden variable Born rule reservoir simulation single qubit detector energy balance deterministic memory threshold stochastic electrodynamics detector energy
site:arxiv.org classical detector model event by event simulation beam splitter hidden variable adaptive learning machine conservation energy polarization reservoir Malus law thresholds
site:arxiv.org projective qubit measurement Kochen Specker hidden variable deterministic energy conserved reservoir threshold detector detector interaction energy transfer sign disk hidden variables classical sequential polarization
site:arxiv.org qubit measurement "energy conservation" photon detectors reservoir local memory hidden state threshold classical binary splitting probabilities phase dependent analyzer
site:arxiv.org "Kochen-Specker" qubit hidden variable coupling threshold model common uniform number Bell two nonparallel projectors sign simulation energy cost memory reset
site:arxiv.org shared uniform threshold coupling comonotone binary indicators joint nested events optimal transport Bernoulli hidden variable qubit sphere
site:arxiv.org "qubit" hidden variable one uniform random number sampling sign direction conditional probabilities Bell threshold Kochen Specker state dimension planar
site:arxiv.org qubit probability energy exchange Born rule hidden variable detector local reservoirs quantized action memory conservative urn Kolmogorov sequential
site:arxiv.org information loss deterministic maps Jacobian identity entropy inequality finite-to-one invertible density folding formula piecewise Geiger 2025
site:arxiv.org adaptive sequential measurement reset classical deterministic wave detector reservoir uniform energy threshold hidden variable model Malus law hysteresis
"Information Measures for Deterministic Input-Output Systems" Geiger DOI publication
~~~
