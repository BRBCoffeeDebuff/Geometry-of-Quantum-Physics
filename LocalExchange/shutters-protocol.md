# 61A · Can a finite library of temporal shutters certify that the receiver integrates each pulse?

31 December 2026 UTC · [Source c404659a](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/c404659a707046d19620e94d9834f66b1450b3b2) · [Plan](../RESEARCH_PLAN.md)

## Claim before computation

Keep the twelve choices of corresponding and crossed analyzers in [60Z](profiles.md), but let each side independently apply a prescribed time mask in the gate. The benchmark has one known temporal mode on each side and polarization-independent loss. Try to match all four cells at all masks in a finite library by a single common classical source and fixed local monotone temporal receiver per laboratory. Allow the design to know the library but no information about the actual choices. Examine a continuum of new shutters and count the number of direction changes needed.

## Prior results

- [Alon, Theorem 1.2](https://www.cs.tau.ac.il/~nogaa/PDFS/necklace1.pdf#page=2), [Adv. Math. 63, 247 (1987)](https://doi.org/10.1016/0001-8708(87)90055-7) gives exactly the continuous equal-division theorem and cut budget. See [de Longueville and Živaljević, Theorem 2](https://arxiv.org/pdf/math/0610800#page=2) and [Alon and Graur, Definition 1.1 and following discussion](https://arxiv.org/pdf/2006.16613#page=2) for later formulations and the distinction between existence and efficient approximation. [Dai and Feinberg, §1](https://arxiv.org/pdf/1006.0371#page=1) summarize the adjacent vector-measure result.
- [Fabre and Treps, temporal mode description](https://arxiv.org/pdf/1912.09321#page=5), [Sperling et al., Eqs. 4–13](https://arxiv.org/pdf/1202.5106#page=2), [PRA 85, 023820](https://doi.org/10.1103/PhysRevA.85.023820), and the [60Z literature log](profiles-protocol.md) cover conventional mode transformations, branching and counting. [Jackson and van Enk, Eqs. 13–16](https://arxiv.org/pdf/1508.05633#page=3), [PRA 92, 042312](https://doi.org/10.1103/PhysRevA.92.042312) describe joint preparation and measurement nonidentifiability.
- Use the established partition theorem directly. The target here is its consequence for all attenuation data, the prior gate counterexample and the costs of unknown temporal resolution. Searches included later references and temporal modulation. Full-text coverage limited. No priority inference.

## Checks

Include uniform, missing-middle, nonuniform piecewise and smooth masks. Verify the transmitted integrals with different calculations, test a deliberately misplaced partition and a new shutter absent from the library, and refine temporal resolution for a scanning shutter. Compare all polarization choices under hidden classical waves to the matched fluence calculation. Require integrated power discrepancy below $10^{-9}$ in matched tests. Preserve individual failures. Describe a finite precision control for a fixed alternative and the limits of applying it to the whole family.

## Search log

~~~text
site:arxiv.org quantum optics photon counting temporal filtering beamsplitter loss temporal modes multinomial detection pulse wavepacket photon arrivals n Fock mode Mandel detection thinning independent photon distribution
site:arxiv.org temporally multiplexed on off detector full time bin statistics Fock state input single mode pulse nonuniform efficiencies click unbalanced photon number detector Sperling
site:arxiv.org arbitrary temporal gates detector response models can classical time pulses simulate quantum polarization statistics Bell finite settings detector thresholds temporal resolution postselection
site:arxiv.org classical optical statistical field detection theory time multiplexed pulse quantum correlations minimal temporal resolution detector finite bandwidth loss no postselection classical local model
site:arxiv.org quantum detector tomography identifiability simultaneous unknown state and measurement response limited calibration nonuniqueness time bins on-off detector tomography optical SPAM gauge
site:arxiv.org polarization fake entanglement classical shared variable activation arbitrary detection joint time bins resolution pulses positive operator click correlation model La Cour threshold classical exact statistics
site:arxiv.org hidden nonlocality locality model threshold polarization matched bases no-signalling common memory classical detector programmable temporal waveforms no postselection hidden resolution
site:arxiv.org continuous necklace splitting theorem finite nonatomic measures line q portions cuts n(q-1) Alon consensus division arbitrary measures intervals Hobby Rice ham sandwich
site:arxiv.org time dependent photodetection optical pulse Fock state amplitude modulation integral loss temporal mode probabilities no click e.g. spectral detector single temporal mode photon counting
optical temporal modes polarization splitting necklace theorem Hobby-Rice signal pulse phase shaping detector masks light transmission optical waveform quantum light pulse averaging theorem
site:arxiv.org Lyapunov vector measure convexity theorem proportional partitions purification Dvoretsky Wald Wolfowitz decision rules classical measurement settings optical intensity
site:arxiv.org temporal mode tomography photodetector quantum pulses arbitrary time masks attenuation photon statistics tomography temporal mode projected coherent detection optical detector unknown mode matching
site:arxiv.org finite measurements masks distinguish fast switching bounded variation chattering control approximation Young measures weak convergence photonic pulse sequence
Alon splitting necklaces continuous theorem theorem 2 1987 advances in mathematics DOI cuts intervals pdf exact necklace division 3
site:arxiv.org 2025 necklace splitting continuous measures fair division exact splitting lower bound q-1 colors intervals optimal
site:arxiv.org fair division necklace splitting time multiplexing temporal schedules waveform optics filters Lyapunov theorem applications harmonic analysis
~~~
