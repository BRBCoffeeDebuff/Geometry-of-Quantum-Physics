# 84P · Can one calibration handle reader memory without assuming independent detection windows?

2 January 2027 UTC · [Source cc483bd5](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/cc483bd5f8b9a495a014044aa7267645c724c4f9) · [Plan](../RESEARCH_PLAN.md)

## Prior and proposed comparison

Use independent random physical port permutations before the two readers in [84O](repeatgate.md) and undo them on the recorded bit vectors. Take their centered inner product, without deleting any trials. Assume an unknown but fixed joint reader law conditional on the two physical input labels that is blind to the chosen wirings and to the experiment arm. Ask if even arbitrary correlations between the two outputs reduce to one calibrated coefficient on the sector with one photon per launch.

* [Qubit readout error mitigation with bit-flip averaging](https://doi.org/10.1126/sciadv.abi8009), [Eqs. (3)–(5)](https://arxiv.org/pdf/2106.05800#page=3), and [model-free mitigation](https://doi.org/10.1103/PhysRevA.105.032620) exploit random changes of basis and inversion on the records. The symmetry principle is standard. [Adaptive measurement randomized compiling](https://arxiv.org/abs/2312.14139), preprint abstract, concerns correlated measurement errors and classical feedback. Here use independent permutations of two single-excitation mode sets with a joint reader. We do not need the reader to conserve the number of marks.
* [84O literature](repeatgate-protocol.md) covers same-gate single photons, dead time and repeated labels. [Phase-averaged coherent states](https://arxiv.org/abs/1302.2011) are a related example of removing coherences by averaging phases. The single-photon dephasing identity used here is given directly. Searches by symmetrization, readout randomization, optical calibration and detector assignment. Inspected selected manuscripts and abstracts. No priority inference.

## Checks

Use all four physical paths including the center, independent uniform permutations per pulse and an independently prepared reference with the same logical port twice. Verify the matrix identity by explicitly averaging the 24 squared wirings per label pair to $10^{-10}$. Try ideal, inefficient, unread, replay, dead, an arbitrary stochastic reader and a biased memory device. Try identical wirings on both shots, and a reader informed of each wiring. Put the source uncertainty of 84O back in as a worst-case bound. Show at least one precision calculation accounting for error in the calibration and a separate deviation in the comparison statistic. Use 4096 pairs per arm and 4096 reference pairs. The reference assumes independent one-photon calibration, separately identify what happens if this cannot be guaranteed. Test how far the result depends on distinguishing nonzero gain from an ideal reader.

## Search log

~~~text
random detector assignment random swap detector blinding efficiency mismatch time shift quantum key distribution detector scrambling polarization afterpulsing
site:arxiv.org quantum random detector scrambling swapping efficiency mismatch Bob detector randomization bit mapped gating
site:arxiv.org randomized measurement twirling permutation readout errors multiqubit symmetrization bit flip averaging classical confusion matrix
site:arxiv.org random port permutations detection efficiency calibration memory effect autocorrelation dark counts optical beam splitter
site:arxiv.org threshold detector dead time random assignment multiphoton cross talk switching path attenuation efficiency mismatch detector scrambling
"Model-free readout-error mitigation" random single qubit bit flip twirling expectation result equation readout randomized permutations quantum
site:arxiv.org "Bit-flip averaging" Measurement error mitigation readout symmetrized errors bitstring
site:arxiv.org twirling readout errors quantum classical errors random permutations detectors representation Schur lemma symmetric alphabets exchangeable
optical quantum tomography "detector swapping" "efficiency" systematic errors swapping photodetectors permutation calibration beam splitter
site:arxiv.org symmetrization "readout" randomized compiling mid-circuit measurements correlated errors non-Markovian cross-shot detector memory
site:arxiv.org random phase number dephasing photon states independent phase randomization Poisson diagonal phase average Fock states optical tomography
site:arxiv.org random permutation twirl Schur readout channel arbitrary errors stochastic matrix measurement two copies Hamming shadow purity
~~~
