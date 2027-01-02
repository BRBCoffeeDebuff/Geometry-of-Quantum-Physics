# 79A · Does limited bandwidth force similar readings for close pulses?

1 January 2027 UTC · [Source 1b0c8e03](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/1b0c8e030088753b503c3dacf955ea29168c8df8) · [Plan](../RESEARCH_PLAN.md)

## Small claim and grounding

The [78Z reader](finitemeter.md) resolves much less than a picosecond on a finite pulse. Ask whether a hard optical band and fixed finite classical action alone actually bound the change in a local binary response to a translation. Require a counterexample with phase-insensitive readout from a finite observation window, if possible. Then isolate a sufficient **one-pair** operational assumption by mixing each waveform with an auxiliary of the same action. Find the minimum mixing weight for equal mean coherence operators and whether this supplies any conditional bound on individual prearranged readers.

* [Ben-Haim et al., discussion of noiseless sampling and noise, pp. 1–3](https://arxiv.org/pdf/1009.2221), [IEEE Trans. Information Theory 2012](https://doi.org/10.1109/TIT.2012.2197719), distinguish exact parametric recovery from the noisy time estimation problem. There is no general resolution limit from bandwidth alone in that setting.
* [Fleming bound, proof on p. 5](https://arxiv.org/pdf/0804.4618#page=5), [J. Phys. A 2008](https://doi.org/10.1088/1751-8113/41/40/405201), bounds overlap from generator variance. [Barnett and Croke, Eq. 12](https://arxiv.org/pdf/0810.1970#page=6) review optimal quantum discrimination. [Optimal single-shot discrimination of optical modes, IV A, Eqs. 31–32](https://arxiv.org/pdf/2012.11104#page=6), [PRA 2021](https://doi.org/10.1103/PhysRevA.103.052410), treats optical mode overlap and phase references. [2026 optical timing preprint](https://arxiv.org/abs/2602.20962) concerns estimation of continuous parameters. A two-choice event with a pre-existing timing reference is different from a simultaneous estimation problem.
* [Winter, proof of Lemma 2](https://arxiv.org/pdf/1507.07775#page=2), [CMP 2016](https://doi.org/10.1007/s00220-016-2609-8), already uses the positive and negative parts of a state difference to form two identical mixtures. [Schmid and Spekkens, Eq. 29](https://arxiv.org/pdf/1706.04588#page=9), [PRX 2018](https://doi.org/10.1103/PhysRevX.8.011015), and [a 2026 preprint, Theorems 1–2](https://arxiv.org/pdf/2607.26145#page=7) relate operational equivalences and discrimination. Check specifically which equivalence must hold for each hidden instruction. [27S](../WaveHistory/fringe.md) and [49I](../OpticalStates/dialrate.md) already warn that an average restriction does not constrain each reader.
* These are known tools. The proposed work is a consistency audit in this pulse model. Searches cover later citations and variants by method and titles. Full forward citation coverage and some journal texts were unavailable. No priority claim.

## Tests fixed before computation

Use a normalized rectangular spectrum, angular half-bandwidth $B$, fixed positive action, arbitrary global phase, and a delay difference $\delta$. Sweep $B\delta$ from $10^{-4}$ to the first zero, with zero, a later lobe and common phase as controls. Check whether two finite intensity samples can recover an unknown arrival and amplitude over an entire 2.1 ns range with $B=.001$ rad/ps. Include the ten 78Z offsets, independent random amplitudes and phases, an analytic inversion or monotone solve, 20,000 cases with seed 79001, and a deliberately imprecise readout. Require error below .001 ps for exact samples. Track the price in usable signal, precision, infinite pulse tails and control assumptions.

Compare the usual one-excitation calculation and unrestricted classical readout on the same normalized modes. Use direct Fourier integration and independent matrix diagonalization. For the four-wave mixture check probability and matrix residuals below $10^{-9}$, including a 50 ps Gaussian intensity spread and 4 ps shift as a separate comparator. Test whether lower admixture can equalize the second moments and whether two hidden responses can cancel a disagreement in the average. Keep deterministic precision distinct from photon counting noise. No prospective risk allocation or new lab result.

## Search log

~~~text
distinguish time shifted finite bandwidth pulses arbitrary resolution no noise classical waveform detection timing estimation quantum Helstrom bandwidth group delay
site:arxiv.org time delay minimum shift pulse distinguishable time bandwidth quantum temporal mode Mandelstam Tamm fidelity Fisher information optical time delay
site:arxiv.org optical pulses discrimination time translated temporal modes finite bandwidth states time localization superresolution Helstrom 2026
site:arxiv.org optical pulse time shift coherent state overlap finite energy phase reference phase randomized quantum ranging discrimination
site:arxiv.org distinguishability arbitrary response classical deterministic measurements pure states generalized probabilistic theories convex effects trace distance pure states no restriction
site:arxiv.org exact noiseless sampling time delays finite rate of innovation bandlimited pulse no resolution limit timing shift estimators
site:arxiv.org optical contextuality finite precision operational equivalences testing discrimination pure state continuity measurement responses Born probability noncontextuality Lipschitz trace distance
site:arxiv.org operational measurement distinguishability overlap nonorthogonal states noncontextual discrimination convexity quantum fidelity trace distance 2025
site:arxiv.org distinguishability single photon states Gaussian temporal modes shift pulse timing limit arbitrary phase deterministic receiver state trace distance optical bandwidth
site:arxiv.org superresolution temporal distinguishability time frequency shifts coherent pulse unknown phase reference estimation quantum limits time delay
site:arxiv.org cosine overlap lower bound survival probability time energy speed limit Fleming 1973 Mandelstam Tamm energy uncertainty time signals finite support
site:arxiv.org distance probability measurement distinguishability quantum geometry statistical length Wootters probability Fisher information one qubit Born metric effects convexity
site:arxiv.org minimum mixing probability quantum states identical adding states robustness trace distance Helstrom p q local state discrimination preparation equivalence
site:arxiv.org Schmid Spekkens discriminating nonorthogonal quantum states preparation contextuality operational equivalence boundary Helstrom robust states noncontextual
site:arxiv.org discrimination operational equivalence trace distance quantum states orthogonal mixture convex hull minimal dilution p/(1+p) robustness base norm
site:arxiv.org generalized probabilistic theories distance base norm distinguishability mixing ratio quantum states p 1+p robustness mixing
site:arxiv.org trace distance equal mixture decomposition Jordan decomposition positive negative part Audenaert Winter common state epsilon continuity bound
site:arxiv.org quantum discrimination distinguishable mixed state ensemble preparation equivalence minimum error noncontextuality two mixtures contextual advantage discrimination 2026
site:arxiv.org trace distance formula Helstrom probability optimal discrimination pure quantum states Barnett Croke review
site:arxiv.org optical pulses finite bandwidth detector superresolution interaction translated waveform shift deterministic noiseless ray projection matched filter frequency overlap simple proof
site:arxiv.org Winter tight uniform continuity bounds epsilon 1+epsilon omega Jordan decomposition triangle states trace distance entropy
site:arxiv.org trace norm decomposition t/(1+t) orthogonal auxiliary states mixtures close states Alicki Fannes Winter 2016
site:arxiv.org "trace distance" mixing minimal probability equal states robustness distinguishability probability robustness of individual states base norm mixing
site:arxiv.org distinguishability optimal single shot discrimination optical modes in two modes binary source 2025 2026
site:arxiv.org quantum detection pulses time shift distinguishability quantum speed limit carrier independent time Hanbury Mandelstam Tamm classical phase reference 2026
~~~
