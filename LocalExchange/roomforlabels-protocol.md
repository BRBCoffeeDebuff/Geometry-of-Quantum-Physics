# 76Q · How many uses can one closed memory hide?

1 January 2027 UTC · [Source 5b74242a](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/5b74242ab7fc63331eb09160296615b0bb6b3727) · [Plan](../RESEARCH_PLAN.md)

## Smallest difference and prior work

[76P](flagbudget.md) let a single intervention put old information into a fresh auxiliary. Give the device one finite closed memory, use it on a train, and allow the final reader to compare all returned systems together. Require that no spurious signed phase signal like [76O](swapsupply.md) be possible for any input, including a coherent label tied to the whole train. Bound the number of uses and find a measurable certificate for approximate failure. Test the distinction between local repeatability and complete replacement.

* [68W](trainpurity.md) and its [review](trainpurity-protocol.md) use one purity and [Rastegin, Eq. (3.7)](https://arxiv.org/pdf/1202.3853#page=4), [J. Stat. Phys.](https://doi.org/10.1007/s10955-012-0569-8), on a purification. [Wallman et al., Eq. (4), Props. 1 and 9](https://arxiv.org/abs/1503.07865), [NJP](https://doi.org/10.1088/1367-2630/17/11/113020), relate the channel's unitarity to output and Jamiołkowski purities. [Estimation study, Eq. (1)](https://arxiv.org/abs/2212.09319), [IEEE TIT](https://doi.org/10.1109/TIT.2023.3263645), uses a related convention. [Exchange estimator, Eq. (2)](https://arxiv.org/pdf/quant-ph/0203016#page=2), [PRL](https://doi.org/10.1103/PhysRevLett.88.217901), is standard.
* [Rybár and Ziman, Thms. 1–2](https://arxiv.org/abs/0808.3851), [PRA](https://doi.org/10.1103/PhysRevA.78.052114), address repeatability of individual uses. [Boes et al., Lemma 1](https://arxiv.org/abs/1804.03027), [PRX](https://doi.org/10.1103/PhysRevX.8.041016), exploit a mixed catalyst for dephasing. [Lie and Jeong, Cor. 2](https://arxiv.org/pdf/2010.14795#page=3), [PR Research](https://doi.org/10.1103/PhysRevResearch.3.013218), identify leakage for irreversible channels with pure auxiliaries. [73E](blankspace.md) concerns an incident code and a successful projection. Here include arbitrary mixed memories, the complete joint output and no postselection.
* [Zhou and Harrow, Thm. 2](https://arxiv.org/abs/2204.10341), [PRB](https://doi.org/10.1103/PhysRevB.106.L201104), relate fast entanglement growth to a unitary under rearrangement. [Intermediate memory costs, Thm. 1](https://arxiv.org/abs/2610.20536), preprint, concerns channel synthesis with a protected subsystem. Search covered mixed environments, complementarity, replacement, purity, dual unitaries and later work. Public articles and indexed excerpts, no priority claim. Retain only differences that help test the finite apparatus.

## Predeclared checks

Use a closed unitary on n equal input systems and one independent memory of dimension m. Seek a bound eliminating unknown initial memory purity with two exchange measurements. Check by a distinct rank argument, explicit partial swaps, exact replacement, marginally perfect but correlated records, full reversal, fresh resources, pure and mixed initial memories, and arbitrary complex gates. Tolerance $10^{-9}$. Check energy range separately for a ladder and test degeneracies. The proof may allow joint operations. A sufficiency statement for sequential use requires a causal construction.

For two binary inputs test a closed two-dimensional memory against independent maximally mixed replacement. Use two independent preparations per trial with retained entangled references, 8,000 trials, one signed exchange statistic, .01 systematic score allowance, one-sided risk .001 and joint calibration risk .001. Seek at least 95% power, 20,000 simulated campaigns, seed 76017. Keep every preparation and show how forgetting correlations can invalidate a conclusion. Other tests diagnostic.

## Search log

~~~text
quantum channel implementing erasure mixed state environment minimum dimension constant channel replacement swap quantum no hiding theorem arbitrary inputs entropy pure
site:arxiv.org mixed environment dimension prepare constant channel quantum channel replacer minimal dimension no hiding mixed ancilla swap
site:arxiv.org no hiding quantum erasure energy conservation replacement channel minimal environment mixed arbitrary state swap identity
site:arxiv.org quantum channels memory repeated uses repeatable channels finite memory non unital memoryless random channel replacer Kraus rank
site:arxiv.org universal quantum masker minimal safe state entropy dimension no hiding masking spectral conservation no masking theorem
site:arxiv.org quantum catalyst randomness masking dimension conservation catalytic erasure unital quantum memory initialization thermodynamics no leaking environmental dimension
site:arxiv.org thermostat replacement channel resetting quantum system finite bath energy spectrum size unitary interaction thermal operation quantum Horn
minimum dimension of finite quantum environment inducing completely depolarizing channel mixed ancilla quantum information no hiding theorem exact maximally mixed environment
site:arxiv.org energy conserving masking quantum states no masking power thermal masking quantum thermodynamics erasing
site:arxiv.org quantum masking Lie symmetry conserved quantity universal quantum masking covariance subsystem energy conservation
site:arxiv.org dual unitary gates conservation laws additive local charge conserved solitons swap energy dual unitaries
site:arxiv.org dual unitary circuits transport charge swapped local densities conserved quantities dual unitarity
site:arxiv.org energy conserving unitary exact thermalization reset system output replacement arbitrary finite bath swap minimum size conservation additive charges thermal
site:arxiv.org implementation depolarizing quantum channel mixed ancilla dimension lower bound d completely depolarizing channel swap
site:arxiv.org purity ratio Choi state output purity lower bound effective environment dimension channel Kraus rank swap entropy operator linear entropy
site:arxiv.org memory cost quantum channels finite mixed environment minimal dimension pure constant output trace distance ancilla dimension quantum simulator
site:arxiv.org approximating quantum channels low Kraus rank replacer channel input output entropy rank lower bound random isometry
site:arxiv.org quantum repeated interaction finite environment dimension channels process tensor rank entropy purity Choi states open system
"replacement channel" "mixed environment" dimension unitary quantum channels purification rank implementation resetting
"completely depolarizing channel" "environment dimension" maximally mixed dual unitary minimal size quantum
site:arxiv.org preparation "completely forgetful channel" "unitary" no hiding Kraus entropy environment dimension mixed
site:arxiv.org "purity" "environment dimension" purity output Choi state quantum channel estimation two-copy memory witness
site:arxiv.org "dual unitarity" channel depolarizing Hilbert Schmidt purity Choi quantum circuit dual unitary closeness maximally entangled
site:arxiv.org quantum channel robustness "replacer channel" entanglement purity inputs correlation mixed dimension unitarity
site:arxiv.org coherent information purity ratio Choi state input output quantum channel collision entropy purity lower bound
site:arxiv.org estimating environment dimension memory channels multiple uses product inputs dimension sequential generation hidden quantum memory purity
site:arxiv.org unitarity of noise Wallman average purity unitarity Choi output equation twirling average input purity randomized benchmarking
site:arxiv.org unitarity purity difference Choi state maximally mixed input relation complement channel minimal memory purity correlations
site:arxiv.org estimating unitarity quantum channels Choi state output swap purity difference Haar average maximally mixed
"Unitarity" "Choi" output purity average orthogonal inputs channel distinguishability Bloch vector randomized benchmarking
~~~
