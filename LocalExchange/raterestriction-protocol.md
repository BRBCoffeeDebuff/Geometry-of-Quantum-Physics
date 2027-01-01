# 81K · How much waveform similarity survives the correct target rates?

1 January 2027 UTC · [Source bb0dd949](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/bb0dd9496eccdbe35d4e64a36809a6f24580a081) · [Plan](../RESEARCH_PLAN.md)

## Question

Use [81J](separateprobes.md) with $d=e=0$ and the target plus probability fixed at $l=(1-1/\sqrt2)/2$ for **each** question. Allow distinct arbitrary tag states in product with each qubit. Maximize mean overlap with the target mode. First seek a rigorous improvement on $h=1-l$, including the possibility that the virtual calibration is suboptimal. Test attainability independently. An upper bound over compressed effects alone cannot demonstrate an actual receiver.

## Literature boundary

* [Heinosaari et al., Example 2 and Fig. 2](https://arxiv.org/pdf/1610.07319#page=14) and [the 81J log](separateprobes-protocol.md) cover the known two-program result. Those conditions do not constrain the target rates. [Approximate joint measurements, Props. 6–7](https://arxiv.org/pdf/0706.1415#page=12) and [binary compatibility, Theorems 1–2](https://arxiv.org/pdf/2407.07711#page=3) treat compatibility including the special role of unbiased effects. Avoid imposing unbiasedness.
* [Characterizing incompatibility via Naimark extensions, Theorem 2](https://arxiv.org/pdf/2011.11364#page=2) treats compatible dilations. [Chefles et al., Theorem 3](https://arxiv.org/pdf/quant-ph/0307227) is a route to realizing physical maps via Gram matrices. A dilation implementing the right outcome effects on virtual qubits need not respect the product structure on the four actual inputs. Use standard operator order and positivity, including [81H's shorted operator](oneblind.md).
* Searches across cited measurement programming, discrimination, calibration and qubit compatibility work did not locate this precise price with both target rates. Limited coverage, no claim of priority.

## Plan and failure tests

Use convexity and the symmetry exchanging the two settings. Seek both a direct numerical optimization over two variables and an independent analytical bound with a checkable certificate. Try explicit liftings and use positivity of Gram matrices for product inputs as a necessary check. Record a failed lift. Compare to an actual device with ideal rates even if optimality is open. Aim for $10^{-8}$ numerical agreement on the compressed optimization, $10^{-9}$ on receiver identities and .004 in sampled frequencies, seed 81011. Keep this an exact-limit design calculation unless a finite-error test is proved.

## Search log

~~~text
site:arxiv.org optimal approximation two qubit observables measurement error calibration biased observable fixed bias joint measurements compatibility Pauli Busch Reardon Smith
site:arxiv.org compatibility binary qubit observables biased necessary sufficient condition pair equally biased qubits joint POVM Yu
site:arxiv.org maximal programming fidelity biased qubit observables post-processing Pauli nonorthogonal measurement program vectors prepare measure fixed target output frequencies
site:arxiv.org state exclusion Gram matrix joint quantum measurement instrument multiple probe states nonorthogonal qubit programmable projective measurements postprocessing fidelity program
site:arxiv.org compatible biased approximation quantum effects eigenstate discrimination conditional outcome constraint state dependent calibration two axes uncertainty qubit
site:arxiv.org "post-processing assisted" optimal fidelity "programming" 2026 qubit programmable multimeter generalized observables separate inputs
site:arxiv.org sharp Naimark dilation program observables compatibility joint qubit positive operators inverse transition probabilities unambiguous state discrimination bounds POVM eigenvalues optical programmable
site:arxiv.org overlap Gram matrix prepare measure optimal discrimination side information state constraints estimation error qubit auxiliary target same setting calibration
site:arxiv.org "inverse" "mixed states" maximal weight of a pure state decomposition eigenvalue effect qubit projector Schur complement Lewenstein Sanpera
site:arxiv.org prepare-and-measure quantum state pure multidimensional leakage approximate qubits self testing dimensional leakage SDP Gram matrix arbitrary output probability constraint
~~~
